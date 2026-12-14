#!/usr/bin/env python3
"""
apply-nav-type.py — thicker, bigger nav words.

Lenny, 2026-12-13 (after the nav became Feed / Field Guide / Brands / About):
"Let's make the words a little thicker and bigger"

  desktop nav  10px / 400  ->  12px / 600
  mobile menu  13px / 400  ->  15px / 600

JetBrains Mono 600 is added to each page's Google Fonts request so the weight
is real, not browser faux-bold. One marked <style> block per page, placed last
in <head> so it wins over the per-page rules (brand pages set 9.5px).

Idempotent. Dry-run by default; --apply writes. Skips research/ and held*/.
"""
import glob, re, sys

APPLY = "--apply" in sys.argv
MARK = "/*TGI-NAV-TYPE-V1*/"
CSS = ("<style>" + MARK +
       ".nav-links a{font-size:12px!important;font-weight:600!important;letter-spacing:.12em!important}"
       ".nav-drawer a{font-size:15px!important;font-weight:600!important}"
       "</style>\n")

changed = 0
for f in sorted(glob.glob("**/*.html", recursive=True)):
    if f.startswith(("research/", "held")):
        continue
    s = open(f, encoding="utf-8").read()
    if 'class="nav-links"' not in s and 'class="nav-drawer"' not in s:
        continue
    n = re.sub(r"JetBrains\+Mono:wght@[0-9;]+", "JetBrains+Mono:wght@400;500;600", s)
    if MARK not in n:
        n = n.replace("</head>", CSS + "</head>", 1)
    if n != s:
        changed += 1
        if APPLY:
            open(f, "w", encoding="utf-8").write(n)
print(("wrote" if APPLY else "DRY RUN — would change"), changed, "file(s)")
