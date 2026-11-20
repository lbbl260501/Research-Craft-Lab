#!/usr/bin/env python3
"""Local-only asset fingerprinting and deduplicated catalog. stdlib only.

This program never uploads or copies source bytes. The catalog is suitable for a
private repository only if it contains no sensitive file names or identifiers.
"""
from __future__ import annotations
import argparse
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import sys


def digest(path: Path):
    h = sha256()
    with path.open('rb') as f:
        for part in iter(lambda: f.read(4 * 1024 * 1024), b''):
            h.update(part)
    return h.hexdigest()


def collect(root: Path):
    if root.is_file():
        yield root
    elif root.is_dir():
        for p in sorted(root.rglob('*')):
            if p.is_file() and not p.is_symlink():
                yield p
    else:
        raise FileNotFoundError(root)


def existing_catalog(path: Path):
    if not path.exists():
        return []
    rows = []
    for ln, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as ex:
                raise ValueError(f'Bad JSONL catalog line {ln}: {ex}')
    return rows


def scan(args):
    paths = list(collect(Path(args.path).expanduser()))
    entries = []
    for p in paths:
        entries.append({'name':p.name, 'bytes':p.stat().st_size,'sha256':digest(p)})
    hash_groups = {}
    for rec in entries:
        hash_groups.setdefault(rec['sha256'], []).append(rec['name'])
    redundant = [a for a in hash_groups.values() if len(a)>1]
    result = {'files':len(entries),'total_bytes':sum(i['bytes'] for i in entries),
              'unique_sha256':len(hash_groups),'exact_duplicate_groups':redundant}
    if args.json:
        print(json.dumps(result,ensure_ascii=False,indent=2))
    else:
        print(f"Files {result['files']} | total {result['total_bytes']/2**20:.2f} MiB | unique {len(hash_groups)}")
        for group in redundant:
            print('EXACT DUPLICATES:', ' | '.join(group))
    return 0


def register(args):
    p=Path(args.path).expanduser()
    if not p.is_file():
        raise FileNotFoundError(p)
    if args.rights == 'unverified' and args.tier not in {'local-only','external-index'}:
        raise ValueError('Unverified rights: keep source local-only until permission is checked')
    catalog=Path(args.catalog)
    old=existing_catalog(catalog)
    key=digest(p)
    for item in old:
        if item.get('sha256')==key:
            print(f"DUPLICATE sha256 already recorded as {item.get('id')} (no new copy needed)")
            return 0
        if item.get('id')==args.id:
            raise ValueError(f'ID already exists: {args.id}')
    # No original absolute paths or signed download URLs in the catalog.
    if args.locator and ('?' in args.locator or '#' in args.locator):
        raise ValueError('Locator must not contain signed URL query or fragment tokens')
    rec={'id':args.id,'title':args.title,'filename':p.name,'sha256':key,
         'bytes':p.stat().st_size,'rights':args.rights,'tier':args.tier,
         'locator':args.locator or '', 'reading_scope':args.reading_scope,
         'indexed_on':date.today().isoformat()}
    catalog.parent.mkdir(parents=True,exist_ok=True)
    with catalog.open('a',encoding='utf-8') as f:
        f.write(json.dumps(rec,ensure_ascii=False,sort_keys=True)+'\n')
    print(f"Registered {args.id} | sha256 {key[:16]}... | {p.stat().st_size/2**20:.2f} MiB")
    return 0


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='cmd',required=True)
    s=sub.add_parser('scan',help='find byte-identical files by SHA-256')
    s.add_argument('path'); s.add_argument('--json',action='store_true'); s.set_defaults(fn=scan)
    s=sub.add_parser('register',help='record a pointer only; never upload raw file')
    s.add_argument('path');s.add_argument('--catalog',default='local/archive-assets.jsonl')
    s.add_argument('--id',required=True);s.add_argument('--title',required=True)
    s.add_argument('--rights',choices=['unverified','licensed-private','shareable','restricted'],default='unverified')
    s.add_argument('--tier',choices=['local-only','external-index','google-drive','git-lfs','r2','b2'],default='local-only')
    s.add_argument('--locator',default='');s.add_argument('--reading-scope',default='metadata-only')
    s.set_defaults(fn=register)
    args=ap.parse_args()
    try: return args.fn(args)
    except (FileNotFoundError,ValueError) as exc:
        print('ERROR:',exc,file=sys.stderr);return 2

if __name__=='__main__':
    sys.exit(main())