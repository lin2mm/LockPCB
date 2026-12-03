from pathlib import Path
import csv, unittest
ROOT=Path(__file__).parent.parent
class ReferencePackageTests(unittest.TestCase):
    def test_source_urls(self):
        with (ROOT/'sources.csv').open(newline='') as f:
            rows=list(csv.DictReader(f))
        self.assertGreaterEqual(len(rows), 8)
        self.assertTrue(all(x['url'].startswith('https://') for x in rows))
    def test_explicit_no_bom_claim(self):
        text=(ROOT/'detailed.md').read_text()
        self.assertIn('不能证明', text)
        self.assertIn('4.2 V', text)
    def test_failure_csv_is_real_empty_log(self):
        with (ROOT/'failed_links.csv').open(newline='') as f:
            self.assertEqual(list(csv.reader(f)), [['url','attempted_utc','tool','error','replacement_or_followup']])
if __name__=='__main__': unittest.main()
