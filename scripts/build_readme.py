#!/usr/bin/env python3
"""Regenerate the list inside README.md from _data/repos.json. Use --check in CI."""
import json, os, sys
ROOT = os.path.join(os.path.dirname(__file__), "..")
START, END = "<!-- REPOS:START -->", "<!-- REPOS:END -->"

def render():
    data = json.load(open(os.path.join(ROOT, "_data", "repos.json"), encoding="utf-8"))
    out = []
    for cat in sorted({r["category"] for r in data}):
        out.append(f"### {cat}\n")
        for r in sorted((x for x in data if x["category"] == cat), key=lambda x: x["name"].lower()):
            lang = f" `{r['language']}`" if r.get("language") else ""
            out.append(f"- [{r['name']}](https://github.com/{r['repo']}) - {r['description']}{lang}")
        out.append("")
    return "\n".join(out)

def main():
    p = os.path.join(ROOT, "README.md")
    txt = open(p, encoding="utf-8").read()
    a, b = txt.index(START) + len(START), txt.index(END)
    new = txt[:a] + "\n\n" + render() + "\n" + txt[b:]
    if "--check" in sys.argv:
        if new != txt: sys.exit("README.md is out of date. Run: python scripts/build_readme.py")
        print("README up to date"); return
    open(p, "w", encoding="utf-8").write(new); print("README updated")

if __name__ == "__main__":
    main()
