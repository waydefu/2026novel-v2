#!/usr/bin/env python3
"""Preview or reconcile the approved label manifest. Never delete labels."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote

REPO = "waydefu/2026novel-v2"
MANIFEST = Path(__file__).resolve().parents[1] / "governance" / "labels.json"

def gh(*args):
    # REST via `gh api` only: porcelain (`gh label ...`) is unavailable in some environments.
    return subprocess.check_output(["gh", "api", *args], text=True)

def list_labels():
    labels, page = [], 1
    while True:
        batch = json.loads(gh(f"repos/{REPO}/labels?per_page=100&page={page}"))
        labels += batch
        if len(batch) < 100:
            return labels
        page += 1

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write planned additions/updates")
    args = parser.parse_args()
    desired = json.loads(MANIFEST.read_text(encoding="utf-8"))
    names = [entry["name"] for entry in desired]
    if len(names) != len(set(names)):
        raise SystemExit("duplicate label names in manifest")
    if any(not re.fullmatch(r"[0-9A-Fa-f]{6}", entry["color"]) for entry in desired):
        raise SystemExit("invalid label color in manifest")
    existing = {entry["name"]: entry for entry in list_labels()}
    for entry in desired:
        name, color, desc = entry["name"], entry["color"], entry["description"]
        old = existing.get(name)
        if old and old["color"].lower() == color.lower() and (old["description"] or "") == desc:
            continue
        action = "edit" if old else "create"
        print(f"{action}: {name} #{color} — {desc}", flush=True)
        if args.apply:
            fields = ["-f", f"color={color}", "-f", f"description={desc}"]
            if old:
                gh("-X", "PATCH", f"repos/{REPO}/labels/{quote(name, safe='')}", *fields)
            else:
                gh("-X", "POST", f"repos/{REPO}/labels", "-f", f"name={name}", *fields)
    print("Applied manifest (unlisted labels preserved)." if args.apply
          else "Preview only; rerun with --apply to write.")

if __name__ == "__main__":
    main()
