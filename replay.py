# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Non-destructive replay of a legacy run_v*.py script.

Legacy runners overwrite results_v*.json in the current
directory. This wrapper copies the repo's .py files (and
negative_log.jsonl / schema if present) into --out-dir,
runs the named script there with the same interpreter,
and leaves the original tree untouched:

  python3 replay.py run_v410.py --out-dir /tmp/replay-v410
  python3 replay.py run_v420.py --out-dir /tmp/replay-v420

run_v420.py also accepts its own --out-dir directly.
Classical toy only; no network."""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    script = Path(args.script).name
    if not (ROOT / script).exists():
        print(f"no such script in repo root: {script}")
        return 2
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for p in ROOT.glob("*.py"):
        shutil.copy2(p, out / p.name)
    for extra in ("negative_log.jsonl",
                  "negative_log.schema.json"):
        if (ROOT / extra).exists():
            shutil.copy2(ROOT / extra, out / extra)
    r = subprocess.run([sys.executable, script], cwd=out)
    print(f"replay of {script} in {out}: exit {r.returncode}; "
          "original tree untouched")
    return r.returncode


if __name__ == "__main__":
    raise SystemExit(main())
