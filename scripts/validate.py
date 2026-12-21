#!/usr/bin/env python3
"""Validate _data/repos.json. Use --remote in CI to confirm each repo exists and is public."""
import json, os, re, sys, urllib.request, urllib.error
from datetime import date

CATEGORIES = ["Developer Tools", "CLI", "Web Apps", "AI and ML", "Libraries", "Mobile", "Games",
              "Education", "Self-hosted", "Productivity", "Design", "Data"]
REQUIRED = ["name", "repo", "description", "category", "added"]
BANNED = re.compile(r"star[\s-]*(for|4)[\s-]*star|s4s|like[\s-]*4[\s-]*like|follow[\s-]*back|please star|star (me|us)|give.*a star", re.I)
REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")

def remote_ok(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}", headers={"User-Agent": "repohunt-ci"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    try:
        d = json.load(urllib.request.urlopen(req, timeout=15))
    except urllib.error.HTTPError as e:
        return f"GitHub returned {e.code}"
    if d.get("archived"): return "repo is archived"
    if d.get("private"): return "repo is private"
    return None

def main():
    path = os.path.join(os.path.dirname(__file__), "..", "_data", "repos.json")
    errors, seen = [], set()
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        sys.exit(f"repos.json is not valid JSON: {e}")
    for i, r in enumerate(data):
        tag = f"entry {i + 1} ({r.get('repo', '?')})"
        for k in REQUIRED:
            if not r.get(k): errors.append(f"{tag}: missing '{k}'")
        repo = r.get("repo", "")
        if repo and not REPO.match(repo): errors.append(f"{tag}: repo must look like owner/name")
        if repo.lower() in seen: errors.append(f"{tag}: duplicate repo")
        seen.add(repo.lower())
        if r.get("category") not in CATEGORIES: errors.append(f"{tag}: category must be one of {CATEGORIES}")
        n = len(r.get("description", ""))
        if not 20 <= n <= 160: errors.append(f"{tag}: description must be 20 to 160 characters (is {n})")
        if BANNED.search(json.dumps(r)): errors.append(f"{tag}: star, like or follow exchange wording is not allowed")
        try: date.fromisoformat(r.get("added", ""))
        except ValueError: errors.append(f"{tag}: 'added' must be YYYY-MM-DD")
        if "--remote" in sys.argv and repo and REPO.match(repo):
            msg = remote_ok(repo)
            if msg: errors.append(f"{tag}: {msg}")
    if errors:
        print("\n".join("ERROR " + e for e in errors)); sys.exit(1)
    print(f"OK: {len(data)} repos valid")

if __name__ == "__main__":
    main()
