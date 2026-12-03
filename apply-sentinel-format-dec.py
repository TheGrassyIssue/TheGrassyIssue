#!/usr/bin/env python3
"""apply-sentinel-format-dec.py — text formatting pass on the Sentinel Brand to Know page.
2 December 2026. Lenny: "check formatting for all text".

Measured on the rendered page (1280px), not guessed:
- Section decks: the Collection decks render 21px, centered, no rule; the decks under
  "In His Words", "The Lookbook" and "From Instagram" rendered 15px, flush left with a
  3px rule, under a centered heading. Those three sections carry no data-btk marker, so
  the centered rule never reached them. Fixed with a scoped style, not new markers
  (btk-template.py treats unknown markers as disposable).
- Pull quotes: both rendered as a 900px box pinned to the left edge (a later sheet resets
  margin to 0). Centered.
- The founder block and the lookbook grid were 1100px wide and pinned left. Centered.
- Two product names in all caps (SCOUT — GOLDENROD RX30, T.P.S. — SLATE GRAY) among
  title-case names. Title case.
- Header meta said 22 pieces; the page now carries 32 (22 + Expedition 002's 10).
- FAQ called Sand Valley "the second Basecamp Expedition"; the lookbook and Sentinel's
  own numbering call it Expedition One, and Expedition 002 is Bandon.
Idempotent. Dry run by default.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
PAGE = ROOT / "drops/brand-to-know-sentinel-golf.html"
MARK = '<style id="tgi-sentinel-fmt-dec">'
CSS = MARK + """
section.products > .cat-kicker{font-family:var(--serif);font-size:21px;line-height:1.6;color:var(--ink);
  max-width:620px;margin:0 auto 44px;padding:0;border:0;text-align:center}
.pull-quote .pull-quote-inner{margin-left:auto!important;margin-right:auto!important}
.bk-founder,.bk-look{margin-left:auto;margin-right:auto}
.bk-look + div{max-width:1100px;margin-left:auto;margin-right:auto}
.bk-ig img{aspect-ratio:4/5!important}
@media(max-width:640px){section.products > .cat-kicker{font-size:18px;margin-bottom:32px}
  #exp2 .products-hdr{text-align:center}}
</style>
"""
REPL = [
    ("SCOUT &mdash; GOLDENROD RX30", "Scout &mdash; Goldenrod RX30"),
    ("SCOUT — GOLDENROD RX30", "Scout — Goldenrod RX30"),
    ("T.P.S. &mdash; SLATE GRAY", "T.P.S. &mdash; Slate Gray"),
    ("T.P.S. — SLATE GRAY", "T.P.S. — Slate Gray"),
    ("<span>22 Pieces</span>", "<span>32 Pieces</span>"),
    ("The second Basecamp Expedition capsule, shot at Sand Valley,", "The Expedition One capsule, shot at Sand Valley,"),
    # Instagram tiles: Sentinel's product shots sit on stark white; the -s copies have the
    # white background toned to the house stone (232,226,214)
    ("/images/sentinel-golf/ig-DbJAVhCuVgo.jpg\"", "/images/sentinel-golf/ig-DbJAVhCuVgo-s.jpg\""),
    ("/images/sentinel-golf/ig-DaA7HBtgEv-.jpg\"", "/images/sentinel-golf/ig-DaA7HBtgEv--s.jpg\""),
    ("/images/sentinel-golf/ig-DZp1MQQjsTZ.jpg\"", "/images/sentinel-golf/ig-DZp1MQQjsTZ-s.jpg\""),
]


def main(apply_):
    s = PAGE.read_text(encoding="utf-8")
    orig = s
    if MARK in s:
        a = s.index(MARK)
        s = s[:a] + s[s.index("</style>", a) + len("</style>\n"):]
    i = s.index("</head>")
    s = s[:i] + CSS + s[i:]
    counts = {}
    for a, b in REPL:
        counts[a[:28]] = s.count(a)
        s = s.replace(a, b)
    left = [a for a, _ in REPL if a in s]
    if left:
        sys.exit("! still present: " + ", ".join(left))
    print("  replacements:", {k: v for k, v in counts.items() if v})
    print(f"  changed={s != orig}")
    if apply_:
        PAGE.write_text(s, encoding="utf-8")
        print("  wrote", PAGE.relative_to(ROOT))
    else:
        print("  dry run — pass --apply")


if __name__ == "__main__":
    main("--apply" in sys.argv)
