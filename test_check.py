"""Run: python3 -m unittest"""
import unittest

from check import ROOT, problems

GOOD = (ROOT / "skills/i-moved/recipes/ebay.md").read_text(encoding="utf-8")


class RecipeCheck(unittest.TestCase):
    def rejects(self, old, new, reason):
        self.assertIn(old, GOOD)
        self.assertIn(reason, " ".join(problems(GOOD.replace(old, new, 1))))

    def test_good_recipe_passes(self):
        self.assertEqual(problems(GOOD), [])

    def test_lookalike_hosts_are_rejected(self):
        for host in ("evil-ebay.de", "ebay.de.evil.com", "ebay.de@evil.com"):
            self.rejects("https://settings3.ebay.de/", f"https://{host}/", "not in domains")

    def test_plain_http_is_rejected(self):
        self.rejects("start_url: https", "start_url: http", "https")

    def test_bad_metadata_is_rejected(self):
        self.rejects("country: DE\n", "", "missing country")
        self.rejects("last_tested: never", "last_tested: 2999-01-01", "last_tested")
        self.rejects("last_tested: never", "last_tested: soon", "last_tested")

    def test_missing_section_is_rejected(self):
        self.rejects("## Watch out", "## Notes", "sections")


if __name__ == "__main__":
    unittest.main()
