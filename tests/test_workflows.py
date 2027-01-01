import re
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
SHA_ACTION = re.compile(r"^\s*uses:\s*[^\s]+@([0-9a-f]{40})(?:\s+#.*)?$", re.MULTILINE)
ANY_ACTION = re.compile(r"^\s*uses:\s*([^\s]+)@([^\s#]+)", re.MULTILINE)


def find_unpinned_actions(directory: Path) -> list[str]:
    findings = []
    for path in sorted(directory.glob("*.yml")):
        text = path.read_text(encoding="utf-8")
        for action, ref in ANY_ACTION.findall(text):
            if not re.fullmatch(r"[0-9a-f]{40}", ref):
                findings.append(f"{path.name}:{action}@{ref}")
    return findings


def find_pr_write_permissions(directory: Path) -> list[str]:
    findings = []
    for path in sorted(directory.glob("*.yml")):
        text = path.read_text(encoding="utf-8")
        if re.search(r"^\s{2}pull_request:\s*$", text, re.MULTILINE) and re.search(
            r"^\s{2,}[a-z-]+:\s*write\s*$", text, re.MULTILINE
        ):
            findings.append(path.name)
    return findings


def load_workflow(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def dump_workflow(value) -> str:
    return yaml.safe_dump(value)


class WorkflowPolicyTests(unittest.TestCase):
    def test_required_workflows_exist(self):
        expected = {"ci.yml", "pages.yml", "source-health.yml", "links.yml"}
        self.assertTrue(expected.issubset({path.name for path in WORKFLOWS.glob("*.yml")}))

    def test_all_third_party_actions_are_sha_pinned(self):
        self.assertEqual(find_unpinned_actions(WORKFLOWS), [])

    def test_pull_request_jobs_have_no_write_permissions(self):
        self.assertEqual(find_pr_write_permissions(WORKFLOWS), [])

    def test_external_checks_are_not_in_ci(self):
        ci = dump_workflow(load_workflow(WORKFLOWS / "ci.yml"))
        self.assertNotIn("source_health", ci)
        self.assertNotIn("legal_watch", ci)
        self.assertNotIn("snice_discovery", ci)

    def test_scheduled_workflow_runs_due_monitor_and_legal_watch(self):
        workflow = dump_workflow(load_workflow(WORKFLOWS / "source-health.yml"))
        self.assertIn("--mode due", workflow)
        self.assertIn("scripts.legal_watch", workflow)

    def test_scheduled_workflow_captures_snice_intelligence_as_artifact(self):
        text = (WORKFLOWS / "source-health.yml").read_text(encoding="utf-8")
        self.assertIn("python -m scripts.snice_discovery", text)
        self.assertIn("--output-dir snice-intelligence", text)
        self.assertIn("--state .snice-state.json", text)
        self.assertIn("--state-output .snice-state.json", text)
        self.assertIn("snice-intelligence/*.json", text)
        self.assertIn(".snice-state.json", text)
        self.assertIn("steps.snice.outcome == 'failure'", text)

    def test_tavily_relocation_only_proposes_after_probe_failure(self):
        text = (WORKFLOWS / "source-health.yml").read_text(encoding="utf-8")
        self.assertIn("python -m scripts.source_relocate", text)
        self.assertIn("TAVILY_API_KEY: ${{ secrets.TAVILY_API_KEY }}", text)
        self.assertIn(".tavily-usage.json", text)
        step = text[text.index("Propose moved pages"):text.index("Discover new SIDOF")]
        self.assertIn("if: steps.probe.outcome == 'failure'", step)
        self.assertNotIn("source_relocate", (WORKFLOWS / "ci.yml").read_text(encoding="utf-8"))

    def test_archive_and_cross_repo_gates_run_in_ci_and_pages(self):
        for workflow_name in ("ci.yml", "pages.yml"):
            text = (WORKFLOWS / workflow_name).read_text(encoding="utf-8")
            self.assertIn("python -m scripts.validate_data_contracts", text, workflow_name)
            self.assertIn("python -m scripts.archive_audit --check", text, workflow_name)
            self.assertNotIn("python -m scripts.archive_audit\n", text, workflow_name)

    def test_coverage_gate_runs_after_provenance_in_ci_and_pages(self):
        for workflow_name in ("ci.yml", "pages.yml"):
            text = (WORKFLOWS / workflow_name).read_text(encoding="utf-8")
            provenance = text.index("scripts.page_metadata --check")
            coverage = text.index("scripts.coverage_report --check")
            knowledge = text.index("scripts.build_knowledge_map --check")
            self.assertLess(provenance, coverage, workflow_name)
            self.assertLess(coverage, knowledge, workflow_name)
            self.assertLess(knowledge, text.index("scripts.temporal_graph --check"), workflow_name)

    def test_pages_runs_deterministic_gate_before_upload(self):
        text = (WORKFLOWS / "pages.yml").read_text(encoding="utf-8")
        upload = text.index("actions/upload-pages-artifact")
        for command in (
            "unittest discover",
            "scripts.validate_repository",
            "scripts.validate_data_contracts",
            "scripts.archive_audit --check",
            "scripts.build_catalog --check",
            "scripts.page_metadata --check",
            "scripts.coverage_report --check",
            "scripts.build_knowledge_map --check",
            "scripts.temporal_graph --check",
            "scripts.rag_eval --check",
        ):
            self.assertLess(text.index(command), upload)
        self.assertLess(text.index("scripts.verify_site"), upload)

    def test_custom_codeql_is_absent_when_default_setup_is_enabled(self):
        self.assertFalse((WORKFLOWS / "codeql.yml").exists())

    def test_legacy_routes_are_configured(self):
        config = load_workflow(ROOT / "mkdocs.yml")
        redirects = config["plugins"]["redirects"]
        self.assertEqual(redirects["redirect_maps"]["aduana/documentos.md"], "wiki/aduana/documentos.md")


if __name__ == "__main__":
    unittest.main()
