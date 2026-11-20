"""Check text assets, local links, source-index integrity and repository boundaries.

Uses only the Python standard library. Does not validate scientific correctness,
external URLs or rendered layout.
"""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import csv
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {'.git', 'imports', 'local', 'data', 'secrets', '.venv', '__pycache__', '_site', '.quarto'}
TEXT = {'.md', '.qmd', '.py', '.yml', '.yaml', '.bib', '.csv', '.css'}
REQUIRED = [
    'README.md', 'AGENTS.md', 'docs/MASTER_PLAN.md', 'docs/STATE.md',
    'docs/KNOWLEDGE_SCOPE.md', 'docs/EVIDENCE_PROTOCOL.md',
    'docs/RESEARCH_PIPELINE.md', 'docs/STORAGE_AND_RELEASE.md',
    'docs/MIGRATION.md', 'templates/claim_evidence.csv',
    'literature/source_index.csv', 'literature/references.bib',
    'site/_quarto.yml', 'site/index.qmd',
]
ERRORS = []


def fail(message):
    ERRORS.append(message)


def main():
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            fail(f'Missing required entry: {name}')
    files = [p for p in ROOT.rglob('*') if p.is_file() and not EXCLUDED.intersection(p.relative_to(ROOT).parts)]
    text_count = 0
    link_count = 0
    for path in files:
        if path.stat().st_size > 5 * 1024 * 1024:
            fail(f'Large asset requires external storage review: {path.relative_to(ROOT)}')
        if path.suffix.lower() not in TEXT:
            continue
        text_count += 1
        try:
            content = path.read_text(encoding='utf-8')
        except UnicodeError:
            fail(f'Invalid UTF-8: {path.relative_to(ROOT)}')
            continue
        if '\ufffd' in content or '\x00' in content:
            fail(f'Invalid text character: {path.relative_to(ROOT)}')
        if path.suffix not in {'.md', '.qmd'}:
            continue
        # Remove fenced code before looking for inline Markdown links.
        prose = re.sub(r'```.*?```', '', content, flags=re.S)
        for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', prose):
            target = target.strip().strip('<>')
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            link_count += 1
            resolved = (path.parent / unquote(parts.path)).resolve()
            if not resolved.is_relative_to(ROOT):
                fail(f'Link leaves repository: {path.relative_to(ROOT)} -> {target}')
            elif not resolved.exists():
                fail(f'Broken local link: {path.relative_to(ROOT)} -> {target}')
    index = ROOT / 'literature/source_index.csv'
    if index.exists():
        with index.open(encoding='utf-8', newline='') as f:
            rows = csv.DictReader(f)
            required = {'source_id', 'title', 'reading_scope', 'storage_url', 'last_checked'}
            if not required.issubset(rows.fieldnames or []):
                fail('Source index has missing columns')
            seen = set()
            for number, row in enumerate(rows, start=2):
                sid = (row.get('source_id') or '').strip()
                if not sid or sid in seen:
                    fail(f'Missing or duplicate source ID on row {number}')
                seen.add(sid)
                if not row.get('reading_scope'):
                    fail(f'Missing reading scope for source {sid}')
                if None in row:
                    fail(f'Malformed source-index CSV row {number}')
    if ERRORS:
        for message in ERRORS:
            print('ERROR:', message)
        return 1
    print(f'PASS: {text_count} UTF-8 text assets; {link_count} local links; required entries and source index.')
    print('Scope: no scientific-claim, external-link, Quarto-render or PDF-layout validation.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
