#!/usr/bin/env python3
"""build-malbon-undefeated-v3.py — Malbon x UNDEFEATED V3, "Shop the looks" format. 8 December 2026.
Lenny: "Let's do a post about the new Malbon collection with undefeated", then "build it and let's change up the format a little"
-> Format: Shop the looks. Picks: Everything (all 47 men's and unisex listings, hoodies included).
FACTS: research/malbon-undefeated (catalogue.json = malbon.com products.json, prices 8 Dec; brief.md = timeline + quotes).
Wedges rechecked sold out on malbon.com 8 Dec (.js available:false). Chris Gibbs quote via Hypebeast, 8 Dec 2026 (verbatim).
PHOTOS: Malbon's own product + campaign images (research/malbon-undefeated/frame.py). No campaign face shots, no headless crops.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"
SLUG = "malbon-x-undefeated-v3"
IMG = "/images/malbon-undefeated"
TITLE = "Malbon x UNDEFEATED V3: Shop All Six Looks, Plus the Bag"
DESC = ("The third Malbon x UNDEFEATED collection, sorted into six looks: tartan jackets, double-tuck plaid trousers, "
        "cashmere knits, velour, printed tees and hoodies, a stand bag and the sold-out Makino wedges. All 47 pieces, $54 to $498.")
H1 = "Malbon x UNDEFEATED V3 &mdash; Shop the Looks"
BC = "Malbon x UNDEFEATED V3"
DATE = "2026-12-08"
CAT = json.loads((ROOT / "research/malbon-undefeated/catalogue.json").read_text())["products"]
FRN = {int(k): v for k, v in json.loads((ROOT / "research/malbon-undefeated/frames.json").read_text()).items()}
SOLD = {15, 23, 35}

def nice(i):
    p = CAT[i]; t = p["title"].replace("UNDEFEATED ", "", 1)
    if t.startswith("X MALBON X WEDGE BY MAKINO"):
        return "Makino Wedge " + t.split()[-1].replace("º", "&deg;")
    t = t.title().replace("(3 Pack)", "(3-Pack)").replace(" To None", " to None")
    col = p["colors"][0].title()
    return f"{t}, {col}" if col.lower() not in ("multi",) else t

COPY = {
 36: "The headline jacket: stretch cotton twill lined in a plaid wool blend, with plaid elbow patches, snap flap pockets, a back waist tab, an antique-brass Malbon zip pull and the big embossed seal across the back.",
 25: "Double front pleats, a wide straight leg and a wool-blend plaid in orange, tan and black, with Malbon script embroidered down the lower leg.",
 38: "A fully knit short-sleeve polo in 70% wool and 30% cashmere, with striped tipping on an open V collar, a felt badge on the chest and embroidery on the sleeve.",
 39: "Made in Italy: a pale khaki cotton flat cap with brown leather trim and a bronze debossed badge. The most expensive hat in the drop.",
 46: "The same Tartan Links Jacket in black, where the plaid lining and elbow patches show up more against the dark twill. Gibbs called the collection &ldquo;Golf First,&rdquo; and this is the piece that says it loudest.",
 29: "The Double Tuck in the black plaid: double pleats, wide straight leg, wool blend, embroidered Malbon script on the lower leg.",
 22: "A plaid knit polo with a stacked two-tone placket, a felt chest badge and Malbon-engraved buttons. The fabric is mostly polyester and cotton, with 3% silk.",
 40: "A fully fashioned quarter-zip in wool and cashmere, with an antique-brass zip and the round UNDEFEATED x Malbon seal embroidered on the chest. The priciest piece of clothing in the drop.",
 42: "A structured black five-panel with &ldquo;Second to None&rdquo; embroidered big across the front and branding on the back.",
 5: "A relaxed polyester windshirt with a four-snap stand collar in antique-brass Malbon hardware, raglan sleeves, welt pockets and the UNDEFEATED tally on the chest. Chocolate with a lighter rib.",
 13: "A straight-leg cotton chino with a finished cuff, a matte-nickel zip and embroidery on the lower leg. Malbon&rsquo;s body copy calls it the Cuffed Trouser.",
 41: "The cashmere-blend quarter-zip again, in a heathered chocolate that sits right between the brown chino and the plaid.",
 12: "Heavyweight cotton fleece with prints front and back, a felt appliqu&eacute; on the sleeve and a jersey-lined hood. The back carries the 5 Strikes tally big.",
 30: "An unstructured dad hat with a suede brim, a leather back strap with an antique-brass clip and a debossed badge on the front.",
 0: "The Green Keeper Windshirt in dark green, the collection&rsquo;s anchor color, with the big UND-FTD x Malbon wordmark across the back.",
 43: "A deep-V collegiate sweater vest done in stretch velour, with striped rib trim and a zip chest pocket with an antique-brass Malbon pull and a leather patch. Our favorite oddball piece.",
 1: "A relaxed cotton tee with the collab wordmark on the front and the 5 Strikes tally, UNDEFEATED&rsquo;s signature mark, big across the back.",
 33: "The Chino Trouser in palomino, the khaki of the collection, with the same cuff and lower-leg embroidery as the chocolate pair.",
 47: "The Second to None snapback in dark green. It is the hat on the back-of-the-jacket campaign shot above.",
 10: "A tonal dark green Cabretta leather glove with collab branding at the cuff and a removable ball marker at the cuff.",
 27: "The Epoque polo in the orange-and-tan plaid: layered knit trim, a stacked placket, a felt badge and engraved buttons.",
 32: "The wool-cashmere knit polo in palomino, with cream tipping on the open collar.",
 28: "The Fesque Champions hoodie in burnt sienna: heavyweight cotton, a collegiate &ldquo;Champions&rdquo; print on the front and a felt sleeve appliqu&eacute;.",
 24: "Heavier cotton pique with jacquard trim at the collar and sleeves, dropped shoulders, a longer body and &ldquo;5 Strikes&rdquo; with the tally printed across the back like a football jersey.",
 37: "The suede-brim dad hat in white with a burnt sienna brim.",
 18: "The back print is a &ldquo;Second to None&rdquo; poster of the three copper Makino wedges, which is the closest most of us will get to them now.",
 26: "The Wedge Tee in chocolate, same oversized &ldquo;Second to None&rdquo; wedge graphic on the back.",
 4: "A cotton tee with a small chest graphic and a big back print built around what Malbon calls the Bermuda story.",
 17: "The Rip Tee in white. The back print reads cleaner on the white than the black.",
 16: "The Bermuda 5 Strikes Tee in white, with the black tally across the back.",
 20: "The Oversized Sport Polo in black with a tan 5 Strikes tally on the back. Of the two colorways, this is the more streetwear one.",
 21: "The Fesque Champions hoodie in black, with the collegiate print in tan.",
 8: "The 5 Strikes hoodie in bone, with the green tally on the back. The cleanest of the four hoodies.",
 6: "A structured cotton five-panel with layered embroidery, color blocking and artwork that wraps onto the side panels. Black crown, tan brim.",
 2: "The 5 Strikes snapback in bone with a dark green brim, the color pairing that matches the stand bag.",
 7: "The most expensive piece in the drop: a full-size stand bag in dark green canvas with textured leather-look trim, copper-tone hardware, cream panels with Malbon script and a leather badge on the strap.",
 14: "A soft knit driver cover with a suede top and the collab wordmark embroidered big, on an extended knit neck.",
 19: "The fairway wood cover: suede top, knit body, flat-embroidered collab artwork in bone and palomino.",
 11: "A vintage-style striped knit cover with a two-tone pom-pom and a felt emblem.",
 31: "A blade putter cover in the burnt sienna plaid of the trousers, with tonal binding and a debossed badge.",
 23: "The 50&deg; gap wedge has a heel-biased center of gravity that Malbon describes as a more manual, muscle-back response. Forged from S20C steel in Japan and copper plated, so it darkens with play.",
 15: "The 54&deg; sand wedge: extended center of gravity, toe-side sole, N.S.PRO 950GH neo shaft, Grip Master leather grip and a Boyd &ldquo;Shortie&rdquo; ferrule.",
 35: "The 58&deg; wedge, same build as the 54&deg;. All three have a diamond face pattern that does not conform to USGA and R&amp;A rules, so they are for casual rounds only.",
 3: "Three stainless-steel markers in an antique-brass finish, debossed front and back, about 7/8 inch across.",
 9: "An oversized velour caddy towel, about 24 by 47 inches, in dark green with bone and palomino artwork.",
 34: "The Second to None caddy towel in bone with dark green artwork and an embroidered felt patch.",
 48: "A 68-inch tour umbrella with a UV 50+ canopy, a fiberglass shaft and the UND-FTD wordmark across the panels.",
}
LOOKS = [
 ("tartan", "Look 1", "The Tartan Links", "look-1", [36, 25, 38, 39],
  "A man in the palomino Tartan Links Jacket and burnt sienna plaid Double Tuck Trousers, studio shot",
  "The headline look: the palomino Tartan Links Jacket over the burnt sienna plaid Double Tuck. Add the cashmere knit polo and the Italian flat cap and you have the most traditional thing Malbon and UNDEFEATED have made together."),
 ("black-plaid", "Look 2", "Black Plaid", "look-2", [46, 29, 22, 40, 42],
  "A man in the black Tartan Links Jacket and black plaid Double Tuck Trousers, studio shot",
  "The same jacket and trousers in black, with the plaid Epoque polo, the cashmere quarter-zip and the black Second to None snapback."),
 ("chocolate", "Look 3", "Chocolate", "look-3", [5, 13, 41, 12, 30],
  "A man in the chocolate Green Keeper Windshirt with plaid trousers, studio shot",
  "The windshirt, chino, quarter-zip and hoodie all come in the same chocolate brown. The studio shot pairs the windshirt with the black plaid trousers from Look 2."),
 ("dark-green", "Look 4", "Dark Green", "look-4", [0, 43, 1, 33, 47, 10],
  "A man in the dark green Tour Velour Vest over a white tee with palomino chinos, studio shot",
  "Dark green is the color that ties the collection together, from the windshirt and velour vest to the glove, the stand bag and the towel."),
 ("burnt-sienna", "Look 5", "Burnt Sienna", "look-5", [27, 32, 28, 24, 37],
  "A man in the burnt sienna plaid Epoque Polo and palomino chinos, studio shot",
  "The warm side of the palette: the plaid Epoque polo, the palomino knit polo, the burnt sienna hoodie, and the bone sport polo with the football-jersey back."),
 ("printables", "Look 6", "The Printables", "look-6", [18, 26, 4, 17, 16, 20, 21, 8, 6, 2],
  "A man in the bone Bermuda Wedge Tee and chocolate chinos, studio shot",
  "Gibbs admitted you can&rsquo;t totally take the streetwear out of these two brands. Here it is: five graphic tees, the black sport polo, two more hoodies and two snapbacks, from $54 to $178."),
]
BAG = [7, 14, 19, 11, 31, 23, 15, 35, 3, 9, 34, 48]
N = sum(len(l[4]) for l in LOOKS) + len(BAG)

def price(i): return f"${CAT[i]['price_usd']:,.0f}"
def url(i): return "https://malbon.com/products/" + CAT[i]["handle"]

BANDS = {
 "campaign": ("The campaign &middot; Malbon&rsquo;s own photos",
  "The campaign was shot on a parkland course in fall color. These three are our favorites from the backs of the jackets and polos.",
  [("band-1", "A golfer seen from behind in the dark green Green Keeper Windshirt with the UND-FTD Malbon wordmark, on a golf course", "Green Keeper Windshirt"),
   ("band-2", "A golfer seen from behind in the black Tartan Links Jacket and a dark green Second to None cap", "Tartan Links Jacket, black"),
   ("band-3", "A golfer seen from behind in the bone Oversized Sport Polo with 5 Strikes and the tally on the back", "Oversized Sport Polo, bone")]),
 "bag": ("The hardware &middot; Malbon&rsquo;s own photos",
  "Gibbs said they were &ldquo;really psyched to be offering actual hardware in the form of golf clubs.&rdquo; The covers match the clothes.",
  [("band-4", "Three copper-plated Makino wedges in a green golf bag", "The Makino wedges"),
   ("band-5", "The suede-top driver and wood covers and a striped knit cover in a golf bag on the course", "Driver and wood covers"),
   ("band-6", "The burnt sienna plaid Emblem Blade Cover on a putter in a golf bag", "Emblem Blade Cover")]),
}
TIMELINE = [
 ("V1", "April 2023", "UNDEFEATED&rsquo;s first move into golf: a two-wave drop of dual-branded jackets, hoodies, tees, bucket hats, headcovers and a Cordura travel bag."),
 ("V2", "December 6, 2024", "Mostly black and white with UNDEFEATED&rsquo;s tiger camo, built around rain gear and layering, with a campaign shot at Bandon Dunes in the wind and rain."),
 ("V3", "December 8, 2026", "Tartan, pleated trousers, wool-cashmere knits, velour, polos and, for the first time, golf clubs: three copper Makino wedges that sold out the same day."),
]
PQ = ("I think for this collection we leaned a bit away from our shared streetwear roots and really put together a strong and considered capsule that is &ldquo;Golf First&rdquo;.",
      "Chris Gibbs, UNDEFEATED, to Hypebeast, December 8, 2026")
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>The first two Malbon x UNDEFEATED drops were streetwear brands doing golf: tiger camo, rain shells and bunker-poster tees. V3 goes the other way. It is built from the clubhouse out: a tartan-lined links jacket, double-pleated plaid trousers, cashmere quarter-zips, a velour sweater vest and an Italian flat cap. The streetwear is still there, in six graphic tees and four hoodies, but it is no longer the point.</p>
    <p>The bigger news is the hardware. For the first time, the collab includes golf clubs: three copper-plated wedges forged in Japan by Makino, at $319 each. They sold out on both malbon.com and undefeated.com on launch day. Their diamond face is not legal for tournament play, which tells you who they were for. One of the graphic tees has the three wedges printed on the back, which is now the most affordable way to own them.</p>
    <p>Rather than list 47 products, we split the drop into the six looks we would actually wear, with every piece shoppable next to the photo, then put the bag and accessories at the end. Prices run from $54 for a snapback or the glove to $498 for the stand bag.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">Details</div>
      <div class="sidebar-detail"><span class="l">Collection</span><span>Malbon x UNDEFEATED V3</span></div>
      <div class="sidebar-detail"><span class="l">Released</span><span>December 8, 2026</span></div>
      <div class="sidebar-detail"><span class="l">Where</span><span>malbon.com and undefeated.com</span></div>
      <div class="sidebar-detail"><span class="l">Palette</span><span>Dark green, chocolate, bone, palomino, burnt sienna, black, two plaids</span></div>
      <div class="sidebar-detail"><span class="l">Pieces here</span><span>47 men&rsquo;s and unisex listings</span></div>
      <div class="sidebar-detail"><span class="l">Range</span><span>$54&ndash;$498</span></div>
      <div class="sidebar-detail"><span class="l">Clubs</span><span>Makino wedges, 50&deg;/54&deg;/58&deg; (sold out)</span></div>
      <a href="https://malbon.com/collections/undefeated-v3" target="_blank" rel="noopener" class="sidebar-cta">Shop the collection &#8599;</a>
      <div class="hashtags">
        <span class="hashtag">#Malbon</span>
        <span class="hashtag">#UNDEFEATED</span>
        <span class="hashtag">#GolfCollab</span>
        <span class="hashtag">#NewCollection</span>
      </div>
      <p style="font-size:13px;line-height:1.55;margin-top:14px;opacity:.8">More Malbon on TGI: <a href="/drops/malbon-fall-2026-the-ironworks-collection" style="border-bottom:1px solid currentColor">the Ironworks collection</a>, <a href="/drops/malbon-x-grateful-dead" style="border-bottom:1px solid currentColor">Malbon x Grateful Dead</a> and <a href="/drops/arsham-malbon-chapter-three" style="border-bottom:1px solid currentColor">Arsham x Malbon</a>.</p>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">details</a></div>
  </aside>
</section>
"""
FAQ = [
 ("When did Malbon x UNDEFEATED V3 come out?", "The collection went live on malbon.com on the morning of December 8, 2026, Pacific time, and on undefeated.com the same day."),
 ("How much is Malbon x UNDEFEATED V3?", "Snapbacks and the glove are $54, tees $78, dad hats $58, polos $148 to $298, hoodies $178, chinos $228, the Double Tuck trousers $248, the Tartan Links Jacket $368, the cashmere quarter-zip $378 and the stand bag $498, as of December 8, 2026."),
 ("Are the Makino wedges still available?", "No. All three lofts (50, 54 and 58 degrees, $319 each) showed as sold out on both malbon.com and undefeated.com on launch day, December 8, 2026."),
 ("Are the Makino wedges legal for tournament play?", "No. Malbon's product page says the diamond face pattern does not conform to USGA and R&A equipment rules, so the wedges are for recreational play only."),
 ("Is this the first Malbon x UNDEFEATED collab?", "No, it is the third. The first dropped in April 2023 and the second on December 6, 2024, with a campaign shot at Bandon Dunes."),
 ("Where can I buy it?", "Online at malbon.com (the Undefeated V3 collection) and at undefeated.com, where the collab pieces are listed as UNDEFEATED X MALBON."),
]
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
CSS = ('<style>/*TGI-LOOKS*/.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}'
       '.ig-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:0 0 34px}.ig-grid figure{margin:0}.ig-grid img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:#e8e5dc}.ig-cap{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink);opacity:.5;margin-top:8px;line-height:1.5}@media(max-width:720px){.ig-grid{grid-template-columns:repeat(2,1fr);gap:10px}}'
       '.look{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:32px;align-items:start}.look-fig{position:sticky;top:84px;margin:0}.look-fig img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:#e8e5dc}'
       '.look-fig figcaption{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;opacity:.55;margin-top:10px;line-height:1.5}.look-total{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--grass);margin:-6px 0 18px}'
       '.look .products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}@media(max-width:820px){.look{grid-template-columns:1fr;gap:20px}.look-fig{position:static;max-width:520px;margin:0 auto}}@media(max-width:480px){.look .products-grid[data-n]>.product-card{flex-basis:calc((100% - 12px)/2)}.look .products-grid[data-n]{gap:12px}}'
       '.look-nav{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:0 auto 8px;max-width:980px}.look-nav a{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;border:.5px solid rgba(20,20,20,.35);padding:7px 12px;color:inherit;text-decoration:none}.look-nav a:hover{background:var(--grass);color:#fff}'
       '.tl{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;max-width:980px;margin:0 auto}.tl>div{padding:18px 16px;border:.5px solid rgba(20,20,20,.2)}.tl .v{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--grass);margin-bottom:6px}.tl p{font-size:15px;line-height:1.5;margin:0}@media(max-width:720px){.tl{grid-template-columns:1fr}}'
       '.so-card .product-gallery{position:relative}.so-badge{position:absolute;top:10px;left:10px;z-index:3;background:#8b1e1e;color:#fff;font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;padding:4px 8px}.so-card .pg-frame img{filter:saturate(.85)}</style>\n')


def card(i, idx):
    fr = FRN[i]; name = nice(i); so = i in SOLD
    label = H.unescape(f"Malbon x UNDEFEATED {name}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    nav = ""
    if len(fr) > 1:
        dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
        nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
               f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>')
    badge = '<span class="so-badge">Sold out</span>' if so else ""
    link = ('<a href="{u}" target="_blank" rel="noopener" class="product-link">Sold out &middot; see it &#8599;</a>' if so else
            '<a href="{u}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a>').format(u=url(i))
    return (f'<div class="product-card{" so-card" if so else ""}" id="p-{idx}" data-frames="{len(fr)}"><div class="product-gallery">{badge}'
            f'<div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body"><div class="product-brand">Malbon x UNDEFEATED</div>'
            f'<div class="product-name">{name} &middot; {price(i)}</div>'
            f'<div class="product-desc">{COPY[i]}</div>{link}</div></div>')


def look_html(L, n0):
    anchor, num, name, img, ids, alt, kick = L
    total = sum(CAT[i]["price_usd"] for i in ids)
    cards = "\n".join(card(i, n0 + j) for j, i in enumerate(ids))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{num} &middot; {len(ids)} pieces</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{name}</h2>\n'
            f'  <p class="cat-kicker">{kick}</p>\n'
            f'  <div class="look">\n    <figure class="look-fig"><img src="{IMG}/{img}.jpg" alt="{alt}" loading="lazy" />'
            f'<figcaption>{num}: {name} &middot; Malbon&rsquo;s studio photo</figcaption></figure>\n'
            f'    <div><div class="look-total">Every piece in this look: ${total:,.0f}</div>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div></div>\n  </div>\n</section>\n'), n0 + len(ids)


def bag_html(n0):
    cards = "\n".join(card(i, n0 + j) for j, i in enumerate(BAG))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{len(BAG)} pieces</div>\n'
            f'  <h2 class="products-hdr" id="in-the-bag">In the Bag</h2>\n'
            f'  <p class="cat-kicker"><strong>The stand bag, covers, wedges and small stuff</strong>Everything matches the clothes: dark green, bone, palomino and the burnt sienna plaid. The three wedges are sold out, but they are listed here so you can see them.</p>\n'
            f'    <div class="products-grid" data-n="{len(BAG)}">\n{cards}\n    </div>\n</section>\n'), n0 + len(BAG)


def band(k):
    kick, line, items = BANDS[k]
    figs = "\n".join(f'  <figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>' for f, alt, cap in items)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <p class="cat-kicker"><strong>{kick}</strong>{line}</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


def timeline():
    cells = "".join(f'<div><div class="v">{v} &middot; {d}</div><p>{t}</p></div>' for v, d, t in TIMELINE)
    nav = "".join(f'<a href="#{L[0]}">{L[2]}</a>' for L in LOOKS) + '<a href="#in-the-bag">In the Bag</a>'
    return (f'\n<section class="products" style="margin-top:8px;">\n  <h2 class="products-hdr" id="three-collections">Three Collections In</h2>\n'
            f'  <p class="cat-kicker"><strong>How we got here</strong>Malbon and UNDEFEATED have now done three collections together, and each one has moved a little further onto the course.</p>\n'
            f'  <div class="tl">{cells}</div>\n</section>\n'
            f'\n<section class="products" style="margin-top:8px;">\n  <p class="cat-kicker" style="text-align:center"><strong>Jump to a look</strong></p>\n  <nav class="look-nav">{nav}</nav>\n</section>\n')


def pq():
    q, who = PQ
    return (f'\n<div class="pull-quote" style="margin:56px auto 24px">\n  <div class="pull-quote-inner">'
            f'&ldquo;{q}&rdquo;<span class="pull-quote-attr">&mdash; {who}</span></div>\n</div>\n')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>' for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for i in [i for L in LOOKS for i in L[4]] + BAG:
        items.append({"@type": "ListItem", "position": pos, "url": url(i), "name": H.unescape("Malbon x UNDEFEATED " + nice(i))}); pos += 1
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


def main(apply_):
    ids = [i for L in LOOKS for i in L[4]] + BAG
    assert len(ids) == N == 47 == len(set(ids)) and not set(ids) & {44, 45}, len(ids)
    assert set(ids) == set(COPY), set(ids) ^ set(COPY)
    for i in ids:
        assert FRN[i] and all((ROOT / f.lstrip("/")).is_file() for f in FRN[i]), i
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
    <span>December 8, 2026</span><span class="dot"></span>
    <span>Malbon x UNDEFEATED &middot; Collection Three</span><span class="dot"></span>
    <span>47 pieces &middot; prices checked December 8, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="The Malbon x UNDEFEATED Second to None stand bag in dark green and cream, standing on a fairway with knit headcovers and an iron in it" fetchpriority="high" /></div></div>
"""
    body += TAKE + pq() + timeline() + band("campaign")
    n = 1
    for L in LOOKS:
        o, n = look_html(L, n); body += o
    body += band("bag")
    o, n = bag_html(n); body += o
    body += faq_html()
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    print(f"  {n-1} cards")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Mackem", "Kalamunda", "Killhope", "Golf Digest", "MyGolfSpy", "Golf.com", "Miranda", "Rubi", "Skirt"):
        if leak in above: bad.append("leak " + leak)
    if fin.count('class="product-card') != N: bad.append("card count")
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
