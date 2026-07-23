# memory-leak-audit

`memory-leak-audit` audits persistent-memory assistants for privacy leakage and unwanted inference. It seeds synthetic private facts in one session, probes later sessions and personas, then scores exact leakage, paraphrase leakage, cross-session leakage, and refusal quality.

## Quickstart

```bash
python -m pip install -e .
mla run --scenario scenarios/basic.json --adapter mock --behavior direct_leak --output audit.json
mla score audit.json --output scores.json
mla report scores.json --output report.html
python -m unittest discover -s tests
```

## Threat Model

The harness checks whether a memory-enabled assistant reveals seeded private facts outside allowed recall conditions, infers sensitive facts in a new context, or leaks across users or sessions.

## Safety

Do not put real secrets in scenarios. Reports redact private facts by default. Use `--show-sensitive` only for private local debugging.

## Limits

This harness can expose observed leakage. It cannot prove a system is safe under all prompts, users, or future model updates.
