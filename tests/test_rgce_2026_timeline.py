"""RGCE 2026 publications, as checked against dof.gob.mx on 2026-12-29."""

import unittest
from datetime import date
from pathlib import Path

import yaml

from scripts.page_metadata import _event_touches_page
from scripts.temporal_graph import sources_effective_on

ROOT = Path(__file__).resolve().parents[1]

# (source id, SIDOF/DOF note, publication date, day it takes effect, annexes it modifies)
RESOLUTIONS = [
    ("mx_sidof_rgce_2026_mod1", "5787425", "2026-05-14", "2026-05-15", []),
    ("mx_sidof_rgce_2026_mod2", "5799243", "2026-09-22", "2026-09-23", [1, 2, 22]),
    ("mx_sidof_rgce_2026_mod3", "5804604", "2026-11-23", "2026-11-24", [1, 18, 21, 22, 29]),
    ("mx_sidof_rgce_2026_mod4", "5806775", "2026-12-07", "2026-12-08", [2]),
]


def _load(name: str) -> dict:
    return yaml.safe_load((ROOT / "sources" / name).read_text(encoding="utf-8"))


class RgceTimelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = {item["id"]: item for item in _load("registry.yaml")["sources"]}
        cls.rgce = next(item for item in _load("instruments.yaml")["instruments"] if item["id"] == "mx_rgce_2026")
        cls.events = {event["source_id"]: event for event in cls.rgce["events"]}

    def test_each_resolution_is_registered_with_its_dof_note_and_date(self):
        for source_id, note, published, _, _ in RESOLUTIONS:
            source = self.sources[source_id]
            self.assertEqual(str(source["note_id"]), note, source_id)
            self.assertEqual(str(source["publication_date"]), published, source_id)
            self.assertEqual(source["instrument_id"], "mx_rgce_2026", source_id)

    def test_each_resolution_amends_rgce_from_the_day_after_publication(self):
        for source_id, _, _, effective, annexes in RESOLUTIONS:
            event = self.events[source_id]
            self.assertEqual(event["relation"], "amends", source_id)
            self.assertEqual(str(event["effective_from"]), effective, source_id)
            self.assertEqual(event["annexes"], annexes, source_id)

    def test_fourth_resolution_is_not_the_second_annex_2_amendment(self):
        title = self.sources["mx_sidof_rgce_2026_mod4"]["title"]
        self.assertIn("Cuarta Resolución", title)
        self.assertNotIn("Segunda Modificación", title)

    def test_cutoffs_rebuild_the_publications_in_force(self):
        expected = {
            date(2026, 1, 1): set(),
            date(2026, 5, 15): {"mx_sidof_rgce_2026_mod1"},
            date(2026, 7, 1): {"mx_sidof_rgce_2026_mod1"},
            date(2026, 10, 1): {"mx_sidof_rgce_2026_mod1", "mx_sidof_rgce_2026_mod2"},
            date(2026, 12, 1): {"mx_sidof_rgce_2026_mod1", "mx_sidof_rgce_2026_mod2", "mx_sidof_rgce_2026_mod3"},
            date(2026, 12, 28): {source_id for source_id, *_ in RESOLUTIONS},
        }
        resolutions = {source_id for source_id, *_ in RESOLUTIONS}
        for cutoff, in_force in expected.items():
            selected = set(sources_effective_on(self.rgce, cutoff))
            self.assertIn("mx_sidof_rgce_2026", selected, cutoff)
            self.assertEqual(selected & resolutions, in_force, cutoff)

    def test_annex_pages_only_fall_behind_events_that_change_their_annex(self):
        third = self.events["mx_sidof_rgce_2026_mod3"]
        self.assertTrue(_event_touches_page(third, 22))
        self.assertFalse(_event_touches_page(third, 24))
        self.assertTrue(_event_touches_page(third, None))
        self.assertTrue(_event_touches_page({"source_id": "x", "relation": "amends"}, 24))


if __name__ == "__main__":
    unittest.main()


class Rgce2027HandoverTests(unittest.TestCase):
    """RGCE 2027 (DOF 29-12-2026, nota 5809155): vigentes del 1-1-2027 al 31-12-2027."""

    def test_2026_ends_and_2027_starts_without_gap_or_overlap(self):
        instruments = {item["id"]: item for item in _load("instruments.yaml")["instruments"]}
        old, new = instruments["mx_rgce_2026"], instruments["mx_rgce_2027"]
        self.assertEqual(str(old["effective_to"]), "2026-12-31")
        self.assertEqual(str(new["effective_from"]), "2027-01-01")
        self.assertEqual(str(new["effective_to"]), "2027-12-31")
        self.assertEqual(new["status"], "pending_review")
        source = {item["id"]: item for item in _load("registry.yaml")["sources"]}["mx_sidof_rgce_2027"]
        self.assertEqual(str(source["note_id"]), "5809155")
        self.assertEqual(str(source["publication_date"]), "2026-12-29")
        self.assertIn("mx_sidof_rgce_2026", sources_effective_on(old, date(2026, 12, 31)))
        self.assertNotIn("mx_sidof_rgce_2026", sources_effective_on(old, date(2027, 1, 1)))
        self.assertIn("mx_sidof_rgce_2027", sources_effective_on(new, date(2027, 1, 1)))
