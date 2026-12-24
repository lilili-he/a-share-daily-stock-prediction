#!/usr/bin/env python3
"""Validate the public daily-inference JSON structure."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "latest.json"


def main() -> int:
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    required = {"as_of", "generated_for", "style", "coverage", "market", "candidates", "known_gaps", "disclaimer"}
    missing = required - payload.keys()
    if missing:
        raise SystemExit(f"Missing fields: {sorted(missing)}")

    for candidate in payload["candidates"]:
        fields = {"rank", "name", "code", "close", "stance", "horizon", "evidence", "trigger", "invalidation", "risks"}
        missing = fields - candidate.keys()
        if missing:
            raise SystemExit(f"{candidate.get('code', '?')} missing fields: {sorted(missing)}")
        if not candidate["evidence"] or not candidate["risks"]:
            raise SystemExit(f"{candidate['code']} must include evidence and risks")

    print(f"OK: {len(payload['candidates'])} candidates, data as of {payload['as_of']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
