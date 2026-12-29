"""Propose where a failing official source may have moved, within its own site.

Reads the source-health report and, for each failing source, asks Tavily
(basic search, 1 credit) for pages on the source's own allowlisted hosts. A
candidate is proposed only if it passes the same bounded probe as the registry
(same hosts, status, media type, size, title). Proposals are for a human to
review: this never edits the registry and never treats a hit as an official
source. Each source is searched at most once per month and the month has a
hard credit cap. Without TAVILY_API_KEY it only lists the failing sources.
"""

from __future__ import annotations

import argparse
import json
import os
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

import requests
import yaml

from scripts.source_health import probe_source

TAVILY_URL = "https://api.tavily.com/search"
MONTHLY_CREDITS = 200


def tavily_post(url: str, body: dict, headers: dict) -> dict:
    response = requests.post(url, json=body, headers=headers, timeout=30)
    response.raise_for_status()
    return response.json()


def search(source: dict, api_key: str, post=tavily_post) -> list[str]:
    """Return https URLs on the source's own hosts, excluding the broken one."""

    hosts = sorted(str(host) for host in source.get("allowed_hosts", []))
    body = {
        "query": str(source.get("title") or source.get("id")),
        "search_depth": "basic",
        "max_results": 5,
        "include_domains": hosts,
    }
    data = post(TAVILY_URL, body, {"Authorization": f"Bearer {api_key}"})
    found: list[str] = []
    for item in data.get("results", []):
        url = str(item.get("url", "")) if isinstance(item, dict) else ""
        parts = urlsplit(url)
        if parts.scheme == "https" and parts.hostname in hosts and url != source.get("url") and url not in found:
            found.append(url)
    return found[:3]


def verified(source: dict, url: str, transport) -> bool:
    """A candidate counts only if the registry's own probe accepts it."""

    probe = {**source.get("probe", {}), "expected_path": urlsplit(url).path}
    result = probe_source({**source, "url": url, "probe": probe}, transport)
    return result.classification == "healthy_transport"


def load_usage(path: Path | None, month: str) -> dict:
    if path is not None and path.exists():
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("month") == month:
            return data
    return {"month": month, "credits": 0, "searched": {}}


def report(
    sources: list[dict],
    results: list[dict],
    observations: dict,
    usage: dict,
    api_key: str | None,
    post=tavily_post,
    transport=None,
) -> str:
    by_id = {str(source.get("id")): source for source in sources}
    failing = [item for item in results if item.get("classification") != "healthy_transport"]
    lines: list[str] = []
    if failing:
        lines += ["### Fuentes oficiales con falla", ""]
        if not api_key:
            lines += ["_Sin TAVILY_API_KEY: no se buscaron páginas nuevas._", ""]
    for item in failing:
        source_id = str(item.get("source_id"))
        source = by_id.get(source_id)
        lines.append(f"- `{source_id}` ({item.get('classification')}): <{(source or {}).get('url', '')}>")
        if not api_key or not source or not source.get("allowed_hosts"):
            continue
        if source_id in usage["searched"]:
            found = usage["searched"][source_id]
            note = "propuesta ya buscada este mes"
        elif usage["credits"] >= MONTHLY_CREDITS:
            lines.append(f"  - Sin búsqueda: se llegó al tope de {MONTHLY_CREDITS} créditos de este mes.")
            continue
        else:
            usage["credits"] += 1
            try:
                found = [url for url in search(source, api_key, post) if verified(source, url, transport)]
            except (requests.RequestException, ValueError) as exc:
                lines.append(f"  - La búsqueda falló ({type(exc).__name__}).")
                continue
            usage["searched"][source_id] = found
            note = "verificada con la misma prueba del registro"
        if not found:
            lines.append("  - No hay otra página en el mismo sitio que pase la prueba.")
        for url in found:
            lines.append(f"  - Posible página nueva ({note}): <{url}>")
    searched = usage["searched"]
    if searched:
        fixed = sum(1 for source_id in searched if observations.get(source_id, {}).get("classification") == "healthy_transport")
        proposed = sum(1 for urls in searched.values() if urls)
        lines += [
            "",
            f"Mes {usage['month']}: {usage['credits']} de {MONTHLY_CREDITS} créditos de Tavily; "
            f"{proposed} de {len(searched)} fuentes buscadas con propuesta; "
            f"{fixed} de {len(searched)} ya están sanas otra vez.",
        ]
    if failing:
        lines += [
            "",
            "Son propuestas: revisa cada una en el sitio oficial antes de cambiar `sources/registry.yaml`.",
        ]
    return "\n".join(lines) + "\n" if lines else ""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--state", type=Path, help="source-health observation state")
    parser.add_argument("--usage", type=Path, required=True, help="monthly Tavily usage file")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    args = parser.parse_args(argv)
    registry = yaml.safe_load((args.root / "sources" / "registry.yaml").read_text(encoding="utf-8"))
    results = json.loads(args.results.read_text(encoding="utf-8")) if args.results.exists() else []
    observations = {}
    if args.state and args.state.exists():
        observations = (yaml.safe_load(args.state.read_text(encoding="utf-8")) or {}).get("observations", {})
    usage = load_usage(args.usage, args.as_of.strftime("%Y-%m"))
    session = requests.Session()
    text = report(
        registry["sources"], results, observations, usage, os.getenv("TAVILY_API_KEY") or None, transport=session
    )
    args.output.write_text(text, encoding="utf-8")
    args.usage.write_text(json.dumps(usage, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
