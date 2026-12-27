import copy, json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from validate import validate

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data/reviews.json").read_text(encoding="utf-8"))

class TestReviews(unittest.TestCase):
    def test_real_data_valid(self):
        self.assertEqual(validate(DATA), [])

    def test_eight_known_entries(self):
        ids = {e["id"] for e in DATA["entries"]}
        self.assertEqual(len(ids), 8)
        self.assertIn("dmit-lax-pro-tiny", ids)
        self.assertIn("psychz-cmetal-la", ids)

    def test_known_prices(self):
        by_id = {e["id"]: e for e in DATA["entries"]}
        self.assertEqual(by_id["dmit-lax-pro-tiny"]["price_amount"], 11.9)
        self.assertEqual(by_id["dmit-lax-pro-pocket"]["price_amount"], 17.9)
        self.assertEqual(by_id["hostdare-cssd2"]["price_amount"], 115.99)
        self.assertEqual(by_id["tarekcloud-bf25-la-ryzen-start"]["price_amount"], 379.9)
        self.assertEqual(by_id["ganbeiyun-home-broadband"]["price_amount"], 138)
        self.assertEqual(by_id["resiux-home-broadband"]["price_amount"], 118)
        self.assertEqual(by_id["aaitr-home-broadband"]["price_amount"], 22.22)
        self.assertEqual(by_id["psychz-cmetal-la"]["price_amount"], 20)

    def test_duplicate_id_rejected(self):
        bad = copy.deepcopy(DATA); bad["entries"][1]["id"] = bad["entries"][0]["id"]
        self.assertTrue(any("duplicate" in e for e in validate(bad)))

    def test_missing_unverified_rejected(self):
        bad = copy.deepcopy(DATA); bad["entries"][0]["unverified"] = []
        self.assertTrue(validate(bad))

    def test_bad_stock_rejected(self):
        bad = copy.deepcopy(DATA); bad["entries"][0]["stock_status"] = "plenty"
        self.assertTrue(validate(bad))

    def test_index_embeds_same_data(self):
        import re
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        m = re.search(r'<script id="reviews-data" type="application/json">(.*?)</script>', html, re.S)
        self.assertIsNotNone(m)
        self.assertEqual(json.loads(m.group(1)), DATA)

    def test_index_has_search_and_filters(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for token in ['id="q"', 'id="cat"', 'id="stock"', 'id="sort"', "@media"]:
            self.assertIn(token, html)

if __name__ == "__main__":
    unittest.main()
