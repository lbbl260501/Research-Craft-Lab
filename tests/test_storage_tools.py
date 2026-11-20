from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=ROOT/'scripts'

def run(*args,expect=0):
    r=subprocess.run([sys.executable,*map(str,args)],capture_output=True,text=True,timeout=90)
    if r.returncode != expect:
        raise AssertionError(f'expected rc {expect}, got {r.returncode}: {r.stdout}\n{r.stderr}')
    return r.stdout

class ArchiveToolTests(unittest.TestCase):
    def test_bytes_split_verify_restore_and_tamper(self):
        with tempfile.TemporaryDirectory() as td:
            d=Path(td);src=d/'example.bin';src.write_bytes(bytes(range(256))*12000)
            partdir=d/'out'
            run(SCRIPTS/'pdf_archive.py','split',src,'--mode','bytes','--max-mib','1','--out-dir',partdir)
            m=partdir/'manifest.json'
            self.assertIn('byte-for-byte',run(SCRIPTS/'pdf_archive.py','verify',m))
            dest=d/'copy.bin'
            run(SCRIPTS/'pdf_archive.py','join',m,'--output',dest)
            self.assertEqual(src.read_bytes(),dest.read_bytes())
            with (partdir/'part-0001.bin').open('r+b') as f:
                f.seek(4); f.write(b'bad')
            run(SCRIPTS/'pdf_archive.py','verify',m,expect=2)
    def test_pdf_pages_split_and_merge(self):
        try: import fitz
        except ImportError: self.skipTest('PyMuPDF not installed')
        with tempfile.TemporaryDirectory() as td:
            d=Path(td); src=d/'a.pdf'
            p=fitz.open()
            for i in range(5):
                page=p.new_page();page.insert_text((60,80),f'original page {i+1} synthetic data',fontsize=15)
            p.save(src);p.close()
            out=d/'vol'
            run(SCRIPTS/'pdf_archive.py','split',src,'--mode','pages','--max-mib','1','--out-dir',out)
            self.assertIn('page counts',run(SCRIPTS/'pdf_archive.py','verify',out/'manifest.json'))
            dest=d/'combined.pdf'
            run(SCRIPTS/'pdf_archive.py','join',out/'manifest.json','--output',dest)
            with fitz.open(dest) as rebuilt:
                self.assertEqual(len(rebuilt),5)
                self.assertIn('original page 4',rebuilt[3].get_text())
    def test_catalog_exact_duplicate(self):
        with tempfile.TemporaryDirectory() as td:
            d=Path(td); a=d/'A';b=d/'B';a.write_text('research');b.write_text('research')
            catalog=d/'index.jsonl'
            r=run(SCRIPTS/'archive_assets.py','register',a,'--id','X1','--title','one','--catalog',catalog)
            self.assertIn('Registered',r)
            r=run(SCRIPTS/'archive_assets.py','register',b,'--id','X2','--title','two','--catalog',catalog)
            self.assertIn('DUPLICATE',r)
            self.assertEqual(len(catalog.read_text().splitlines()),1)
    def test_pdf_notes_page_limits(self):
        try: import fitz
        except ImportError: self.skipTest('PyMuPDF not installed')
        with tempfile.TemporaryDirectory() as td:
            d=Path(td);src=d/'sample.pdf';doc=fitz.open()
            for i in range(3):doc.new_page().insert_text((20,30),'Test '+str(i))
            doc.save(src);doc.close()
            out=d/'local'/'extract.md'
            run(SCRIPTS/'pdf_notes.py','extract',src,'--pages','1-3','--out',out)
            self.assertIn('Original PDF page 3',out.read_text())
            run(SCRIPTS/'pdf_notes.py','extract',src,'--pages','1-31','--out',d/'local'/'bad.md',expect=2)
            run(SCRIPTS/'pdf_notes.py','extract',src,'--pages','1','--out',d/'public.md',expect=2)

if __name__=='__main__':unittest.main()