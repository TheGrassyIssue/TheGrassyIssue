#!/usr/bin/env python3
"""wire-bbq-vol2-fieldguide.py — add the BBQ Vol. 2 card to the Field Guide hub, right after Vol. 1. 29 Nov 2026. Idempotent."""
import pathlib, sys
FG = pathlib.Path(__file__).resolve().parent / "field-guide/index.html"
CARD = ('\n    <a href="/drops/austin-bbq-field-guide-vol-2" class="guide-card">\n'
        '      <img class="guide-card-img" src="/images/austin-bbq-vol2/twogoose-1.jpg" alt="Brisket breakfast burritos in red-checkered wrappers at Two Goose" loading="lazy" />\n'
        '      <div class="guide-card-body">\n'
        '        <div class="guide-card-tag">BBQ &middot; 21 More Stops</div>\n'
        '        <div class="guide-card-title">The Austin BBQ Field Guide, Vol. 2</div>\n'
        '        <div class="guide-card-desc">Ten Austin spots Vol. 1 missed and eleven day trips from Lockhart to Llano, each paired with a public course.</div>\n'
        '        <span class="guide-card-link">Read the guide &rarr;</span>\n'
        '      </div>\n'
        '    </a>')
h = FG.read_text(encoding="utf-8")
if '/drops/austin-bbq-field-guide-vol-2"' in h:
    sys.exit("  already wired")
i = h.index('<a href="/drops/austin-bbq-field-guide" class="guide-card">')
j = h.index('</a>', i) + len('</a>')
h = h[:j] + CARD + h[j:]
if "--apply" in sys.argv:
    FG.write_text(h, encoding="utf-8"); print("  wrote field-guide/index.html")
else:
    print("  dry run — pass --apply")
