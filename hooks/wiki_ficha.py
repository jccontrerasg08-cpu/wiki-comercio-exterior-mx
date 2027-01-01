"""Ficha, resumen inicial y "Páginas que enlazan aquí" para los artículos de la wiki.

Toma los datos de sources/page_metadata.yaml, sources/instruments.yaml y
sources/registry.yaml, así que la ficha solo muestra lo que el repositorio ya
registra: no inventa fechas ni fuentes. Inspirado en el cuadro y el resumen
inicial de Wikipedia (Manual of Style: Lead section, Infoboxes) y en "See also"
de MDN.
"""
from __future__ import annotations

from datetime import date, datetime, timezone
import os
from pathlib import Path
import re

import yaml

STALE_DAYS = 90
SOURCE_STATUS = {
    "current": "al día",
    "stale": "desactualizadas",
    "superseded": "sustituidas",
    "partial": "parciales",
    "pending_review": "por revisar",
    "withdrawn": "retiradas",
    "unknown": "sin dato",
}
LEGAL_REVIEW = {
    "reviewed": "revisada",
    "pending_review": "pendiente",
    "not_applicable": "no aplica",
}
_LINK = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")
_TITLE = re.compile(r"^title:\s*[\"']?(.+?)[\"']?\s*$", re.M)

_state: dict[str, object] = {}


def _dmy(value: object) -> str:
    return value.strftime("%d-%m-%Y") if isinstance(value, date) else str(value)


def _as_date(value: object) -> date | None:
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        return None


def build_ficha(
    meta: dict, instruments: dict[str, str], sources: dict[str, str], today: date, ended: dict[str, date] | None = None
) -> str:
    """Markdown de la ficha, solo con campos que el registro trae.

    ``ended`` da el fin de vigencia (effective_to) de cada instrumento: si ya pasó,
    la ficha avisa que la página cita un instrumento que ya no está vigente.
    """
    reviewed = _as_date(meta.get("reviewed_at"))
    age = (today - reviewed).days if reviewed else None
    stale = age is None or age > STALE_DAYS
    lines = []
    if reviewed:
        lines.append(f"- **Última revisión:** {_dmy(reviewed)} (hace {age} días)")
    else:
        lines.append("- **Última revisión:** sin fecha registrada")
    status = LEGAL_REVIEW.get(str(meta.get("legal_review_status")), str(meta.get("legal_review_status") or "sin dato"))
    lines.append(f"- **Revisión jurídica:** {status}")
    if meta.get("current_through"):
        lines.append(f"- **Información al día hasta:** {_dmy(_as_date(meta['current_through']) or meta['current_through'])}")
    names = [instruments.get(i, i) for i in meta.get("instrument_ids") or []]
    if names:
        lines.append("- **Instrumentos:** " + " · ".join(names))
    gone = [
        f"{instruments.get(i, i)} (vigente hasta {_dmy(end)})"
        for i in meta.get("instrument_ids") or []
        if (end := (ended or {}).get(i)) and end < today
    ]
    if gone:
        lines.append("- **Ya no vigente:** " + " · ".join(gone) + ". Revisa el instrumento que lo sustituye.")
    if meta.get("source_ids"):
        state = SOURCE_STATUS.get(str(meta.get("source_status")), "sin dato")
        lines.append(f"- **Fuentes registradas:** {len(meta['source_ids'])} ({state})")
    if gone:
        kind, title = "warning", "Ficha · cita un instrumento que ya no está vigente"
    elif stale:
        kind, title = "warning", f"Ficha · revisión con más de {STALE_DAYS} días"
    else:
        kind, title = "abstract", "Ficha"
    body = "\n".join("    " + line for line in lines)
    return f'!!! {kind} "{title}"\n\n{body}\n'


def backlinks(pages: dict[str, str]) -> dict[str, list[str]]:
    """src_uri destino -> src_uri de los artículos que lo enlazan (sin repetir)."""
    found: dict[str, set[str]] = {}
    for src, text in pages.items():
        base = os.path.dirname(src)
        for match in _LINK.finditer(text):
            target = os.path.normpath(os.path.join(base, match.group(1))).replace(os.sep, "/")
            if target != src and target in pages:
                found.setdefault(target, set()).add(src)
    return {target: sorted(sources) for target, sources in found.items()}


def decorate(markdown: str, src: str, description: str | None, ficha: str, linked_from: list[tuple[str, str]]) -> str:
    """Resumen y ficha debajo del primer H1; enlaces entrantes al final."""
    lines = markdown.split("\n")
    head = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
    block = []
    if description:
        block += [description, "{: .wiki-lead }", ""]
    block += [ficha]
    if head is None:
        lines = block + lines
    else:
        lines = lines[: head + 1] + [""] + block + lines[head + 1 :]
    text = "\n".join(lines).rstrip("\n")
    if linked_from:
        base = os.path.dirname(src)
        items = [f"- [{title}]({os.path.relpath(other, base).replace(os.sep, '/')})" for other, title in linked_from]
        text += "\n\n## Páginas que enlazan aquí\n\n" + "\n".join(items)
    return text + "\n"


def build_date(environ: dict[str, str] = os.environ) -> date:
    """Fecha de compilación; respeta SOURCE_DATE_EPOCH para builds reproducibles."""
    epoch = environ.get("SOURCE_DATE_EPOCH")
    if epoch and epoch.isdigit():
        return datetime.fromtimestamp(int(epoch), tz=timezone.utc).date()
    return date.today()


# --- Ganchos de MkDocs -------------------------------------------------------

def on_config(config, **kwargs):
    root = Path(config.config_file_path).parent
    load = lambda name: yaml.safe_load((root / "sources" / name).read_text(encoding="utf-8"))
    pages = {p["path"].removeprefix("docs/"): p for p in load("page_metadata.yaml")["pages"]}
    _state["meta"] = pages
    instruments = load("instruments.yaml")["instruments"]
    _state["instruments"] = {i["id"]: i.get("title", i["id"]) for i in instruments}
    _state["ended"] = {i["id"]: end for i in instruments if (end := _as_date(i.get("effective_to")))}
    _state["sources"] = {s["id"]: s.get("title", s["id"]) for s in load("registry.yaml")["sources"]}
    return config


def on_files(files, config, **kwargs):
    texts = {}
    for file in files:
        if file.src_uri.startswith("wiki/") and file.src_uri.endswith(".md"):
            texts[file.src_uri] = Path(file.abs_src_path).read_text(encoding="utf-8")
    titles = {}
    for src, text in texts.items():
        match = _TITLE.search(text.split("\n---", 1)[0]) if text.startswith("---") else None
        titles[src] = match.group(1) if match else src
    _state["backlinks"] = backlinks(texts)
    _state["titles"] = titles
    return files


def on_page_markdown(markdown, page, config, files, **kwargs):
    src = page.file.src_uri
    meta = _state.get("meta", {}).get(src)
    if not meta or meta.get("content_type") != "wiki_explainer" or src == "wiki/index.md":
        return markdown
    ficha = build_ficha(meta, _state["instruments"], _state["sources"], build_date(), _state.get("ended"))
    titles = _state.get("titles", {})
    linked = [(other, titles.get(other, other)) for other in _state.get("backlinks", {}).get(src, [])]
    return decorate(markdown, src, page.meta.get("description"), ficha, linked)
