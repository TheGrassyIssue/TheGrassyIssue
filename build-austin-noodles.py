#!/usr/bin/env python3
"""build-austin-noodles.py — Ramen & Pho for Cold Rounds: 15 Austin bowls. A Field Note. 11 December 2026.
Cloned from build-burgers-2026.py. Lenny: "give me an austin specific post" -> food -> "Ramen & pho for cold
rounds"; then "build it" on the 15 starred picks in austin-noodles-options.html.
FACTS: research/austin-noodles/candidates.json + hand reads noted in research/austin-noodles/content.py.
PHOTOS: each spot's own photography (research/austin-noodles/frame.py). No quotes band. Dry run by default.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"
SLUG = "austin-ramen-and-pho-for-cold-rounds"
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/austin-noodles"
FR = {k: [{"local": f} for f in v] for k, v in json.loads((ROOT / "research/austin-noodles/frames.json").read_text()).items()}

#CONTENT
exec((ROOT / "research/austin-noodles/content.py").read_text())


def band(key):
    kick, line, items = BANDS[key]
    figs = "\n".join(f'  <figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>'
                     for f, alt, cap in items)
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <p class="cat-kicker"><strong>{kick}</strong>{line}</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


NM_CSS = """<style>
/* noodle-shop menu rows (Lenny, 11 Dec 2026) */
.nm-list{display:flex;flex-direction:column;gap:64px;margin:36px auto 0;max-width:1120px}
.nm-row{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:48px;align-items:center}
.nm-row.flip .nm-photo{order:2}
.nm-photo .product-gallery{border:.5px solid var(--ink)}
.nm-row:hover .pg-arw{opacity:.9}
.nm-menu{border-top:3px double var(--ink);border-bottom:3px double var(--ink);padding:26px 4px 22px;text-align:left}
.nm-top{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin-bottom:6px}
.nm-no{font-family:var(--mono);font-size:11px;letter-spacing:.16em;opacity:.6}
.nm-pick{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;background:var(--grass);color:var(--paper);padding:4px 9px;white-space:nowrap}
.nm-name{font-family:var(--serif);font-weight:600;font-size:clamp(26px,2.6vw,36px);line-height:1.05;margin:2px 0 8px}
.nm-where{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;opacity:.65;margin-bottom:20px}
.nm-items{list-style:none;margin:0 0 6px;padding:0}
.nm-items li{display:flex;align-items:baseline;gap:8px;font-family:var(--serif);font-size:18px;line-height:1.3;padding:5px 0}
.nm-items li .d{flex:1;border-bottom:1.5px dotted rgba(20,20,20,.45);transform:translateY(-4px);min-width:24px}
.nm-items li .p{font-family:var(--mono);font-size:14px;letter-spacing:.04em}
.nm-items li:first-child{font-weight:600}
.nm-note{font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;opacity:.5;text-align:right;margin-bottom:16px}
.nm-copy{font-family:var(--serif);font-size:16px;line-height:1.6;margin:0 0 18px}
.nm-foot{display:grid;grid-template-columns:1fr 1fr;gap:14px 22px;border-top:.5px solid var(--ink);padding-top:14px}
.nm-foot .l{display:block;font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;opacity:.55;margin-bottom:4px}
.nm-foot span.v{font-family:var(--mono);font-size:11px;letter-spacing:.06em;line-height:1.55;text-transform:uppercase}
.nm-go{grid-column:1/-1;justify-self:start;font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;border:.5px solid var(--ink);padding:9px 14px;text-decoration:none;color:var(--ink);transition:background .15s,color .15s}
.nm-go:hover{background:var(--ink);color:var(--paper)}
@media(max-width:860px){.nm-row{grid-template-columns:1fr;gap:22px}.nm-row.flip .nm-photo{order:0}.nm-list{gap:52px}.nm-items li{font-size:16px}.nm-foot{grid-template-columns:1fr}}
</style>
"""


def card(k, idx):
    name, where, dish, copy, hours, url = T[k]
    fr = [f["local"] for f in FR[k]]
    label = H.unescape(name).replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; photo {j+1} of {len(fr)}" loading="lazy" /></div>'
                   for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>'
                   for j in range(len(fr)))
    arrows = ('<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
              '<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
              f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>') if len(fr) > 1 else ""
    pick = ""
    if "&#9733;" in where:
        pick = f'<span class="nm-pick">&#9733; {"Ramen" if "ramen" in where else "Pho"} pick</span>'
        where = re.sub(r"&#9733; Our (ramen|pho) pick &middot; ", "", where)
    items = "".join(f'<li><span class="n">{n}</span><span class="d"></span><span class="p">{"&mdash;" if pr is None else pr}</span></li>'
                    for n, pr in MENU[k])
    note = f'<div class="nm-note">{MENU_NOTE[k]}</div>' if k in MENU_NOTE else '<div class="nm-note" style="opacity:0">&nbsp;</div>'
    flip = " flip" if idx % 2 == 0 else ""
    return (f'<article class="nm-row{flip}" id="stop-{idx}">'
            f'<div class="nm-photo" data-frames="{len(fr)}"><div class="product-gallery"><div class="pg-track">{imgs}</div>{arrows}</div></div>'
            f'<div class="nm-menu"><div class="nm-top"><span class="nm-no">No. {idx:02d}</span>{pick}</div>'
            f'<h3 class="nm-name">{name}</h3><div class="nm-where">{where}</div>'
            f'<ul class="nm-items">{items}</ul>{note}'
            f'<p class="nm-copy">{copy}</p>'
            f'<div class="nm-foot"><div><span class="l">Hours</span><span class="v">{hours}</span></div>'
            f'<div><span class="l">Nearest muni</span><span class="v">{MUNI[k]}</span></div>'
            f'<a href="{H.escape(url)}" target="_blank" rel="noopener" class="nm-go">Hours &amp; menu &#8599;</a></div>'
            f'</div></article>')


def section(sec, n0):
    key, h2, anchor, ids, kicker = sec
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{len(ids)} {"Bowl" if len(ids) == 1 else "Bowls"}</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n'
            f'  <p class="cat-kicker">{kicker}</p>\n'
            f'  <div class="nm-list">\n{cards}\n  </div>\n</section>\n'), n0 + len(ids)


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>'
                     for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for _, _, _, ids, _ in SECTIONS:
        for k in ids:
            items.append({"@type": "ListItem", "position": pos, "url": T[k][5], "name": H.unescape(T[k][0])})
            pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": DATE_PUB, "dateModified": DATE_MOD,
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington",
                    "url": "https://thegrassyissue.com/about", "sameAs": ["https://instagram.com/thegrassyissue"]},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@context": "https://schema.org", "@type": "ItemList", "name": TITLE, "itemListElement": items},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Field Notes", "item": "https://thegrassyissue.com/#feed"},
            {"@type": "ListItem", "position": 3, "name": CRUMB, "item": URL}]},
    ]
    t, d = H.escape(TITLE, quote=True), H.escape(DESC, quote=True)
    ld = "".join(f'<script type="application/ld+json">\n{json.dumps(b, indent=1, ensure_ascii=False)}\n</script>\n' for b in blocks)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{t} | The Grassy Issue</title>
<meta name="description" content="{d}" />
<link rel="icon" href="/favicon.ico" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{URL}" />
<meta property="og:title" content="{t}" />
<meta property="og:description" content="{d}" />
<meta property="og:image" content="{og}" />
<meta property="og:site_name" content="The Grassy Issue" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{t}" />
<meta name="twitter:description" content="{d}" />
<link rel="canonical" href="{URL}" />
<link rel="preload" as="image" href="{IMG}/hero.jpg" />
{ld}"""


def main(apply_):
    ids = [k for s in SECTIONS for k in s[3]]
    assert len(ids) == 15 == len(set(ids)) and set(ids) == set(T)
    for k in ids:
        assert FR.get(k), f"{k} has no photos"
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Field Notes</a><span>/</span>
  {CRUMB}</div>

<header class="drop-header">
  <h1>{H1}</h1>
  <div class="drop-meta">
    <span>{META_DATE}</span><span class="dot"></span>
    <span>Austin &middot; 8 ramen, 6 pho, 1 wildcard</span><span class="dot"></span>
    <span>15 bowls &middot; checked Dec 11</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{HERO_ALT}" fetchpriority="high" /></div></div>
"""
    body += NM_CSS + TAKE
    n = 1
    for sec in SECTIONS:
        if sec[0] in BANDS:
            body += band(sec[0])
        s, n = section(sec, n)
        body += s
    body += faq_html()
    out = head_top() + head_rest + body + tail
    print(f"  {n-1} stops")
    if not apply_:
        print("  dry run — pass --apply")
        return
    OUT.write_text(out, encoding="utf-8")
    verify()


def verify():
    fin = OUT.read_text(encoding="utf-8")
    bad = []
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    for leak in ("Manors Revisited", "Burger", "phodanstx", "sweet-chive.com", "Shop &nearr;", "[unverified", "[judgment"):
        if leak in above:
            bad.append(f"should not appear: {leak}")
    if fin.count('class="nm-row') != 15 or 'class="product-card"' in fin:
        bad.append("card count")
    if 'class="pull-quote"' in above:
        bad.append("a pull-quote got in")
    if above.count('class="ig-grid"') != 0:
        bad.append("band count")
    if re.search(r"\bworth\b", re.sub(r"<[^>]+>", " ", above), re.I):
        bad.append("banned word")
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file():
            bad.append(f"missing {f}")
    if bad:
        OUT.unlink()
        sys.exit("! removed. " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
