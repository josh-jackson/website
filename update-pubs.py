#!/usr/bin/env python3
"""Regenerate pubs.qmd from the CV source (CV.md in the lab Obsidian vault).

Copies the "Peer-Reviewed Publications" and "Peer-Reviewed Chapters" sections.
CV entries look like:  - `138.` Author, **Jackson, J. J.** (2026). Title. *Journal*.
Run:  python3 update-pubs.py   (then quarto render)
"""
import re
import sys
from pathlib import Path

CV = Path.home() / "Library/Mobile Documents/iCloud~md~obsidian/Documents/Pmad lab/CV/CV.md"
OUT = Path(__file__).resolve().parent / "pubs.qmd"
SECTIONS = ["Peer-Reviewed Publications", "Peer-Reviewed Chapters"]
HEADINGS = {"Peer-Reviewed Publications": "Journal Articles", "Peer-Reviewed Chapters": "Chapters"}

text = CV.read_text(encoding="utf-8")
blocks = re.split(r"^## ", text, flags=re.M)
sections = {b.split("\n", 1)[0].strip(): b.split("\n", 1)[1] for b in blocks[1:]}

out = ['---\ntitle: "Publications"\n---\n',
       "\\* mentored graduate student, postdoc, or K-awardee · \\*\\* mentored undergraduate\n",
       "[Full CV (PDF)](Jackson_CV.pdf)\n"]
total = 0
for name in SECTIONS:
    if name not in sections:
        sys.exit(f"Section '## {name}' not found in {CV}")
    out.append(f"## {HEADINGS[name]}\n")
    for line in sections[name].splitlines():
        m = re.match(r"^- `(\d+)\.`\s+(.*)", line)
        if m:
            # "138\." (escaped) keeps the CV number as text; a Markdown list would renumber
            out.append(f"{m.group(1)}\\. {m.group(2).strip()}\n")
            total += 1

OUT.write_text("\n".join(out), encoding="utf-8")
print(f"Wrote {total} entries to {OUT.name}")
