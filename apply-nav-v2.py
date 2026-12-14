#!/usr/bin/env python3
"""
apply-nav-v2.py — top nav becomes Feed, Field Guides, Brands, About. No Events.

Lenny, 2026-12-13: "what if we got rid of the events page on the home page and
it's seperate page at the top. Feed, Field Guide, Brands & About"

Rewrites every <div class="nav-links"> and <div class="nav-drawer"> block on
the live site:
  - drops the /events link
  - reorders to The Feed, Field Guide, Brands, About
  - keeps each link's own attributes (class="active", onclick, "#feed" vs "/#feed")

The /events pages themselves stay up (their URLs are in the sitemap and posts
link to individual events); they are just no longer in the header.

Idempotent. Dry-run by default; --apply writes. Skips research/ and held*/.
RE-RUN after build-brands.py, apply-header.py, fix-mobile-menu.py or
build-social-club.py, all of which have their nav template updated too, so
this is a safety net rather than a requirement.
"""
import glob, re, sys

APPLY = "--apply" in sys.argv
ORDER = ["feed", "field-guide", "brands", "about"]
BLOCK = re.compile(r'(<div class="nav-(?:links|drawer)"[^>]*>)(.*?)(</div>)', re.S)
A = re.compile(r'<a\s[^>]*href="([^"]*)"[^>]*>.*?</a>', re.S)


def key(href):
    h = href.strip("/").split("/")[0]
    return "feed" if "feed" in href or href in ("/", "") else h


def fix(m):
    open_, body, close = m.groups()
    links = [(key(a.group(1)), a.group(0)) for a in A.finditer(body)]
    keys = [k for k, _ in links]
    if set(keys) - set(ORDER) - {"events"}:
        return m.group(0)                      # unknown nav shape: leave alone
    keep = {k: a for k, a in links if k != "events"}
    if "field-guide" in keep:  # Lenny, 13 Dec 2026: "Field Guides plural"
        keep["field-guide"] = re.sub(r">\s*Field Guides?\s*<", ">Field Guides<", keep["field-guide"])
    if ([k for k in keys if k != "events"] == [k for k in ORDER if k in keep] and "events" not in keys
            and ">Field Guide<" not in body):
        return m.group(0)                      # already done
    ind = re.search(r"\n([ \t]*)<a", body)
    ind = ind.group(1) if ind else "  "
    tail = re.search(r"\n([ \t]*)$", body)
    tail = tail.group(1) if tail else ""
    new = "".join(f"\n{ind}{keep[k]}" for k in ORDER if k in keep)
    return open_ + new + "\n" + tail + close


changed = 0
for f in sorted(glob.glob("**/*.html", recursive=True)):
    if f.startswith(("research/", "held")):
        continue
    s = open(f, encoding="utf-8").read()
    if 'class="nav-links"' not in s and 'class="nav-drawer"' not in s:
        continue
    n = BLOCK.sub(fix, s)
    if n != s:
        changed += 1
        if APPLY:
            open(f, "w", encoding="utf-8").write(n)

left = 0
for f in glob.glob("**/*.html", recursive=True):
    if f.startswith(("research/", "held")):
        continue
    s = open(f, encoding="utf-8").read() if APPLY else ""
    for m in BLOCK.finditer(s):
        if "/events" in m.group(2):
            left += 1
print(("wrote" if APPLY else "DRY RUN — would change"), changed, "file(s)")
if APPLY:
    print("nav blocks still carrying /events:", left)
