import pathlib, unittest
ROOT=pathlib.Path(__file__).parent.parent
class EvidencePackagingTest(unittest.TestCase):
 def test_sources_have_traceable_urls(self):
  rows=(ROOT/"sources.csv").read_text().splitlines()
  self.assertGreaterEqual(len(rows),2)
  self.assertTrue(all("https://" in r for r in rows[1:]))
 def test_scope_disclaims_hardware_validation(self):
  text=(ROOT/"README.md").read_text().lower()
  self.assertTrue("未完成" in text or "未验证" in text or "tbd" in text)
if __name__=="__main__": unittest.main()
