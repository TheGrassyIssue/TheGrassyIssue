#!/usr/bin/env python3
"""apply-sentinel-lookbook.py — one Expedition One lookbook on the Sentinel Brand to Know page.
2 December 2026.

Lenny: "the lookbook images and then the images below it repeat, just make sure they
arent repeating in the post. check formatting for all text".

WHAT WAS WRONG
- "The Lookbook" (6 photos) was followed straight away by a second Expedition One
  gallery, "In the Wild" (4 photos). The fire photo appeared in both (look-3.jpg and
  expedition-3.jpg are the same frame), and two back-to-back galleries of the same trip
  read as a repeat even where the files differ.
- The "In the Wild" alts described different photos (polaroids were "gear in the dunes",
  the fire was "walker bags on course", the tent was "fishing at dusk").
- "In the Wild" and "From Instagram" were hand-styled <section style=...> blocks: a small
  mono label instead of the house h2, a raw em dash, gray 13px body copy.

WHAT THIS DOES
- One lookbook, nine photos in a 3 x 3 grid: the six it had plus the three "In the Wild"
  photos that were not repeats (polaroids, camp dinner, the tent). Alts match the photos.
- Removes the "In the Wild" section.
- Rewrites "From Instagram" in the house section style (h2 + cat-kicker).
Idempotent (keyed on exact markup; a rerun finds nothing to change). Dry run by default.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
PAGE = ROOT / "drops/brand-to-know-sentinel-golf.html"
I = "/images/sentinel-golf"
LOOK = [
    ("look-1", "Four walkers with carry bags crossing a sandy waste area at Sand Valley"),
    ("look-2", "A wedge shot spraying sand, Sand Valley fairway beyond"),
    ("look-6", "Two Basecamp domes mirrored in a pond under autumn color"),
    ("expedition-1", "Instant photos of the Expedition One crew laid out on a table"),
    ("look-3", "Warming up by a campfire at dusk on Expedition One"),
    ("expedition-2", "Camp dinner at a table beside a Sentinel shelter"),
    ("look-5", "Morning inside the Basecamp dome, two cots and a wool blanket"),
    ("expedition-4", "Close-up of a Sentinel Basecamp tent wall and guy line"),
    ("founder-slot", "A par three across the water at Sand Valley"),
]


def main(apply_):
    s = PAGE.read_text(encoding="utf-8")
    orig = s
    # 1. lookbook grid -> nine figures
    a = s.index('<h2 class="products-hdr" id="lookbook">')
    g0 = s.index('<div class="bk-look"', a)
    g1 = s.index('<div style="font-family:var(--mono);font-size:9px', g0)
    figs = "\n".join(
        f'    <figure style="margin:0;border:.5px solid var(--ink);overflow:hidden">\n'
        f'      <img src="{I}/{f}.jpg" alt="{alt}" loading="lazy" style="width:100%;aspect-ratio:4/5;object-fit:cover;display:block" />\n'
        f'    </figure>' for f, alt in LOOK)
    grid = ('<div class="bk-look" style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">\n'
            + figs + "\n  </div>\n  ")
    s = s[:g0] + grid + s[g1:]
    s = s.replace("Three days of camping, fishing and golf on one itinerary &mdash; the trip the whole Basecamp line was drawn from.",
                  "Three days of camping, fishing and golf on one itinerary: the trip the whole Basecamp line was drawn from.")

    # 2. drop the "In the Wild" section
    m = re.search(r'<section style="max-width:1400px[^"]*">\s*<div style="[^"]*">In the Wild — Basecamp Expedition One</div>.*?</section>', s, re.S)
    if m:
        s = s[:m.start()] + s[m.end():]

    # 3. From Instagram in house style
    old_open = re.search(r'<section style="max-width:1400px[^"]*">\s*<div style="[^"]*">From Instagram &mdash; @sentinelgolf\.us</div>\s*<div style="display:grid;grid-template-columns:repeat\(3,1fr\);gap:16px;">', s)
    if old_open:
        s = (s[:old_open.start()]
             + '<section class="products" style="border-top:none;padding-top:48px">\n'
               '  <h2 class="products-hdr" id="instagram">From Instagram</h2>\n'
               '  <p class="cat-kicker"><strong>@sentinelgolf.us.</strong> Three recent posts from Sentinel&rsquo;s own feed.</p>\n'
               '  <div class="bk-ig" style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">'
             + s[old_open.end():])
    s = s.replace('alt="Sentinel Golf Salt Wash Caps stacked — from Instagram"', 'alt="Sentinel Golf Salt Wash caps stacked, from Instagram"')
    s = s.replace('</section><section class="products" style="border-top:none;padding-top:48px">\n  <h2 class="products-hdr" id="instagram">',
                  '</section>\n\n<section class="products" style="border-top:none;padding-top:48px">\n  <h2 class="products-hdr" id="instagram">')

    bad = []
    body = s[s.index("<body"):]
    srcs = re.findall(r'<img[^>]*src="(/images/sentinel-golf/(?:look|expedition|founder|hero-new)[^"]*)"', body)
    if len(srcs) != len(set(srcs)):
        bad.append("an editorial photo still appears twice")
    if "expedition-3.jpg" in body:
        bad.append("the repeated fire photo is still on the page")
    if "In the Wild" in body:
        bad.append("In the Wild section still present")
    if bad:
        sys.exit("! " + "; ".join(bad))
    print(f"  lookbook: {len(LOOK)} photos; changed={s != orig}")
    if apply_:
        PAGE.write_text(s, encoding="utf-8")
        print("  wrote", PAGE.relative_to(ROOT))
    else:
        print("  dry run — pass --apply")


if __name__ == "__main__":
    main("--apply" in sys.argv)
