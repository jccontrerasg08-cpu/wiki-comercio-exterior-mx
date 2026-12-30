from __future__ import annotations

from datetime import date
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("wiki_ficha", ROOT / "hooks" / "wiki_ficha.py")
wiki_ficha = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wiki_ficha)


META = {
    "reviewed_at": date(2026, 8, 15),
    "legal_review_status": "pending_review",
    "current_through": None,
    "instrument_ids": ["mx_ley_aduanera", "desconocido"],
    "source_ids": ["a", "b"],
    "source_status": "partial",
}


class FichaTests(unittest.TestCase):
    def test_ficha_marks_stale_reviews_and_uses_registry_names(self) -> None:
        ficha = wiki_ficha.build_ficha(META, {"mx_ley_aduanera": "Ley Aduanera"}, {}, date(2026, 12, 22))
        self.assertTrue(ficha.startswith('!!! warning "Ficha · revisión con más de 90 días"'))
        self.assertIn("15-08-2026 (hace 129 días)", ficha)
        self.assertIn("**Revisión jurídica:** pendiente", ficha)
        self.assertIn("Ley Aduanera · desconocido", ficha)
        self.assertIn("**Fuentes registradas:** 2 (parciales)", ficha)
        self.assertNotIn("Información al día hasta", ficha)

    def test_recent_review_is_plain_ficha(self) -> None:
        ficha = wiki_ficha.build_ficha({**META, "reviewed_at": "2026-12-01"}, {}, {}, date(2026, 12, 22))
        self.assertTrue(ficha.startswith('!!! abstract "Ficha"'))

    def test_build_date_honors_source_date_epoch(self) -> None:
        self.assertEqual(wiki_ficha.build_date({"SOURCE_DATE_EPOCH": "1797897600"}), date(2026, 12, 22))
        self.assertEqual(wiki_ficha.build_date({"SOURCE_DATE_EPOCH": "x"}), date.today())

    def test_backlinks_resolve_relative_links_and_skip_self(self) -> None:
        pages = {
            "wiki/a/uno.md": "Ver [dos](../b/dos.md#x) y [yo](uno.md).",
            "wiki/b/dos.md": "Ver [uno](../a/uno.md).",
            "wiki/b/tres.md": "Ver [dos](dos.md) y [fuera](../../otra.md).",
        }
        self.assertEqual(
            wiki_ficha.backlinks(pages),
            {"wiki/b/dos.md": ["wiki/a/uno.md", "wiki/b/tres.md"], "wiki/a/uno.md": ["wiki/b/dos.md"]},
        )

    def test_decorate_places_lead_and_ficha_under_title(self) -> None:
        text = wiki_ficha.decorate(
            "# Título\n\n## Sección\n\nTexto.\n",
            "wiki/b/dos.md",
            "Resumen.",
            '!!! abstract "Ficha"\n\n    - x\n',
            [("wiki/a/uno.md", "Uno")],
        )
        self.assertTrue(text.startswith("# Título\n\nResumen.\n{: .wiki-lead }\n\n!!! abstract"))
        self.assertTrue(text.rstrip().endswith("## Páginas que enlazan aquí\n\n- [Uno](../a/uno.md)"))


if __name__ == "__main__":
    unittest.main()


class EndedInstrumentTests(unittest.TestCase):
    def test_ficha_warns_once_an_instrument_is_no_longer_in_force(self):
        meta = {**META, "instrument_ids": ["mx_rgce_2026"]}
        names = {"mx_rgce_2026": "Reglas Generales de Comercio Exterior para 2026"}
        ended = {"mx_rgce_2026": date(2026, 12, 31)}
        before = wiki_ficha.build_ficha(meta, names, {}, date(2026, 12, 31), ended)
        after = wiki_ficha.build_ficha(meta, names, {}, date(2027, 1, 1), ended)
        self.assertNotIn("Ya no vigente", before)
        self.assertIn("Ya no vigente:** Reglas Generales de Comercio Exterior para 2026 (vigente hasta 31-12-2026)", after)
        self.assertTrue(after.startswith('!!! warning "Ficha · cita un instrumento que ya no está vigente"'))

