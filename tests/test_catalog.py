import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from catalog import read_catalog,validate,outputs,csv_safe
from import_rooted import classify,import_rows

class CatalogTests(unittest.TestCase):
    def test_accounting(self):
        d=read_catalog()
        statuses=validate(d)
        self.assertEqual(len(d["resources"]),273)
        self.assertEqual(sum(statuses.values()),273)
        self.assertEqual(d["source"]["resource_rows"],291)
        self.assertEqual(statuses["unverified"],243)
        self.assertEqual(statuses["access_review"],10)

    def test_sharing_links_withheld(self):
        for url in ["https://drive.google.com/file/d/test/view","https://docs.google.com/document/d/test","https://example.egnyte.com/dl/token"]:
            self.assertEqual(classify(url),(None,"access_review"))

    def test_url_normalization(self):
        self.assertEqual(classify(" https://EXAMPLE.org ") ,("https://example.org/","unverified"))
        self.assertEqual(classify("https://example.org/,https://example.org/"),("https://example.org/","unverified"))
        self.assertEqual(classify("https://example.org/a b"),(None,"malformed"))
        self.assertEqual(classify("See DFIR tool chest"),(None,"reference_only"))
        self.assertEqual(classify("https://example.org/#path"),("https://example.org/#path","unverified"))

    def test_duplicate_aliases(self):
        test=[["5"],["Alpha","https://example.org"],["Beta","https://example.org/"]]
        d=import_rows(test)
        record=d["resources"][0]
        self.assertEqual(record["aliases"],["Beta"])
        self.assertEqual(record["source_rows"],[2,3])

    def test_generated_files(self):
        for path,content in outputs(read_catalog()):
            self.assertEqual(path.read_text(encoding="utf-8"),content)

    def test_csv_injection(self):
        for s in ["=1+1","+test","-test","@hiddenillusion"]:
            self.assertTrue(csv_safe(s).startswith("'"))

if __name__=="__main__":
    unittest.main()
