#!/usr/bin/env python3
"""Split PDFs or raw files into checked local parts; verify and restore.

No network calls, no automatic Git upload. Output is always a local directory.
'bytes' mode is lossless and bit-identical, but each .part is not a readable PDF.
'pages' mode creates readable PDF volumes, but cannot preserve original bytes
or guarantee preservation of all interactive metadata/bookmarks.

pip install pymupdf  # needed for --mode pages and page-based joining.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

MIB=1024*1024

def hash_file(p:Path):
    h=sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(4*MIB),b''):
            h.update(b)
    return h.hexdigest()


def fitz_module():
    try: import fitz
    except ImportError as ex: raise RuntimeError('Install pymupdf for page mode: pip install pymupdf') from ex
    return fitz


def split_bytes(src,out_dir,max_bytes):
    parts=[]
    with src.open('rb') as inp:
        ix=1
        while True:
            data=inp.read(max_bytes)
            if not data: break
            name=f'part-{ix:04d}.bin'
            out=(out_dir/name);out.write_bytes(data)
            parts.append({'name':name,'bytes':len(data),'sha256':sha256(data).hexdigest()})
            ix+=1
    return parts,{}


def make_pdf_slice(doc,start,end):
    fitz=fitz_module()
    out=fitz.open()
    out.insert_pdf(doc,from_page=start,to_page=end-1,links=True,annots=True)
    return out.tobytes(garbage=3,deflate=True)


def split_pages(src,out_dir,max_bytes):
    fitz=fitz_module();doc=fitz.open(src)
    if doc.needs_pass: raise RuntimeError('Encrypted PDF requires separate authorized handling')
    n=len(doc)
    if not n: raise RuntimeError('Empty PDF')
    parts=[];start=0;ix=1
    while start<n:
        # Binary search for the maximum consecutive number of pages under cap.
        lo,hi=start+1,n;best=None
        while lo<=hi:
            mid=(lo+hi)//2
            blob=make_pdf_slice(doc,start,mid)
            if len(blob)<=max_bytes:
                best=(mid,blob);lo=mid+1
            else: hi=mid-1
        if best is None:
            raise RuntimeError(f'Single PDF page {start+1} exceeds limit; keep original in LFS/object storage')
        end,data=best
        name=f'pages-{ix:04d}.pdf';(out_dir/name).write_bytes(data)
        parts.append({'name':name,'bytes':len(data),'sha256':sha256(data).hexdigest(),
                      'first_page':start+1,'last_page':end,'page_count':end-start})
        start=end;ix+=1
    doc.close()
    return parts,{'source_pages':n, 'warning':'Page volumes are readable but do not reproduce original file bytes or guarantee all bookmarks, attachments and forms'}


def split(args):
    src=Path(args.file).expanduser()
    if not src.is_file(): raise FileNotFoundError(src)
    dest=Path(args.out_dir).expanduser()
    if src.parent.resolve()==dest.resolve():
        raise ValueError('Use a distinct output directory; do not overwrite source')
    if not 1 <= args.max_mib < 50:
        raise ValueError('max-mib must be >=1 and strictly under 50')
    if dest.exists() and list(dest.iterdir()):
        raise ValueError('Output directory is not empty; choose a new path')
    dest.mkdir(parents=True,exist_ok=True)
    limit=int(args.max_mib*MIB)
    if args.mode=='bytes': parts,extra=split_bytes(src,dest,limit)
    else: parts,extra=split_pages(src,dest,limit)
    manifest={'schema':'rcl-archive-v1','mode':args.mode,'source_name':src.name,
              'source_bytes':src.stat().st_size,'source_sha256':hash_file(src),
              'max_part_bytes':limit,'parts':parts,**extra}
    (dest/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f"{len(parts)} checked part(s) created in {dest}")
    for x in parts: print(x['name'],round(x['bytes']/MIB,3),'MiB',x.get('first_page',''))
    return 0


def load_manifest(args):
    p=Path(args.manifest)
    d=json.loads(p.read_text(encoding='utf-8'))
    if d.get('schema')!='rcl-archive-v1':raise ValueError('Unknown manifest schema')
    return p.parent,d


def verify_parts(folder,manifest):
    parts=manifest.get('parts')
    if not parts: raise ValueError('Manifest contains no parts')
    total=0
    for part in parts:
        name=part['name']
        if Path(name).name!=name:raise ValueError('Unsafe part path in manifest')
        p=folder/name
        if not p.is_file():raise FileNotFoundError(p)
        if p.stat().st_size!=part['bytes'] or hash_file(p)!=part['sha256']:
            raise ValueError(f'Integrity mismatch: {name}')
        if p.stat().st_size>manifest['max_part_bytes']:
            raise ValueError(f'Part exceeds configured size: {name}')
        total+=part['bytes']
    return total


def verify(args):
    folder,m=load_manifest(args);total=verify_parts(folder,m)
    if m['mode']=='bytes':
        h=sha256()
        for part in m['parts']:
            with (folder/part['name']).open('rb') as inp:
                for b in iter(lambda:inp.read(4*MIB),b''):h.update(b)
        if h.hexdigest()!=m['source_sha256'] or total!=m['source_bytes']:
            raise ValueError('Reconstructed source SHA-256 or length differs')
        print('PASS: byte-for-byte restoration validated against original source sha256')
    elif m['mode']=='pages':
        fitz=fitz_module();n=0
        for part in m['parts']:
            with fitz.open(folder/part['name']) as pdf:
                if len(pdf)!=part['page_count']:
                    raise ValueError('Wrong PDF page count: '+part['name'])
                n+=len(pdf)
        if n!=m['source_pages']:raise ValueError('Missing or duplicate pages')
        print('PASS: part SHA-256 and page counts verified; original byte identity NOT guaranteed')
    else:raise ValueError('Unknown mode')
    return 0


def join(args):
    folder,m=load_manifest(args);verify_parts(folder,m)
    output=Path(args.output).expanduser()
    if output.exists():raise ValueError('Refusing to replace existing file')
    output.parent.mkdir(parents=True,exist_ok=True)
    if m['mode']=='bytes':
        with output.open('wb') as dest:
            for part in m['parts']:
                with (folder/part['name']).open('rb') as inp:
                    for b in iter(lambda:inp.read(4*MIB),b''):dest.write(b)
        if hash_file(output)!=m['source_sha256']:
            output.unlink(missing_ok=True)
            raise ValueError('Source SHA mismatch during join')
        print('PASS: identical original restored at',output)
    else:
        fitz=fitz_module();doc=fitz.open()
        for part in m['parts']:
            with fitz.open(folder/part['name']) as item:doc.insert_pdf(item)
        if len(doc)!=m['source_pages']:raise ValueError('Unexpected merged page count')
        doc.save(output,garbage=3,deflate=True);doc.close()
        print('Merged readable pages at',output,'(not byte-identical to original)')
    return 0


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='cmd',required=True)
    s=sub.add_parser('split');s.add_argument('file');s.add_argument('--mode',choices=['bytes','pages'],default='pages')
    s.add_argument('--max-mib',type=float,default=48.0);s.add_argument('--out-dir',required=True);s.set_defaults(fn=split)
    s=sub.add_parser('verify');s.add_argument('manifest');s.set_defaults(fn=verify)
    s=sub.add_parser('join');s.add_argument('manifest');s.add_argument('--output',required=True);s.set_defaults(fn=join)
    args=ap.parse_args()
    try:return args.fn(args)
    except (OSError,RuntimeError,ValueError,KeyError) as ex:
        print('ERROR:',ex,file=sys.stderr);return 2

if __name__=='__main__':sys.exit(main())