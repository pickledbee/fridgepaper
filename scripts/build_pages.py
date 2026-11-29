"""Build FridgePaper pages that are assembled from parts (run from the repository root).

python3 scripts/build_pages.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from page_shell import head, foot

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, "scripts", "parts")

PAGES = [
    ("tools/chore-board.html", "chore-board.body.html",
     "Free Family Chore Board App: Tap, Earn Points, Keep Streaks | FridgePaper",
     "A free chore board for the whole family. Kids tap chores when they're done, earn points, keep daily streaks and cash in rewards you choose. Works on any tablet or phone, no sign-up."),
]

for path, part, title, desc in PAGES:
    with open(os.path.join(PARTS, part), encoding="utf-8") as f:
        body = f.read()
    depth = path.count("/")
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(head(title, desc, path, depth) + body + foot(depth))
    print("built", path)
