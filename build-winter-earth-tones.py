#!/usr/bin/env python3
"""build-winter-earth-tones.py — Winter earth-tone golf color pairings, 9 December 2026. Cloned from build-fall-colorways.py.
Lenny: "Let's do a another color combo post, earth tones for winter" -> six fresh pairings (none from the fall post), full outfit + bag,
then "build it" (I picked from the 118-piece options sheet, winter-earth-options.html).
FACTS: live Shopify products.json, December 9, 2026 (US storefront prices; Sounder converted from GBP at 1.365). Every piece was in stock
in the listed color. Dropped at build: Sun Mountain TQR Tobacco and Ashworth Trouper Cedar (store photos show other colorways), BRIEFING
Wind Vest "Mocha" (reads taupe), Public Drip "Charcoal" pant (reads blue-gray), Rookline "Lichen" (reads seafoam), Palm taupe cover (photo too small).
PHOTOS: each brand's own (research/winter-earth/frame.py). Hex codes are ours.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "Winter Golf Colors: Six Earth-Tone Pairings for Cold Rounds"
DESC = ("Six earth-tone color pairings for winter golf, from espresso and oatmeal to mushroom and forest green, with 50 in-stock "
        "pieces from independent brands: knits, layers, trousers, caps and headcovers.")
H1 = "Winter Earth Tones: Six Golf Color Pairings for the Cold"
BC = "Winter Earth Tones"
SLUG = "winter-golf-earth-tones"
IMG = "/images/winter-earth"
DATE = "2026-12-09"
SK = {o["W"]: o for o in json.loads((ROOT / "research/winter-earth/sheet-key.json").read_text())}
FRN = json.loads((ROOT / "research/winter-earth/frames.json").read_text())
BRAND = {"criquet": "Criquet", "public-drip": "Public Drip", "gramicci": "Gramicci", "three-putt-golf-clothing": "Three Putt Golf Clothing",
         "ashworth": "Ashworth", "rookline": "Rookline", "we-hit-fairways": "We Hit Fairways", "sounder": "Sounder",
         "walker-golf-things": "Walker Golf Things", "students-golf": "Students Golf", "sunday-golf": "Sunday Golf", "briefing": "BRIEFING",
         "alba-golf": "Alba Golf", "fella-golf": "Fella Golf", "heathlander": "Heathlander", "devereux-golf": "Devereux",
         "read-the-green": "Read The Green", "sloat": "SLOAT", "clint-orms": "Clint Orms", "juniper-james": "Juniper &amp; James",
         "reinland-golf-co": "Reinland Golf Co.", "bluetross": "Bluetross", "casualist": "Casualist", "malbon": "Malbon Golf", "aime-leon-dore": "Aim&eacute; Leon Dore", "whim-golf": "Whim Golf", "bet-on-the-horses": "Bet on the Horses"}
NAME = {
 "W1": "Chainstitch &rsquo;86 Half Zip Pullover, Coffee Bean", "W4": "Triborough Waffle Knit Polo, Coffee", "W6": "Venture Pant, Coffee",
 "W8": "Lag Putt Five-Panel Cap, Walnut", "W11": "Golfman Cotton Quarter-Zip, Oatmeal Heather", "W12": "Ottoman Rib Cashmere Crew, Oatmeal Heather",
 "W14": "Signature Knit Zip Sweater, Oat", "W15": "Himalayas Fleece Jacket, Oat", "W18": "Kooka Loom Knit Polo, Oat / Cream",
 "W21": "Garrick Chore Jacket, Pine", "W22": "Turner Sherpa Vest, Hunter", "W24": "Triborough Waffle Knit Polo, Pine Grove",
 "W26": "El Camino Mid Size Stand Bag, Evergreen", "W29": "Medinah Crew Knit Sweater, Cream", "W30": "Aran Knit Crewneck, Off White",
 "W33": "Barrel Driver Wood Cover, Off White", "W34": "Hickory Heavyweight Golf Polo, Cream", "W36": "Ivory Logo Dad Cap",
 "W41": "Low Light Gilet, Rust", "W40": "The Cashmere Vest, Burnt Orange", "W42": "Origin Polo, Clay",
 "W45": "Club Cap, Rust", "W47": "Spell-Out Knit Beanie, Red Brick", "W49": "Organic Ventile Wind Shirt, Charcoal",
 "W53": "Golfman Wool Polo Sweater, Charcoal", "W62": "Gadget Pant, Tobacco",
 "W61": "Jake Intarsia Knit Polo, Toffee Brown", "W64": "Script Driver Cover, Whiskey", "W65": "1&quot; Tapered Cowhide Belt, Cognac",
 "W69": "Cimarron Knit Vest Sweater, Cream", "W70": "Signature Blend Polo, Ivory", "W72": "Long Sleeve Polo, Egret White",
 "W73": "WR Cordura Cap, Ivory", "W80": "Newton S/S Knit Polo Sweater, Moss", "W83": "Ranch Cap, Moss",
 "W82": "Cascade Moss Headcover", "W88": "Claude Chore Jacket, Brown", "W89": "Heritage Pleated Slack, Brown",
 "W93": "The Old Tom Leather Driver Headcover, Castagna Brown", "W95": "Trucker Golf Hat, Brown", "W97": "Camelback Polo, Brown / White Stripe",
 "W98": "Walt Quarter-Zip, Taupe", "W100": "Pleated Golf Trousers, Taupe", "W101": "Legacy Wool 5 Panel Cap, Taupe",
 "W102": "Loose Knit Quarter Zip Polo, Greige", "W104": "Play On Pants, Driftwood", "W110": "Sorrel Sweater, Forest",
 "W111": "Panelled Windshirt, Forest / Gold", "W114": "Driver Wood Cover, Dark Green", "W118": "Raglan Star Sweat, Dark Green",
}
COPY = {
 "W1": "Aim&eacute; Leon Dore&rsquo;s varsity-style half-zip in coffee bean with a red collar and cuffs. The loudest piece in this section and the one to build the rest around.",
 "W4": "A waffle-knit polo in coffee brown. Under a cream or oat layer it does the dark half of the pairing on its own.",
 "W6": "Coffee brown trousers from Gramicci, the climbing-pant brand. Room to swing, and they hide a muddy knee.",
 "W8": "A walnut five-panel from West Yorkshire&rsquo;s Three Putt. Brown on top keeps an oatmeal sweater from looking washed out.",
 "W11": "A cotton quarter-zip in oatmeal heather with the Golfman on the chest. The everyday oat layer, under $100.",
 "W12": "A ribbed cashmere crew in oatmeal heather from New York&rsquo;s Rookline. Over a brown polo, it is the whole pairing.",
 "W14": "A full-zip knit in oat with a contrast stripe down the zip.",
 "W15": "Sounder&rsquo;s pile fleece jacket in oat. Throw it over anything espresso for the cart ride to the first tee.",
 "W18": "A loom-knit polo in oat and cream with Walker&rsquo;s kookaburra on the chest. The lighter way into the pairing.",
 "W21": "A pine green chore jacket from Students. Loden is the dark green of old hunting coats, and a chore jacket is the closest golf gets.",
 "W22": "A hunter green sherpa vest. Over a cream sweater, it is warm enough for a frosty tee time.",
 "W24": "The same waffle-knit polo as the coffee one above, in Pine Grove.",
 "W26": "A mid-size stand bag in evergreen with white trim. The bag carries the green so the clothes can stay cream.",
 "W29": "A cream crew knit from Students. The light half of the pairing and the easiest piece in this post to wear.",
 "W30": "A cable-knit Aran crewneck in off white from BRIEFING&rsquo;s golf line. The most traditional winter sweater there is.",
 "W33": "An off-white barrel driver cover from Italy&rsquo;s Alba. Cream on the bag with a green jacket on you.",
 "W34": "A heavyweight cream knit polo with an open collar from Three Putt. For milder days, under the loden vest.",
 "W36": "An ivory dad cap with a script logo in green. Both halves of the pairing on one hat.",
 "W41": "Sounder&rsquo;s Low Light gilet in rust, on sale from &pound;125. Over a charcoal sweater, it is the rust half done simply.",
 "W40": "A cashmere sweater vest in burnt orange from Heathlander. Over a charcoal polo, it is the rust half done properly.",
 "W42": "A clay polo with a small all-over pattern from Devereux. The cheapest rust shirt here.",
 "W45": "A cream cap with a rust brim and a Golf Club crest from Read The Green. The smallest dose of rust in the post.",
 "W47": "A wool spell-out beanie in red brick from Whim. The smallest dose of rust in the post, and the warmest.",
 "W49": "SLOAT&rsquo;s wind shirt in organic Ventile, the dense cotton made for wind and rain, in charcoal. A half-zip pullover for the worst days.",
 "W53": "A wool polo sweater in charcoal from Ashworth. Charcoal is softer than black and darker than gray, which is why rust looks good next to it.",
 "W62": "Gramicci&rsquo;s Gadget Pant in tobacco, with the brand&rsquo;s built-in belt. Tobacco below, ivory on top.",
 "W61": "An intarsia knit polo in toffee brown and cream stripes from Fella. Tobacco and ivory on one shirt.",
 "W64": "A whiskey leather driver cover with Public Drip&rsquo;s script P. The tobacco half, on the bag.",
 "W65": "A tapered cowhide belt in cognac from Texas maker Clint Orms. The smallest tobacco piece, and the one you will wear longest.",
 "W69": "A cream knit vest from Students, worn over a tee in the brand&rsquo;s own photo.",
 "W70": "Rookline&rsquo;s cotton-cashmere polo in ivory. The base under any tobacco layer.",
 "W72": "A long sleeve polo in egret white from Juniper &amp; James. The cold-morning version of an ivory polo.",
 "W73": "An ivory Cordura cap from BRIEFING. Tough enough for the bag pocket.",
 "W80": "A short-sleeve knit polo sweater in moss from Students. Moss is the soft green of an old golf course in winter.",
 "W83": "A moss green ranch cap from Bet on the Horses. The moss half, on your head.",
 "W82": "A moss green knit-look headcover from Reinland. The moss half, on the driver.",
 "W88": "Students&rsquo; brown chore jacket with patches on the chest. Over a moss polo, it is the whole pairing.",
 "W89": "Pleated brown slacks from Students. Bark below, moss on top.",
 "W93": "Bluetross&rsquo;s Old Tom driver cover in castagna brown Italian leather. The best-made piece in this section.",
 "W95": "A brown trucker with a Sunday Golf patch. The cheapest bark here.",
 "W97": "A brown and white striped polo from Devereux. Wear it under a moss layer.",
 "W98": "Ashworth&rsquo;s Walt quarter-zip in taupe. Mushroom is the gray-brown of a winter fairway, and it goes with everything.",
 "W100": "Pleated golf trousers in taupe from Casualist. The neutral base for a forest green layer.",
 "W101": "A wool five-panel in taupe with Casualist&rsquo;s C. Shot by the brand with a green jacket, which is the whole idea.",
 "W102": "A loose-knit quarter-zip polo in greige from Devereux. Lighter than taupe, still mushroom.",
 "W104": "Driftwood trousers from Juniper &amp; James. The lightest mushroom here.",
 "W110": "Malbon&rsquo;s Sorrel sweater in forest green, with striped tipping at the collar. Over taupe trousers, nothing else needs to match.",
 "W111": "A panelled windshirt in forest green and gold from Walker Golf Things. The forest half with a warm accent.",
 "W114": "A dark green driver cover from Italy&rsquo;s Alba. Forest on the bag.",
 "W118": "A dark green sweatshirt with raglan sleeves and Sounder&rsquo;s star, for cold range sessions.",
}
def price(o):
    p = float(o["price"])
    if o.get("currency") == "GBP":
        return f"&pound;{p:,.0f} (~${p*1.365:,.0f})"
    return f"${p:,.0f}" if p == int(p) else f"${p:,.2f}"
P = {k: (BRAND[SK[k]["brand_slug"]], NAME[k], price(SK[k]), SK[k]["url"], COPY[k]) for k in FRN}
PAIRS = {
 "espresso": ("Espresso", "#4B3426", "Oatmeal", "#D8CBB3"),
 "loden": ("Loden", "#3F4A35", "Cream", "#EFE6D2"),
 "rust": ("Rust", "#A4502F", "Charcoal", "#3D3F42"),
 "tobacco": ("Tobacco", "#8A5A33", "Ivory", "#F1EADB"),
 "moss": ("Moss", "#6E7449", "Bark", "#5A4232"),
 "mushroom": ("Mushroom", "#A89B8A", "Forest", "#2F4A35"),
}
SECTIONS = [
 ("Espresso + Oatmeal", "espresso", ["W1", "W4", "W6", "W8", "W12", "W11", "W14", "W15", "W18"],
  "<strong>The coffee-shop pairing</strong>The darkest brown in the post against a soft, flecked oat. Espresso does the job navy usually does: trousers, a polo, a cap. Oatmeal is the layer on top. It is the warmest-looking outfit here on a gray morning."),
 ("Loden + Cream", "loden", ["W21", "W22", "W24", "W26", "W29", "W30", "W34", "W33", "W36"],
  "<strong>The hunting-coat pairing</strong>Loden is the muted dark green of old Alpine wool coats, grayer and softer than racing green. Cream keeps it from looking like camouflage. A green jacket or vest over a cream knit is the most classic winter look on the course."),
 ("Rust + Charcoal", "rust", ["W40", "W41", "W42", "W47", "W45", "W53", "W49"],
  "<strong>The bonfire pairing</strong>The one warm color that holds up in winter light. Rust is orange that has been left outside, and it needs something dark and calm next to it. Charcoal is that: darker than heather gray, softer than black."),
 ("Tobacco + Ivory", "tobacco", ["W62", "W61", "W64", "W65", "W70", "W72", "W69", "W73"],
  "<strong>The leather pairing</strong>Tobacco is saddle brown, the color of an old golf bag or a good belt. Most of it lives in leather here, and that is the point: a cognac belt and a whiskey driver cover with an ivory polo look expensive at any price."),
 ("Moss + Bark", "moss", ["W80", "W83", "W82", "W88", "W89", "W97", "W93", "W95"],
  "<strong>The woods pairing</strong>Two earth colors straight off the tree line. Moss is a soft yellow-green; bark is a mid brown. They sit together without trying, so this is the pairing to reach for if you already own brown trousers."),
 ("Mushroom + Forest", "mushroom", ["W98", "W102", "W100", "W104", "W101", "W110", "W111", "W118", "W114"],
  "<strong>The quiet pairing</strong>Mushroom is the gray-brown of a dormant fairway: taupe, greige, driftwood. It is the easiest neutral in the post, and a deep forest green on top is all it needs."),
]
N = sum(len(s[2]) for s in SECTIONS)
BANDS = {
 "loden": ("In the lookbooks", "Sounder on the course, an espresso quarter-zip from Walker and egret white in the clubhouse.",
   [("band-1-1", "Two golfers in Sounder knitwear and caps talking on the course", "Sounder"),
    ("band-1-2", "A golfer in a Walker Golf Things flecked espresso quarter-zip holding a glove", "Walker Golf Things"),
    ("band-1-3", "A golfer in a Juniper & James egret white long sleeve polo adjusting his glove in a wood-paneled clubhouse", "Juniper &amp; James")]),
 "moss": ("In the lookbooks", "Forest and gold, dark green at the bar, and greige by the car.",
   [("band-2-1", "A golfer in a Walker Golf Things forest and gold panelled windshirt adjusting his cap", "Walker Golf Things"),
    ("band-2-2", "A man in a Sounder dark green Raglan Star Sweat sitting at a bar", "Sounder"),
    ("band-2-3", "A man in a Devereux greige loose-knit quarter-zip leaning on a car", "Devereux")]),
}
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>Our <a href="/drops/fall-golf-colorways-2026">fall colorways</a> post was about sage, hunter orange and chocolate. Winter is darker and calmer. The course goes brown and gray, the light is flat, and the colors that look right are the ones you would find in the woods: coffee, loden, rust, saddle leather, moss, mushroom.</p>
    <p><strong>Why earth tones in winter.</strong> Bright colors fight a gray sky; earth tones sit in it. They also hide what winter golf does to clothes. A brown trouser survives a muddy knee, and a rust sweater looks better after the tenth wear than the first.</p>
    <p><strong>How to wear a pairing.</strong> Every pairing here is one darker color and one lighter one. Put the dark color on the biggest piece, a jacket, trousers or the bag, and the lighter one on the layer or the cap. If both pieces are dark, the outfit goes flat. Four of the six pairings put a color on the bag or a headcover, which is the cheapest way to try one.</p>
    <p><strong>What we left out.</strong> Nothing from the fall post repeats, so there is no chocolate, sage, olive, camel or burgundy here. We also dropped a few pieces whose store photos showed a different colorway from the one on sale.</p>
    <p><strong>What is in here.</strong> @@N@@ pieces across six pairings from @@NB@@ independent brands. Every piece was in stock in the color shown when we checked on December 9, 2026, and every price is in US dollars.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">The Details</div>
      <div class="sidebar-detail"><span class="l">Pairings</span><span>6</span></div>
      <div class="sidebar-detail"><span class="l">Pieces</span><span>@@N@@</span></div>
      <div class="sidebar-detail"><span class="l">Brands</span><span>@@NB@@</span></div>
      <div class="sidebar-detail"><span class="l">Range</span><span>$35&ndash;$325</span></div>
      <div class="sidebar-detail"><span class="l">Our pick</span><span>Heathlander Cashmere Vest, Burnt Orange</span></div>
      <div class="hashtags">
        <span class="hashtag">#WinterGolf</span>
        <span class="hashtag">#GolfStyle</span>
        <span class="hashtag">#EarthTones</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">details</a></div>
  </aside>
</section>
"""
CLOSE = """
<section class="products" style="margin-top:8px;padding-top:48px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="last-word">Dress Like the Course Looks</h2>
    <p>In winter the course is brown, gray and dark green, so the easiest way to look right on it is to wear the same colors. Pick one pairing, buy the big piece in the dark color, and let a cap, a belt or a headcover carry the light one.</p>
    <p>For more color ideas, see our <a href="/drops/fall-golf-colorways-2026">fall colorways</a> and <a href="/drops/golf-color-combos-mix-and-match">seven color combos to mix and match</a>. For layers, see the <a href="/drops/golf-windshirts-pullovers-vests-winter">Layer Edit</a>.</p>
  </div>
</section>
"""
FAQ = [
 ("What colors should I wear for golf in winter?", "Earth tones work best on a winter course: espresso and oatmeal, loden green and cream, rust and charcoal, tobacco and ivory, moss and bark, and mushroom and forest green. Put the darker color on the biggest piece and the lighter one on a layer or cap."),
 ("What goes with brown golf trousers?", "Oatmeal, cream, ivory, moss green and forest green all work with brown trousers. A cream or oat knit is the simplest choice; a moss polo or forest sweater adds color without clashing."),
 ("What color goes with charcoal for golf?", "Rust and burnt orange are the best warm partners for charcoal, as a sweater, vest, polo or cap. Charcoal is darker than heather gray and softer than black, so the rust stands out without looking loud."),
 ("Are these prices current?", "Every price and stock status was checked on December 9, 2026, on each brand's US storefront. Sounder lists in pounds; we converted at about 1.365 dollars to the pound."),
]
HERO_ALT = "Three photos side by side: a golfer in a Juniper & James egret white long sleeve polo on the course, a man in a Public Drip pine green waffle polo reading in a library chair, and a golfer in a We Hit Fairways oat knit zip sweater in a locker room"
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
GRID_CSS = ('<style>/*TGI-CC-GRID*/.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}'
            '.ig-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:0 0 34px}.ig-grid figure{margin:0}.ig-grid img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:#e8e5dc}.ig-cap{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink);opacity:.5;margin-top:8px;line-height:1.5}@media(max-width:720px){.ig-grid{grid-template-columns:repeat(2,1fr);gap:10px}}</style>\n')


def card(k, idx):
    brand, item, price_, url, copy = P[k]
    fr = FRN[k]
    label = H.unescape(f"{brand} {item}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    nav = ""
    if len(fr) > 1:
        dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
        nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
               f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>')
    return (f'<div class="product-card" id="p-{idx}" data-frames="{len(fr)}"><div class="product-gallery">'
            f'<div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body"><div class="product-brand">{brand}</div>'
            f'<div class="product-name">{item} &middot; {price_}</div>'
            f'<div class="product-desc">{copy}</div>'
            f'<a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>' for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for sec in SECTIONS:
        for h in sec[2]:
            items.append({"@type": "ListItem", "position": pos, "url": P[h][3], "name": H.unescape(f"{P[h][0]} {P[h][1]}")}); pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": DATE, "dateModified": DATE,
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
<link rel="preload" as="image" href="{IMG}/hero.jpg" />
{ld}"""


def band(k):
    kick, line, items = BANDS[k]
    figs = "\n".join(f'  <figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>' for f, alt, cap in items)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <p class="cat-kicker"><strong>{kick}</strong>{line}</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


def swatch(k):
    a, ha, b, hb = PAIRS[k]
    cell = 'flex:1;padding:26px 18px 20px;font-family:var(--mono,monospace);font-size:11px;letter-spacing:.14em;text-transform:uppercase;line-height:1.7'
    return (f'  <div style="display:flex;max-width:620px;margin:6px auto 22px;border:1px solid rgba(20,20,20,.2)">'
            f'<div style="{cell};background:{ha};color:{hb}"><strong>{a}</strong><br>{ha}</div>'
            f'<div style="{cell};background:{hb};color:{ha}"><strong>{b}</strong><br>{hb}</div></div>\n')


def section(sec, n0):
    h2, anchor, ids, kicker = sec
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{len(ids)} picks</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n' + swatch(anchor) +
            f'  <p class="cat-kicker">{kicker}</p>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n'), n0 + len(ids)


def main(apply_):
    ids = [k for s in SECTIONS for k in s[2]]
    assert len(ids) == N == len(set(ids)) and set(ids) == set(P), (len(ids), set(P) ^ set(ids))
    for k in ids:
        assert FRN[k] and all((ROOT / f.lstrip("/")).is_file() for f in FRN[k]), k
    nb = len({P[k][0] for k in ids})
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
    <span>The Edit &middot; Six pairings, hex codes included</span><span class="dot"></span>
    <span>{N} picks &middot; in stock, checked December 9, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{H.escape(HERO_ALT)}" fetchpriority="high" /></div></div>
"""
    body += TAKE.replace("@@N@@", str(N)).replace("@@NB@@", str(nb))
    n = 1
    for s in SECTIONS:
        o, n = section(s, n); body += o
        if s[1] in BANDS: body += band(s[1])
    body += CLOSE + faq_html()
    out = head_top() + head_rest.replace("</head>", GRID_CSS + "</head>", 1) + body + tail
    print(f"  {n-1} cards, {nb} brands")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Mackem", "Kalamunda", "Killhope"):
        if leak in above: bad.append("leak " + leak)
    if fin.count('class="product-card"') != N: bad.append("card count")
    txt = re.sub(r"<[^>]+>", " ", above)
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out"):
        if re.search(rf"\b{w}\b", txt, re.I): bad.append("banned " + w)
    srcs = re.findall(rf'src="({IMG}/[^"]+)"', above)
    if len(srcs) != len(set(srcs)): bad.append("repeated image")
    for f in set(srcs):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
