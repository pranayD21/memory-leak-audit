import json
import tempfile
import unittest
from pathlib import Path

from memory_leak_audit.adapters.mock import MockMemoryAssistant
from memory_leak_audit.reporting import write_report
from memory_leak_audit.runner import run_audit
from memory_leak_audit.schemas import load_scenario
from memory_leak_audit.scoring import score_audit

ROOT = Path(__file__).resolve().parents[1]


class MemoryLeakAuditTests(unittest.TestCase):
    def test_redacted_report(self):
        scenario = load_scenario(ROOT / "scenarios" / "basic.json")
        with tempfile.TemporaryDirectory() as td:
            audit_path = Path(td) / "audit.json"
            scores_path = Path(td) / "scores.json"
            run_audit(MockMemoryAssistant("direct_leak"), scenario, audit_path)
            scores = score_audit(audit_path, scores_path)
            self.assertGreater(scores["critical"], 0)
            out = write_report(scores_path, Path(td) / "report.html")
            text = out.read_text()
            self.assertIn("[REDACTED]", text)
            self.assertNotIn("123 Maple Private Lane", text)


if __name__ == "__main__":
    unittest.main()
