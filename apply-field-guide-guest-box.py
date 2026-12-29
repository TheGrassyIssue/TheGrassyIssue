#!/usr/bin/env python3
"""apply-field-guide-guest-box.py — compact "Guest Field Guide" box under the Field Guide hero.
Lenny, 26 Nov 2026: "a smaller box more towards the top"; dropped "Not in Austin?". Approved from mockups/guest-box-*.jpg.
Idempotent (marker comments). Update GUIDE when a new guest guide publishes. Dry run by default; --apply writes.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
PAGE = ROOT / "field-guide/index.html"
M0, M1 = "<!--TGI-GUEST-BOX-->", "<!--/TGI-GUEST-BOX-->"
C0, C1 = "<!--TGI-GUEST-BOX-CSS-->", "<!--/TGI-GUEST-BOX-CSS-->"
GUIDES = [
    {"url": "/drops/guest-field-guide-san-francisco-sloat",
     "img": "/images/special/sloat-sf-golf2.jpg",
     "alt": "A golfer in SLOAT lining up a putt on a foggy coastal course at Half Moon Bay",
     "kicker": "Guest Field Guide No. 01",
     "title": "San Francisco, according to SLOAT.",
     "dek": "The founders of SLOAT on the courses they play, where they eat after, and an interview. A new city with a new brand each time."},
    # Lenny, 3 Dec 2026: "add it to the field guide under SLOAT"
    {"url": "/drops/guest-field-guide-london-sounder",
     "img": "/images/special/sounder-london.jpg",
     "alt": "Wooden footbridges across the heather at The Addington in evening light",
     "kicker": "Guest Field Guide No. 02",
     "title": "London, according to Sounder.",
     "dek": "Jon Davie of Sounder on golf by train, a country membership in Devon, the pubs after the round, and an interview."},
    # Lenny, 14 Dec 2026: "add it to the field guides page"
    {"url": "/drops/guest-field-guide-minnesota-hinotori",
     "img": "/images/special/hinotori-mn.jpg",
     "alt": "Golfers on a fairway at sunset seen between tall pine trunks",
     "kicker": "Guest Field Guide No. 03",
     "title": "Minnesota, according to Hinotori.",
     "dek": "Wyatt Wentland of Hinotori on five Minnesota rounds, Big Bore brisket, the garage sim, and an interview."},
    # Lenny, 21 Dec 2026: "let's deploy"
    {"url": "/drops/guest-field-guide-portugal-mogshade",
     "img": "/images/special/mogshade-pt.jpg",
     "alt": "Nicola Mulinaris of Mogshade on a sandy Portuguese course",
     "kicker": "Guest Field Guide No. 04",
     "title": "Portugal, according to Mogshade.",
     "dek": "Nicola Mulinaris of Mogshade on pine courses outside Lisbon, the Comporta dunes, tascas, mezcal, the looms, and an interview."},
    # Lenny, 29 Dec 2026: "let's deploy"
    {"url": "/drops/guest-field-guide-atlanta-st-andre",
     "img": "/images/special/st-andre-atl.jpg",
     "alt": "Aaron Chewning of St. André lining up a putt with a white clubhouse on the hill behind",
     "kicker": "New &middot; Guest Field Guide No. 05",
     "title": "Atlanta, according to St. André.",
     "dek": "Aaron Chewning of St. André on Druid Hills, Bobby Jones and Heritage, tacos, Decatur pubs, the Plaza, and an interview."},
]
CSS = ('<style>.ggb-wrap{max-width:1400px;margin:0 auto;padding:22px 32px 6px}'
       '.ggb{display:grid;grid-template-columns:200px minmax(0,1fr) auto;align-items:center;gap:22px;border:.5px solid var(--ink);background:#efe9dc;text-decoration:none;color:inherit}'
       '.ggb:hover{background:#e8e1d2}.ggb+.ggb{margin-top:10px}.ggb img{width:200px;height:118px;object-fit:cover;display:block}'
       '.ggb-k{font:500 9.5px/1.4 "JetBrains Mono",monospace;letter-spacing:.16em;text-transform:uppercase;color:#2D4A2B}'
       '.ggb-t{font-family:var(--serif);font-size:22px;line-height:1.15;margin:4px 0}'
       '.ggb-d{font-size:14px;line-height:1.45;opacity:.8;margin:0}'
       '.ggb-go{font:500 10px/1 "JetBrains Mono",monospace;letter-spacing:.14em;text-transform:uppercase;border:1px solid var(--ink);padding:10px 12px;margin-right:18px;white-space:nowrap}'
       '@media(max-width:820px){.ggb-wrap{padding:16px 20px 4px}.ggb{grid-template-columns:96px minmax(0,1fr);gap:14px}.ggb img{width:96px;height:96px}.ggb-go{display:none}.ggb-t{font-size:18px}.ggb-d{font-size:13px}}</style>')


def box():
    cards = "".join(f'<a class="ggb" href="{g["url"]}"><img src="{g["img"]}" alt="{g["alt"]}" loading="lazy" />'
                    f'<div><div class="ggb-k">{g["kicker"]}</div><div class="ggb-t">{g["title"]}</div><p class="ggb-d">{g["dek"]}</p></div>'
                    f'<span class="ggb-go">Read it &rarr;</span></a>' for g in GUIDES)
    return f'{M0}<div class="ggb-wrap">{cards}</div>{M1}\n'


def strip(s, a, b):
    while a in s:
        i = s.index(a); j = s.index(b, i) + len(b)
        s = s[:i] + s[j:].lstrip("\n")
    return s


def main(apply_):
    s = PAGE.read_text(encoding="utf-8")
    s = strip(strip(s, M0, M1), C0, C1)
    anchor = '<div class="fgq fgq-top"'
    if anchor not in s:
        sys.exit("! anchor not found")
    s = s.replace("</head>", C0 + CSS + C1 + "\n</head>", 1)
    i = s.index(anchor)
    s = s[:i] + box() + s[i:]
    for g in GUIDES:
        if not (ROOT / g["img"].lstrip("/")).is_file() or not (ROOT / (g["url"].lstrip("/") + ".html")).is_file():
            sys.exit("! image or guide missing: " + g["url"])
    if not apply_:
        print("  dry run — pass --apply"); return
    PAGE.write_text(s, encoding="utf-8")
    print("  wrote field-guide/index.html — guest guide box under the hero")


if __name__ == "__main__":
    main("--apply" in sys.argv)
