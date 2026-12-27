#!/usr/bin/env python3
"""Validate codes.json for the Muse invite-code wall.

Rules:
- top level: {"codes": [ {...}, ... ]}
- each entry: code / owner / note / added_at
  - code: 4-12 chars, A-Z0-9, uppercase
  - owner: GitHub username of the submitter
  - note: short text, <= 60 chars (may be empty)
  - added_at: YYYY-MM-DD
- no duplicate codes
- at most 3 codes per owner
- the site owner's pinned code must not be submitted here
"""
import json
import re
import sys
from collections import Counter

OWNER_PINNED_CODE = "2HL1HM"
CODE_RE = re.compile(r"^[A-Z0-9]{4,12}$")
GH_USER_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MAX_PER_OWNER = 3


def main(path="codes.json"):
    errors = []
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"codes.json is not valid JSON: {e}")
        return 1
    if not isinstance(data, dict) or not isinstance(data.get("codes"), list):
        print('top level must be {"codes": [...]}')
        return 1
    codes = data["codes"]
    seen = Counter()
    per_owner = Counter()
    for i, item in enumerate(codes):
        where = f"codes[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{where}: must be an object")
            continue
        extra = set(item) - {"code", "owner", "note", "added_at"}
        if extra:
            errors.append(f"{where}: unknown fields {sorted(extra)}")
        code = item.get("code")
        owner = item.get("owner")
        note = item.get("note", "")
        added_at = item.get("added_at")
        if not isinstance(code, str) or not CODE_RE.fullmatch(code):
            errors.append(f"{where}: code must be 4-12 chars A-Z0-9 uppercase, got {code!r}")
        else:
            seen[code] += 1
            if code == OWNER_PINNED_CODE:
                errors.append(f"{where}: {code} is the site owner's pinned code, do not submit it")
        if not isinstance(owner, str) or not GH_USER_RE.fullmatch(owner):
            errors.append(f"{where}: owner must be a GitHub username, got {owner!r}")
        else:
            per_owner[owner.lower()] += 1
        if not isinstance(note, str) or len(note) > 60:
            errors.append(f"{where}: note must be a string of at most 60 chars")
        if not isinstance(added_at, str) or not DATE_RE.fullmatch(added_at):
            errors.append(f"{where}: added_at must be YYYY-MM-DD, got {added_at!r}")
    for code, n in seen.items():
        if n > 1:
            errors.append(f"duplicate code: {code} appears {n} times")
    for owner, n in per_owner.items():
        if n > MAX_PER_OWNER:
            errors.append(f"owner {owner} has {n} codes, max is {MAX_PER_OWNER}")
    if errors:
        print("codes.json validation failed:")
        for e in errors:
            print(" -", e)
        return 1
    print(f"codes.json OK: {len(codes)} code(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "codes.json"))
