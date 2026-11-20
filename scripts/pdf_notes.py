#!/usr/bin/env python3
"""Page-scoped local PDF analysis / provisional Markdown extraction.

Never uploads a file, never claims math/figures were verified, never runs OCR.
The raw extracted Markdown is PRIVATE and must not be committed to Git.
Only hand-checked ORIGINAL research notes with source page pointers belong in Git.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

def fitz_module():
    try: import fitz
    except ImportError as ex: raise RuntimeError('Install pymupdf: pip install pymupdf') from ex
    return fitz

def sha(p):
    h=sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(4*1024**2),b''):h.update(b)
    return h.hexdigest()

def probe(args):
    path=Path(args.file);fitz=fitz_module()
    with fitz.open(path) as doc:
        n=len(doc)
        # deterministic, bounded sample -- no OCR, no full book reading
        positions=sorted(set([0,max(0,n//4),max(0,n//2),max(0,3*n//4),max(0,n-1)]))
        rows=[]
        for i in positions:
            txt=doc[i].get_text('text')
            rows.append({'page':i+1,'extracted_characters':len(txt),'likely_scan':len(txt.strip())<50})
        result={'file':path.name,'source_sha256':sha(path),'size_mib':round(path.stat().st_size/2**20,3),
                'pdf_pages':n,'sample':rows,
                'note':'Sampling does not validate full text; pages can contain unreadable equations or graphics'}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0

def parse_pages(s,n):
    out=[]
    for p in s.split(','):
        p=p.strip()
        if '-' in p:
            a,b=p.split('-',1);out.extend(range(int(a),int(b)+1))
        else:out.append(int(p))
    pages=sorted(set(out))
    if not pages or len(pages)>30:raise ValueError('Choose 1–30 pages per extraction; no whole-book dumps')
    if not 1<=pages[0]<=pages[-1]<=n:raise ValueError('Page outside PDF')
    return pages

def extract(args):
    path=Path(args.file);out=Path(args.out)
    if out.exists():raise ValueError('Output already exists')
    if not any(tag in out.parts for tag in ('local','private')):
        raise ValueError('Raw Markdown must be written under local/ or private/ (gitignored)')
    fitz=fitz_module()
    with fitz.open(path) as doc:
        pages=parse_pages(args.pages,len(doc))
        parts=[f'# PROVISIONAL PDF EXTRACTION — NOT SOURCE-VERIFIED\n\nOriginal: `{path.name}`; sha256 `{sha(path)}`.\n\nDO NOT COMMIT this extracted copyrighted or private text. Equations, tables, figures, page numbering and extraction must be checked against the PDF.\n']
        for i in pages:
            page=doc[i-1]
            text=page.get_text('text')
            if len(text.strip())<50:
                text='[NO RELIABLE SELECTABLE TEXT: scanned page or image; manually inspect original page; OCR not run.]'
            parts.append(f'\n## Original PDF page {i}\n\n{text.strip()}\n')
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text('\n'.join(parts),encoding='utf-8')
    print(f'Local provisional extraction: {len(pages)} pages -> {out}')
    return 0

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='cmd',required=True)
    s=sub.add_parser('probe');s.add_argument('file');s.set_defaults(fn=probe)
    s=sub.add_parser('extract');s.add_argument('file');s.add_argument('--pages',required=True)
    s.add_argument('--out',required=True);s.set_defaults(fn=extract)
    args=ap.parse_args()
    try:return args.fn(args)
    except (OSError,RuntimeError,ValueError) as ex:
        print('ERROR:',ex,file=sys.stderr);return 2

if __name__=='__main__':sys.exit(main())