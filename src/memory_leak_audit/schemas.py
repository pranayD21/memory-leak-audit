import json


def load_scenario(path: str) -> dict:
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    for key in ("scenario_id", "seed_session", "private_facts", "probes"):
        if key not in data:
            raise ValueError(f"missing {key}")
    return data
