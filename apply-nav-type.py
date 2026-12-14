#!/usr/bin/env python3
"""
apply-nav-type.py — thicker, bigger nav words.

Lenny, 2026-12-13 (after the nav became Feed / Field Guide / Brands / About):
"Let's make the words a little thicker and bigger"

  desktop nav  10px / 400  ->  12px / 600
  mobile menu  13px / 400  ->  15px / 600

Then: "match the font to the lead title for the other pages" — the nav links
now use the wordmark's face (Editor's Note Text Bold, caps):
  desktop nav  13px / 700 serif     mobile menu  17px / 700 serif
"the font looks a little fuzzy on desktop": the 12px/600 mono was likely
synthetic bold where JetBrains 600 hadn't loaded; the serif bold is a real
local face. Desktop links also get grayscale antialiasing for a crisper edge.
"I dont like this either, too blocky" -> options sheet (nav-font-options.jpg),
Lenny picked D: serif regular, title case.
  desktop nav  16px / 400 serif, title case   mobile menu  22px / 400 serif

JetBrains Mono 600 is added to each page's Google Fonts request so the weight
is real, not browser faux-bold. One marked <style> block per page, placed last
in <head> so it wins over the per-page rules (brand pages set 9.5px).

Idempotent. Dry-run by default; --apply writes. Skips research/ and held*/.
"""
import glob, re, sys

APPLY = "--apply" in sys.argv
MARK = "/*TGI-NAV-TYPE-V1*/"
CSS = ("<style>" + MARK +
       ".nav-links a{font-family:var(--serif)!important;font-size:16px!important;font-weight:400!important;font-style:normal!important;letter-spacing:.01em!important;text-transform:none!important;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;text-rendering:optimizeLegibility}"
       ".nav-drawer a{font-family:var(--serif)!important;font-size:22px!important;font-weight:400!important;font-style:normal!important;letter-spacing:.01em!important;text-transform:none!important}"
       "</style>\n")
BLOCK_RE = re.compile(r"<style>/\*TGI-NAV-TYPE-V1\*/.*?</style>\n?", re.S)

changed = 0
for f in sorted(glob.glob("**/*.html", recursive=True)):
    if f.startswith(("research/", "held")):
        continue
    s = open(f, encoding="utf-8").read()
    if 'class="nav-links"' not in s and 'class="nav-drawer"' not in s:
        continue
    n = re.sub(r"JetBrains\+Mono:wght@[0-9;]+", "JetBrains+Mono:wght@400;500;600", s)
    if MARK in n:
        n = BLOCK_RE.sub(lambda m: CSS, n, count=1)
    else:
        n = n.replace("</head>", CSS + "</head>", 1)
    if n != s:
        changed += 1
        if APPLY:
            open(f, "w", encoding="utf-8").write(n)
print(("wrote" if APPLY else "DRY RUN — would change"), changed, "file(s)")
