import json
import tempfile
import unittest
from pathlib import Path

from scripts.source_relocate import MONTHLY_CREDITS, load_usage, report, search


SOURCE = {
    "id": "ley",
    "title": "Ley Aduanera",
    "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LAdua.pdf",
    "allowed_hosts": ["www.diputados.gob.mx"],
    "media_types": ["text/html"],
    "probe": {"expected_status": [200], "min_bytes": 5, "expected_title": "Ley Aduanera"},
}
BROKEN = [{"source_id": "ley", "classification": "unexpected_status"}]


class Response:
    status_code = 200
    headers = {"content-type": "text/html"}

    def __init__(self, body):
        self.body = body

    def iter_content(self, chunk_size):
        yield self.body

    def close(self):
        pass


class Transport:
    """Serves every URL; only paths in `good` carry the expected title."""

    def __init__(self, good):
        self.good = good

    def get(self, url, **kwargs):
        return Response(b"Ley Aduanera vigente" if url in self.good else b"Pagina sin relacion")


def fake_post(urls, calls=None):
    def post(url, body, headers):
        if calls is not None:
            calls.append(body)
        return {"results": [{"url": value} for value in urls]}

    return post


NEW = "https://www.diputados.gob.mx/LeyesBiblio/pdf/LAdua_nueva.pdf"
OTHER = "https://www.diputados.gob.mx/otra.pdf"


class SourceRelocateTests(unittest.TestCase):
    def usage(self):
        return {"month": "2026-12", "credits": 0, "searched": {}}

    def test_search_is_basic_and_limited_to_the_source_hosts(self):
        calls = []
        found = search(SOURCE, "key", fake_post([NEW, "https://evil.example/x", SOURCE["url"]], calls))
        self.assertEqual(found, [NEW])
        self.assertEqual(calls[0]["search_depth"], "basic")
        self.assertEqual(calls[0]["include_domains"], ["www.diputados.gob.mx"])

    def test_only_candidates_that_pass_the_registry_probe_are_proposed(self):
        text = report([SOURCE], BROKEN, {}, self.usage(), "key", fake_post([NEW, OTHER]), Transport({NEW}))
        self.assertIn(NEW, text)
        self.assertNotIn(OTHER, text)

    def test_without_key_lists_failures_and_never_searches(self):
        calls = []
        text = report([SOURCE], BROKEN, {}, self.usage(), None, fake_post([NEW], calls), Transport({NEW}))
        self.assertIn("Sin TAVILY_API_KEY", text)
        self.assertIn("`ley`", text)
        self.assertEqual(calls, [])

    def test_a_source_is_searched_once_per_month(self):
        usage = self.usage()
        calls = []
        post = fake_post([NEW], calls)
        report([SOURCE], BROKEN, {}, usage, "key", post, Transport({NEW}))
        text = report([SOURCE], BROKEN, {}, usage, "key", post, Transport({NEW}))
        self.assertEqual(len(calls), 1)
        self.assertEqual(usage["credits"], 1)
        self.assertIn(NEW, text)

    def test_monthly_credit_cap_stops_searches(self):
        usage = {**self.usage(), "credits": MONTHLY_CREDITS}
        calls = []
        text = report([SOURCE], BROKEN, {}, usage, "key", fake_post([NEW], calls), Transport({NEW}))
        self.assertEqual(calls, [])
        self.assertIn("tope", text)

    def test_monthly_metric_counts_sources_healthy_again(self):
        usage = {**self.usage(), "credits": 2, "searched": {"ley": [NEW], "otra": []}}
        text = report([SOURCE], [], {"ley": {"classification": "healthy_transport"}}, usage, "key")
        self.assertIn("2 de 200 créditos", text)
        self.assertIn("1 de 2 fuentes buscadas con propuesta", text)
        self.assertIn("1 de 2 ya están sanas otra vez", text)

    def test_usage_resets_each_month(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "usage.json"
            path.write_text(json.dumps({"month": "2026-11", "credits": 9, "searched": {"x": []}}), encoding="utf-8")
            self.assertEqual(load_usage(path, "2026-12"), {"month": "2026-12", "credits": 0, "searched": {}})


if __name__ == "__main__":
    unittest.main()
