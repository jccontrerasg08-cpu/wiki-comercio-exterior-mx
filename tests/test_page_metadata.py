import unittest
from pathlib import Path

from scripts.page_metadata import inventory_content_pages, validate_page_metadata


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "page-metadata"


class PageMetadataTests(unittest.TestCase):
    def test_every_content_page_has_metadata(self):
        self.assertGreater(len(inventory_content_pages(ROOT)), 50)
        self.assertEqual(validate_page_metadata(ROOT), [])

    def test_missing_page_is_reported(self):
        findings = validate_page_metadata(FIXTURES)
        self.assertEqual(findings[0].code, "PAGE_NOT_FOUND")

    def test_current_reviewed_wiki_pages_have_current_through(self):
        import yaml

        data = yaml.safe_load((ROOT / "sources" / "page_metadata.yaml").read_text(encoding="utf-8"))
        for page in data["pages"]:
            if page["path"].startswith("docs/wiki/") and page["source_status"] == "current" and page["legal_review_status"] == "reviewed":
                self.assertIsNotNone(page["current_through"], page["path"])


    def test_current_wiki_page_behind_its_instrument_is_reported(self):
        import tempfile

        import yaml

        page = {
            "path": "docs/wiki/demo.md", "title": "Demo", "topic": "demo",
            "source_ids": [], "instrument_ids": ["demo_rules"], "jurisdiction": "MEX",
            "effective_from": None, "current_through": "2026-08-15", "reviewed_at": "2026-08-15",
            "source_status": "current", "extraction_status": "not_applicable",
            "legal_review_status": "reviewed", "corpus_status": "not_applicable",
            "content_type": "wiki_explainer", "legal_authority": "non_authoritative",
        }
        instrument = {
            "id": "demo_rules", "jurisdiction": "MEX", "title": "Demo", "instrument_type": "administrative_rules",
            "status": "current", "publication_date": "2026-01-01", "effective_from": "2026-01-01",
            "effective_to": None, "current_through": "2026-12-28", "consolidated_source_id": "demo_rules_body",
            "events": [{"source_id": "demo_mod", "relation": "amends", "effective_from": "2026-12-08", "annexes": [2]}],
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs" / "wiki").mkdir(parents=True)
            (root / "docs" / "wiki" / "demo.md").write_text("# Demo\n", encoding="utf-8")
            (root / "sources").mkdir()
            (root / "sources" / "instruments.yaml").write_text(yaml.safe_dump({"instruments": [instrument]}), encoding="utf-8")
            metadata = root / "sources" / "page_metadata.yaml"
            metadata.write_text(yaml.safe_dump({"pages": [page]}), encoding="utf-8")
            self.assertEqual([f.code for f in validate_page_metadata(root)], ["PAGE_BEHIND_INSTRUMENT"])

            metadata.write_text(yaml.safe_dump({"pages": [dict(page, annex=24)]}), encoding="utf-8")
            self.assertEqual(validate_page_metadata(root), [])

            metadata.write_text(yaml.safe_dump({"pages": [dict(page, source_status="partial")]}), encoding="utf-8")
            self.assertEqual(validate_page_metadata(root), [])


if __name__ == "__main__":
    unittest.main()
