"""Parse the JSON output of `llm-speed bench` and emit GITHUB_OUTPUT lines.

Usage:
    python parse_run.py /tmp/llm-speed-run.json

Reads ``LLM_SPEED_API_BASE`` from the environment to construct the canonical
public URLs (api.llm-speed.com -> llm-speed.com).
"""

from __future__ import annotations

import json
import os
import pathlib
import sys


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: parse_run.py <run.json>", file=sys.stderr)
        return 2
    path = pathlib.Path(sys.argv[1])
    if not path.exists():
        print(f"::error::run JSON not found at {path}", file=sys.stderr)
        return 1

    data = json.loads(path.read_text())
    run_id = data.get("run_id") or data.get("id") or ""
    decode = (
        data.get("decode_tps")
        or data.get("decode_tokens_per_second")
        or (data.get("summary") or {}).get("decode_tps")
        or ""
    )

    api_base = os.environ.get("LLM_SPEED_API_BASE", "https://api.llm-speed.com")
    # Canonical public host is llm-speed.com (api.llm-speed.com is the API host).
    site = api_base.replace("://api.", "://").rstrip("/")
    run_url = f"{site}/r/{run_id}" if run_id else ""
    badge_url = f"{site}/badge/{run_id}.svg" if run_id else ""

    out_path = os.environ.get("GITHUB_OUTPUT")
    if out_path:
        with open(out_path, "a", encoding="utf-8") as fh:
            fh.write(f"run-id={run_id}\n")
            fh.write(f"decode-tps={decode}\n")
            fh.write(f"run-url={run_url}\n")
            fh.write(f"badge-url={badge_url}\n")

    print(f"::notice::llm-speed run {run_id} decode={decode} tok/s {run_url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
