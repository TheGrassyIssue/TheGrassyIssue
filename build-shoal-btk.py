"""build-shoal-btk.py — Brand to Know: Shoal Golf Co. First built 4 Oct 2026 (old version: research/shoal/build-shoal-btk-oct.py.bak).
REVAMP 17 Dec 2026 (Lenny: "needs more to it and some reviews. Build it a better"): owner reviews (golf forum owner of a Teal Standard,
Shop app reviews, one golf style editor quoted without naming the outlet — no links to other golf publications), the Reserve, new colors,
Standard vs Reserve vs Sunday vs Miura table, Shoal vs Shapland, color stock grid, how preorders work, verdict scorecard (our read of
owner reports and specs). Content lives in research/shoal/content2.py; facts from research/shoal/revamp.json (shoalgolfco.com, Dec 17).
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"

exec(open(pathlib.Path(__file__).resolve().parent.joinpath('research/shoal/content2.py')).read())
FRN = json.loads((ROOT / "research/shoal/frames.json").read_text())
FR2 = json.loads((ROOT / "research/shoal/frames2.json").read_text())
FRN["r01"] = FR2["r01"]
FRN["m01"] = FR2["m01"]
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
def card(k, idx):
    brand, item, price, handle, copy = P[k]
    url = handle if handle.startswith("http") else SHOP + handle
    fr = FRN[k]
    label = H.unescape(f"{brand} {item}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>'
                   for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>'
                   for j in range(len(fr)))
    return (f'<div class="product-card" id="p-{idx}" data-frames="{len(fr)}"><div class="product-gallery">'
            f'<div class="pg-track">{imgs}</div>'
            f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
            f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
            f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div></div>'
            f'<div class="product-body"><div class="product-brand">{brand}</div>'
            f'<div class="product-name">{item} &middot; {price}</div>'
            f'<div class="product-desc">{copy}</div>'
            f'<a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>'
                     for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')




def head_top():
    og = f"https://thegrassyissue.com{IMG}/btk-og.jpg"
    items, pos = [], 1
    for sec in SECTIONS:
        for h in sec[2]:
            items.append({"@type": "ListItem", "position": pos, "url": P[h][3] if P[h][3].startswith("http") else SHOP + P[h][3], "name": H.unescape(f"{P[h][0]} {P[h][1]}")})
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
            {"@type": "ListItem", "position": 2, "name": "Drops & Brands", "item": "https://thegrassyissue.com/#feed"},
            {"@type": "ListItem", "position": 3, "name": BC, "item": URL}]},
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
<link rel="preload" as="image" href="{IMG}/btk-hero.jpg" />
{ld}"""



def pq(k):
    q, who = PQ[k]
    return (f'\n<div class="pull-quote" style="margin:56px auto 24px">\n  <div class="pull-quote-inner">'
            f'&ldquo;{q}&rdquo;<span class="pull-quote-attr">&mdash; {who}</span></div>\n</div>\n')


def band(k):
    kick, line, items = BANDS[k]
    figs = "\n".join(f'  <figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>' for f, alt, cap in items)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <p class="cat-kicker"><strong>{kick}</strong>{line}</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


def section(sec, n0):
    h2, anchor, ids, kicker = sec
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{len(ids)} {"pick" if len(ids)==1 else "picks"}</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n'
            f'  <p class="cat-kicker">{kicker}</p>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n'), n0 + len(ids)


CSS2 = """<style>/*TGI-SHOAL-V2*/
.sv-glance{max-width:1080px;margin:28px auto 0;padding:0 24px;display:grid;grid-template-columns:repeat(5,1fr);gap:0;border-top:1px solid var(--ink);border-bottom:1px solid var(--ink)}
.sv-glance div{padding:14px 14px 16px;border-right:1px solid rgba(20,20,20,.15)}.sv-glance div:last-child{border-right:0}
.sv-glance .l{font-family:var(--mono);font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--grass);margin-bottom:6px}
.sv-glance .v{font-family:var(--serif);font-size:15px;line-height:1.35}
.sv-rev{display:grid;grid-template-columns:1fr 1fr;gap:28px;max-width:1080px;margin:0 auto}
.sv-col h3{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;margin:0 0 12px;padding-bottom:8px;border-bottom:1px solid var(--ink)}
.sv-q{background:#fff;border-left:3px solid var(--grass);padding:14px 16px;margin:0 0 12px}.sv-col.bad .sv-q{border-left-color:#C7362C}
.sv-q p{font-family:var(--serif);font-size:16px;line-height:1.45;margin:0 0 8px}
.sv-q .who{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;opacity:.65}
.sv-rating{display:flex;gap:18px;align-items:center;max-width:1080px;margin:0 auto 24px;padding:16px 18px;background:var(--grass);color:#fff}
.sv-rating .big{font-family:var(--serif);font-size:40px;line-height:1}.sv-rating .t{font-family:var(--serif);font-size:15px;line-height:1.45}
.sv-score{max-width:820px;margin:0 auto}.sv-row{display:grid;grid-template-columns:120px 110px 1fr;gap:14px;align-items:center;padding:10px 0;border-bottom:1px solid rgba(20,20,20,.12)}
.sv-row .k{font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase}.sv-dots{letter-spacing:3px;color:var(--grass);font-size:15px}.sv-dots i{color:rgba(20,20,20,.18);font-style:normal}
.sv-row .n{font-family:var(--serif);font-size:15px;line-height:1.4}
.sv-tbl{width:100%;max-width:1080px;margin:0 auto;border-collapse:collapse;background:#fff;font-family:var(--serif);font-size:15px}
.sv-tbl th,.sv-tbl td{padding:11px 12px;border-bottom:1px solid rgba(20,20,20,.12);text-align:left;vertical-align:top}
.sv-tbl th{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;background:var(--ink);color:var(--paper)}
.sv-tbl td:first-child{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;opacity:.75;width:150px}
.sv-wrap{overflow-x:auto;max-width:1080px;margin:0 auto}
.sv-colors{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;max-width:1080px;margin:0 auto}
.sv-colors figure{margin:0}.sv-colors img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
.sv-colors figcaption{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;padding:8px 0 0;display:flex;justify-content:space-between;gap:6px}
.sv-colors .st{padding:2px 6px;background:var(--grass);color:#fff;font-size:9px}.sv-colors .st.out{background:transparent;color:var(--ink);border:1px solid rgba(20,20,20,.35)}
.sv-steps{max-width:900px;margin:0 auto;display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.sv-step{background:#fff;padding:16px 18px}.sv-step .h{font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--grass);margin-bottom:6px}
.sv-step p{font-family:var(--serif);font-size:15px;line-height:1.5;margin:0}
.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}
.sv-fig{margin:0 0 12px}.sv-fig img{width:100%;display:block}.sv-fig figcaption{font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;opacity:.65;padding:6px 0 0}
.sv-2col{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:32px;max-width:1080px;margin:0 auto;align-items:center}
.sv-2col.r{grid-template-columns:minmax(0,1.6fr) minmax(0,1fr)}
.sv-2col .sv-score,.sv-2col .sv-wrap{max-width:none;margin:0}
.sv-strip{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;max-width:1080px;margin:0 auto 22px}.sv-strip img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
.sv-step{display:grid;grid-template-columns:110px 1fr;gap:14px;align-items:start}.sv-step img{width:110px;height:110px;object-fit:cover;display:block}
@media(max-width:820px){.sv-2col,.sv-2col.r{grid-template-columns:1fr}.sv-strip{grid-template-columns:repeat(3,1fr);gap:8px}.sv-step{grid-template-columns:84px 1fr}.sv-step img{width:84px;height:84px}}
.sv-note{max-width:820px;margin:16px auto 0;font-family:var(--serif);font-size:15.5px;line-height:1.55}
@media(max-width:820px){.sv-glance{grid-template-columns:1fr 1fr}.sv-glance div{border-bottom:1px solid rgba(20,20,20,.12)}.sv-rev{grid-template-columns:1fr}.sv-colors{grid-template-columns:repeat(2,1fr)}.sv-steps{grid-template-columns:1fr}.sv-row{grid-template-columns:96px 90px 1fr}}
</style>
"""

def sec_open(tag, title, anchor, kicker):
    return (f'\n<section class="products" style="margin-top:8px;">\n  <div class="drop-tag grass">{tag}</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{title}</h2>\n  <p class="cat-kicker">{kicker}</p>\n')

def glance():
    return '\n<div class="sv-glance">' + ''.join(f'<div><div class="l">{l}</div><div class="v">{v}</div></div>' for l, v in GLANCE) + '</div>\n'

def reviews():
    M = FR2["mag"]
    fig = lambda k, cap, alt: f'<figure class="sv-fig"><img src="{M[k]}" alt="{alt}" loading="lazy" /><figcaption>{cap}</figcaption></figure>'
    def q(items, figs):
        out = ""
        for i, (t, w, d) in enumerate(items):
            out += f'<div class="sv-q"><p>&ldquo;{t}&rdquo;</p><div class="who">{w} &middot; {d}</div></div>'
            if i in figs: out += figs[i]
        return out
    return (sec_open("The reviews", "What Owners Say About Shoal", "reviews",
            "<strong>Quoted as written</strong>Shoal&rsquo;s store has no review section, so these come from the Shop app and a golf forum. Most of the forum detail is one Teal Standard owner writing over three months, from unboxing in July to the end of October, so read it as one person&rsquo;s long-term notes. The short version: comfortable, good-looking, light on storage.")
            + '<div class="sv-rating"><div class="big">5.0</div><div class="t">Average from 37 ratings on Shopify&rsquo;s Shop app, December 17, 2026.</div></div>'
            + f'<div class="sv-rev"><div class="sv-col good"><h3>What they like</h3>{q(REVIEWS_GOOD, {})}</div>'
            f'<div class="sv-col bad"><h3>What they don&rsquo;t</h3>{q(REVIEWS_BAD, {})}</div></div>\n</section>\n')

def scorecard():
    rows = ''.join(f'<div class="sv-row"><div class="k">{k}</div><div class="sv-dots">{"&#9679;"*n}<i>{"&#9679;"*(5-n)}</i></div><div class="n">{t}</div></div>' for k, n, t in SCORES)
    return (sec_open("The verdict", "How the Standard Scores", "verdict",
            "<strong>Out of five</strong>Our read of what owners report and what the specs say.")
            + f'<div class="sv-2col"><figure class="sv-fig"><img src="{FR2["mag"]["score"]}" alt="The Tobacco Shoal Standard Bag standing on a fairway" loading="lazy" /><figcaption>The Standard in Tobacco</figcaption></figure><div class="sv-score">{rows}</div></div>\n</section>\n')

def table(T, tag, title, anchor, kicker, note="", strip=None, side=None):
    head = ''.join(f'<th>{c}</th>' for c in T["cols"])
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in T["rows"])
    tbl = f'<div class="sv-wrap"><table class="sv-tbl"><tr>{head}</tr>{body}</table></div>'
    st = ('<div class="sv-strip">' + ''.join(f'<figure class="sv-fig"><img src="{FR2["mag"][k]}" alt="{a}" loading="lazy" /><figcaption>{c}</figcaption></figure>' for k, a, c in strip) + '</div>') if strip else ''
    if side:
        k, a, c = side
        tbl = f'<div class="sv-2col r"><div>{tbl}' + (f'<p class="sv-note" style="max-width:none">{note}</p>' if note else '') + f'</div><figure class="sv-fig"><img src="{FR2["mag"][k]}" alt="{a}" loading="lazy" /><figcaption>{c}</figcaption></figure></div>'
        note = ""
    return (sec_open(tag, title, anchor, kicker) + st + tbl
            + (f'<p class="sv-note">{note}</p>' if note else '') + '\n</section>\n')

def colors():
    figs = ''.join(f'<figure><img src="{FR2["colors"][k]}" alt="The {H.escape(n)} Shoal Standard Bag on a golf course" loading="lazy" /><figcaption><span>{n}</span><span class="st{"" if st=="Preorder" else " out"}">{st}</span></figcaption></figure>' for n, k, st in COLORS)
    return (sec_open("Every color", "The Standard, Color by Color", "colors",
            "<strong>Stock on December 17, 2026</strong>Six colors open for preorder, five sold out. The new Black is also on preorder; we&rsquo;ve left its photos out because they don&rsquo;t look like real photographs. The White has been retired.")
            + f'<div class="sv-colors">{figs}</div>\n</section>\n')

def howto():
    steps = ''.join(f'<div class="sv-step"><img src="{FR2["mag"][f"step-{i}"]}" alt="A Shoal Standard Bag on a golf course" loading="lazy" /><div><div class="h">{i}. {h}</div><p>{t}</p></div></div>' for i, (h, t) in enumerate(HOWTO, 1))
    return (sec_open("How to buy", "How Shoal Preorders Work", "how-to-buy",
            "<strong>Four things to know</strong>You don&rsquo;t just add a Standard to your cart. Here&rsquo;s how the runs work.")
            + f'<div class="sv-steps">{steps}</div>\n</section>\n')


def main(apply_):
    ids = [k for s in SECTIONS for k in s[2]]
    assert len(ids) == N == len(set(ids)) and set(ids) == set(P), (len(ids), set(P) ^ set(ids))
    for k in ids:
        assert FRN[k] and all((ROOT / f.lstrip("/")).is_file() for f in FRN[k]), k
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Drops &amp; Brands</a><span>/</span>
  {BC}</div>

<header class="drop-header">
  <h1>{H1}</h1>
  <div class="drop-meta">
    <span>Waxed canvas, made for walking</span><span class="dot"></span>
    <span>8 picks &middot; checked December 17, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/btk-hero.jpg" alt="A Tan Shoal Standard Bag among desert grass and boulders above a golf course at sunset" fetchpriority="high" /></div></div>
"""
    body += TAKE
    body += reviews()
    n = 1
    for s in SECTIONS:
        if s[1] in BANDS: body += band(s[1])
        if s[1] in PQ: body += pq(s[1])
        o, n = section(s, n); body += o
    if "after" in BANDS: body += band("after")
    body += CLOSE
    body += faq_html()
    out = head_top() + head_rest.replace("</head>", CSS2 + "</head>", 1) + body + tail
    print(f"  {n-1} cards")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Manors Revisited", "Nicklaus", "Enron"):
        if leak in above: bad.append("leak " + leak)
    if fin.count('class="product-card"') != N: bad.append("card count")
    if re.search(r"\b(worth|genuinely|honestly|straightforward|selling out)\b", re.sub(r"<[^>]+>", " ", above), re.I): bad.append("banned word")
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
