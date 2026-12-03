#!/usr/bin/env python3
"""apply-sentinel-exp2.py — fold Basecamp Expedition 002 (Bandon, Dec 2026) into the
Sentinel Golf Brand to Know page. 2 December 2026.

Lenny: "let's fold in this new sentinel update into the brand to know page".

Idempotent: everything this script adds sits between <!--TGI-EXP2--> markers (or is a
one-line, exact-string edit that is skipped when already applied), so a rerun replaces
the block instead of stacking it. Dry run by default; pass --apply.

FACTS: product names, prices, makers and descriptions come from research/five-drops-dec
(Sentinel's own Expedition 002 shop pages, checked 2 Dec 2026). Images are Sentinel's
own Expedition 002 photography, already localised in images/december-drops/.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
PAGE = ROOT / "drops/brand-to-know-sentinel-golf.html"
NS = {}
exec((ROOT / "research/five-drops-dec/content.py").read_text(), NS)
P = NS["P"]
FR = json.loads((ROOT / "research/five-drops-dec/frames.json").read_text())
M0, M1 = "<!--TGI-EXP2-->", "<!--/TGI-EXP2-->"
IMG = "/images/december-drops"
PICKS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10"]


def card(n, k):
    maker, name, price, url, desc = P[k]
    fr = FR[k]
    alt = f"{maker} {name}".replace("&times;", "x")
    frames = "".join(
        f'<div class="pg-frame"><img src="{f}" alt="{alt} &middot; view {i} of {len(fr)}" loading="lazy" /></div>'
        for i, f in enumerate(fr, 1))
    ctrl = ""
    if len(fr) > 1:
        dots = "".join(f'<button class="pg-dot{" on" if i == 0 else ""}" data-i="{i}" aria-label="View image {i+1}"></button>'
                       for i in range(len(fr)))
        ctrl = ('<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
                '<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
                f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>')
    return f'''<div class="product-card" id="p-x{n}" data-frames="{len(fr)}">
      <div class="product-gallery"><div class="pg-track">{frames}</div>{ctrl}</div>
      <div class="product-body">
        <div class="product-brand">{maker} &middot; Expedition 002</div>
        <div class="product-name">{name} &middot; {price}</div>
        <div class="product-desc">{desc}</div>
        <a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &nearr;</a>
      </div>
    </div>'''


def fig(f, alt, cap, ratio):
    return (f'<figure style="margin:0"><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" '
            f'style="width:100%;aspect-ratio:{ratio};object-fit:cover;display:block;border:.5px solid var(--ink)" />'
            f'<figcaption style="font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;opacity:.6;margin-top:8px">{cap}</figcaption></figure>')


ROWS = NS["ROWS"]["sentinel"]
r1 = "".join(fig(f, a, c, "4/5") for f, a, c in ROWS[0])
r2 = "".join(fig(f, a, c, "4/5") for f, a, c in ROWS[1])
q = NS["PQ"]["sentinel"]

BLOCK = f'''{M0}
<section class="products" data-btk="prose" id="exp2" style="padding-top:48px">
  <div class="drop-tag grass">New &middot; December 2026</div>
  <h2 class="products-hdr" id="expedition-002">Basecamp Expedition 002 &mdash; Bandon</h2>
  <p class="cat-kicker"><strong>Round two, on the Oregon coast.</strong> On December 2, 2026, Sentinel opened <a href="https://www.sentinelgolf.us/expedition-two">Expedition 002</a>. Where the first trip camped at Sand Valley, this one took a crew to Bandon for a few days of golf, fishing, surfing and cooking outside: a walk at Sheep Ranch, trout on the Rogue River, a morning surf off the jetty at Gold Beach and dinner over a fire.</p>
  <figure style="margin:24px 0 0"><img src="{IMG}/sen-open.jpg" alt="Two golfers in silhouette with the flag against an orange sunset at Sheep Ranch" loading="lazy" style="width:100%;aspect-ratio:20/11;object-fit:cover;display:block;border:.5px solid var(--ink)" /></figure>
  <div class="bk-exp2-2" style="display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-top:16px">{r1}</div>
  <div class="bk-exp2-3" style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:16px">{r2}</div>
  <p class="cat-kicker" style="margin-top:40px"><strong>91 pieces deep.</strong> Most of the gear list comes from other people who make things well: MacKenzie Walkers in sailcloth and Dyneema, BYBORRE knit headcovers sewn in New York, Woolmark trousers and jackets, shoe bags from 1733 in Chicago, putter covers from FPS in Tokyo, a Dimple &amp; Divot brush and, because this is Sentinel, a hand-shaped surfboard.</p>
  <div class="pull-quote">
    <div class="pull-quote-inner">&ldquo;{q[0][0]}&rdquo;<span class="pull-quote-attr">&mdash; {q[0][1]}</span></div>
  </div>
  <div class="products-section" style="margin-top:32px">
    <h2 class="products-hdr">Expedition 002 &mdash; Ten to Pack</h2>
    <p class="cat-kicker"><strong>The ten we would pack first.</strong> Checked December 2, 2026, at the prices Sentinel showed a US visitor. The Walker and the surfboard are made to order.</p>
    <div class="products-grid" data-sg="flex">
{chr(10).join(card(i, k) for i, k in enumerate(PICKS, 1))}
    </div>
  </div>
  <p class="cat-kicker" style="margin-top:40px"><strong>The full drop.</strong> We covered it next to Srixon &times; Manors and three more in <a href="/drops/december-golf-drops-sentinel-manors-seamus-malbon-metalwood">December Drops</a>.</p>
</section>
<style>@media(max-width:640px){{.bk-exp2-2,.bk-exp2-3{{grid-template-columns:1fr 1fr!important}}.bk-exp2-3 figure:last-child{{display:none}}}}</style>
{M1}
'''

TAKE_OLD = "so the $98 SCOUT is the low-risk introduction.</p>"
TAKE_NEW = (TAKE_OLD + "\n    <p><strong>New in December 2026:</strong> Basecamp Expedition 002 took the series to Bandon. "
            "<a href=\"#expedition-002\">Ten picks from it are below.</a></p>")
FAQ_TAIL = ' In December 2026, Expedition 002 moved the series to Bandon, Oregon, with golf at Sheep Ranch, fishing on the Rogue River and surfing at Gold Beach.'


def main(apply_):
    s = PAGE.read_text(encoding="utf-8")
    orig = s
    s = re.sub(re.escape(M0) + r".*?" + re.escape(M1) + r"\n", "", s, flags=re.S)
    a = s.index('<section class="products" data-btk="take">')
    end = s.index("</section>", a) + len("</section>\n")
    s = s[:end] + BLOCK + s[end:]
    if TAKE_NEW not in s:
        assert s.count(TAKE_OLD) == 1
        s = s.replace(TAKE_OLD, TAKE_NEW)
    # FAQ: JSON-LD answer and visible answer both end with the Snow Peak line
    ld_old = 'an American Snow Peak, but for golf.\\""'
    ld_new = 'an American Snow Peak, but for golf.\\"' + FAQ_TAIL + '"'
    if ld_new not in s:
        assert s.count(ld_old) == 1, "JSON-LD FAQ anchor"
        s = s.replace(ld_old, ld_new)
    vis_old = 'an American Snow Peak, but for golf."</p>'
    vis_new = 'an American Snow Peak, but for golf."' + FAQ_TAIL + '</p>'
    if vis_new not in s:
        assert s.count(vis_old) == 1, "visible FAQ anchor"
        s = s.replace(vis_old, vis_new)
    s = re.sub(r'"dateModified":\s*"[\d-]+"', '"dateModified": "2026-12-02"', s)
    s = s.replace("Updated August 7, 2026", "Updated December 2, 2026")

    bad = []
    for k in PICKS:
        for f in FR[k]:
            if not (ROOT / f.lstrip("/")).is_file():
                bad.append(f"missing {f}")
    for f, *_ in ROWS[0] + ROWS[1]:
        if not (ROOT / f"images/december-drops/{f}.jpg").is_file():
            bad.append(f"missing {f}")
    blk = s[s.index(M0):s.index(M1)]
    if blk.count('class="product-card"') != len(PICKS):
        bad.append("card count")
    if re.search(r"\b(worth|genuinely|honestly|straightforward)\b", blk, re.I):
        bad.append("banned word")
    if s.count(M0) != 1:
        bad.append("marker count")
    if bad:
        sys.exit("! " + "; ".join(bad))
    print(f"  Expedition 002 block: {len(PICKS)} cards, {len(ROWS[0]) + len(ROWS[1]) + 1} lifestyle images; "
          f"changed={s != orig}")
    if apply_:
        PAGE.write_text(s, encoding="utf-8")
        print("  wrote", PAGE.relative_to(ROOT))
    else:
        print("  dry run — pass --apply")


if __name__ == "__main__":
    main("--apply" in sys.argv)
