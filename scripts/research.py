#!/usr/bin/env python3
"""Read-only exact-tag routing and offline integrity checks. Standard library only."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"RES-[A-Z]+-[0-9]{3}\Z")
CITATION = re.compile(r"\[(S\d+(?:\s*,\s*S\d+)*)\]")
SECTIONS = ("研究發現", "創作轉化", "最小任務輸出", "禁止誤用", "合成例")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def load():
    return json.loads(read("research/index.json"))


def route(db, terms):
    matches, pending, unmatched = {}, {}, []
    for term in terms:
        key = term.strip().casefold()
        hit = False
        for field, dest in (("modules", matches), ("backlog", pending)):
            for row in db[field]:
                if key == row["id"].casefold() or key in {x.casefold() for x in row["tags"]}:
                    dest[row["id"]] = row
                    hit = True
        if not hit:
            unmatched.append(term)
    return {"available": list(matches.values()), "pending": list(pending.values()),
            "unmatched": unmatched}


def check(db):
    errors = []
    def expect(ok, msg):
        if not ok:
            errors.append(msg)

    expect(db.get("version") == 1, "Unsupported index version")
    ids, paths = set(), set()
    entrance = read("research/README.md")
    for group in ("modules", "backlog"):
        for row in db[group]:
            rid = row["id"]
            expect(rid not in ids, f"Duplicate ID {rid}")
            ids.add(rid)
            tags = row["tags"]
            expect(bool(tags) and all(isinstance(t, str) and t.strip() for t in tags),
                   f"{rid}: empty tags")
            expect(len(set(t.casefold() for t in tags)) == len(tags), f"{rid}: duplicate tags")
            if group == "backlog":
                expect(row["status"] == "pending" and "path" not in row and "evidence" not in row,
                       f"{rid}: pending entry must have no available path")
                expect(f"| {rid} | {row['title']} | pending |" in entrance,
                       f"{rid}: missing or stale pending README row")
                continue
            expect(bool(ID.fullmatch(rid)) and row["status"] == "available", f"{rid}: invalid ID/status")
            payload = {}
            for field, prefix in (("path", "research/cards/"), ("evidence", "research/evidence/")):
                path = row[field]
                loc = Path(path)
                expect(path.startswith(prefix) and loc.suffix == ".md" and ".." not in loc.parts
                       and len(loc.parts) == 3, f"{rid}: invalid {field} path")
                if not (ROOT / path).resolve().is_relative_to(ROOT / "research"):
                    errors.append(f"{rid}: unsafe path")
                    continue
                expect(path not in paths, f"{rid}: duplicate path {path}")
                paths.add(path)
                if not (ROOT / path).is_file():
                    errors.append(f"{rid}: missing {path}")
                    continue
                payload[field] = read(path)
                expect(f"({path.removeprefix('research/')})" in entrance,
                       f"{rid}: missing README link {path}")
            if len(payload) != 2:
                continue
            card, evidence = payload["path"], payload["evidence"]
            expected_row = (f"| {row['title']} | [{rid}]({row['path'].removeprefix('research/')}) "
                            f"| [來源]({row['evidence'].removeprefix('research/')}) |")
            expect(expected_row in entrance, f"{rid}: missing or stale available README row")
            expect(f"- ID：{rid}\n" in card and f"- ID：{rid}-E\n" in evidence, f"{rid}: metadata ID mismatch")
            expect(all("## " + section in card for section in SECTIONS), f"{rid}: missing section")
            card_name, ev_name = Path(row["path"]).name, Path(row["evidence"]).name
            expect(f"(../evidence/{ev_name})" in card and f"(../cards/{card_name})" in evidence,
                   f"{rid}: missing reciprocal link")
            declared = re.findall(r"^## (S\d+)\s*$", evidence, re.M)
            cited = {s.strip() for group in CITATION.findall(card) for s in group.split(",")}
            expect(bool(declared) and len(set(declared)) == len(declared) and set(declared) == cited,
                   f"{rid}: citation mismatch")
            for sid in declared:
                section = evidence.split(f"## {sid}\n", 1)[-1].split("\n## ", 1)[0]
                expect(bool(re.search(r"^- URL：https?://\S+", section, re.M)),
                       f"{rid}/{sid}: missing URL")
        # No unindexed cards or evidence.
    actual = {str(p.relative_to(ROOT)) for folder in ("cards", "evidence")
              for p in (ROOT / "research" / folder).glob("*.md")}
    expect(paths == actual, "Unindexed card or evidence file")
    fixtures = [
        (["人格"], {"RES-PSY-001"}, set(), []),
        (["AU"], {"RES-EXP-002"}, set(), []),
        (["幼年", "喪親"], {"RES-DEV-001"}, set(), []),
        (["價值", "情境"], {"RES-PSY-003", "RES-PSY-002"}, set(), []),
        (["視角", "信任"], {"RES-NAR-001", "RES-REL-001"}, set(), []),
        (["RES-EXP-001"], {"RES-EXP-001"}, set(), []),
        (["RES-NAR-002"], {"RES-NAR-002"}, set(), []),
        (["傲嬌", "三無"], {"RES-ACG-001"}, set(), []),
        (["屬性融合", "情境"], {"RES-ACG-002", "RES-PSY-002"}, set(), []),
        (["ACG", "核心女角", "???acg"], {"RES-ACG-001", "RES-ACG-002"}, set(), ["???acg"]),
        (["劍術"], set(), {"RES-BACKLOG-COMBAT"}, []),
        (["人格", "繼承", "???unknown"], {"RES-PSY-001"}, {"RES-BACKLOG-HISTORY"}, ["???unknown"]),
    ]
    for terms, available, pending, unknown in fixtures:
        result = route(db, terms)
        expect({r["id"] for r in result["available"]} == available
               and {r["id"] for r in result["pending"]} == pending
               and result["unmatched"] == unknown, f"Route fixture failed: {terms}")
    if errors:
        print("\n".join("FAIL: " + error for error in errors))
        return 1
    print(f"PASS: {len(db['modules'])} modules, {len(db['backlog'])} pending, {len(fixtures)} route fixtures")
    full_chars = sum(len(read(r["path"])) for r in db["modules"])
    print(f"L1 full corpus: {full_chars} characters (not tokens)")
    for terms, _, _, _ in fixtures:
        result = route(db, terms)
        selected = result["available"]
        size = sum(len(read(r["path"])) for r in selected)
        print(f"{', '.join(terms)}: {len(selected)} L1 cards / {size} characters")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "route"))
    parser.add_argument("terms", nargs="*")
    args = parser.parse_args()
    try:
        db = load()
        if args.mode == "check":
            return check(db)
        if not args.terms:
            parser.error("route requires at least one exact tag or ID")
        result = route(db, args.terms)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
