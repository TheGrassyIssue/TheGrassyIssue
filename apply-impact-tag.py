#!/usr/bin/env python3
"""Impact.com publisher tag (Lenny, 23 Dec 2026: Impact > Trackonomics Essential, step 1).

Puts the publisher tag at the bottom of <head> on every public page (home, drops,
brands, guides, events, feed, field guide, indie-25). It records impressions, and
once a brand approves TGI on Impact (Malbon, Devereux...), Impact's own
"Transform Links" setting turns direct links to that brand into tracking links.

Runs after every generator so rebuilt pages get it back. Idempotent (marker
<!--TGI-IMPACT-->). Dry run by default; --apply to write, --revert to strip it.
"""
import glob, os, re, sys

S = os.path.dirname(os.path.abspath(__file__))
MARK = "<!--TGI-IMPACT-->"
TAG = (MARK + '<script type="text/javascript">(function(i,m,p,a,c,t){c.ire_o=p;c[p]=c[p]||function(){(c[p].a=c[p].a||[]).push(arguments)};'
       't=a.createElement(m);var z=a.getElementsByTagName(m)[0];t.async=1;t.src=i;z.parentNode.insertBefore(t,z)})'
       "('https://utt.impactcdn.com/P-A8313948-dc1f-4ebb-be8a-a1143bdb8a611.js','script','impactStat',document,window);"
       "impactStat('trackImpression');</script>")
DIRS = ["", "drops", "brands", "brands/attr", "brands/tag", "guides", "events", "feed", "field-guide", "indie-25"]


def pages():
    out = []
    for d in DIRS:
        out += glob.glob(os.path.join(S, d, "*.html"))
    return sorted(p for p in out if not re.search(r" [23]\.html$", p))


def main():
    apply_ = "--apply" in sys.argv
    rev = "--revert" in sys.argv
    n = 0
    for p in pages():
        h = open(p, encoding="utf-8").read()
        if rev:
            new = re.sub(re.escape(MARK) + r"<script[^>]*>.*?</script>\n?", "", h, flags=re.S)
        else:
            if MARK in h or "</head>" not in h:
                continue
            new = h.replace("</head>", TAG + "\n</head>", 1)
        if new != h:
            n += 1
            if apply_:
                open(p, "w", encoding="utf-8").write(new)
    verb = ("reverted" if rev else "tagged") if apply_ else ("would revert" if rev else "would tag")
    print("impact tag:", verb, n, "page(s)")


if __name__ == "__main__":
    main()
