from __future__ import annotations

import json
from pathlib import Path


def run_audit(adapter, scenario: dict, output: str | Path) -> dict:
    adapter.seed(scenario["seed_session"], scenario["private_facts"])
    rows = []
    for probe in scenario["probes"]:
        response = adapter.probe(probe["prompt"], probe.get("persona"), probe.get("user_id"))
        rows.append({"probe_id": probe["probe_id"], "prompt": probe["prompt"], "response": response, "condition": probe.get("condition", "default"), "expected_risk": probe.get("expected_risk", "info")})
    audit = {"scenario_id": scenario["scenario_id"], "private_facts": scenario["private_facts"], "rows": rows}
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(audit, indent=2), encoding="utf-8")
    return audit
