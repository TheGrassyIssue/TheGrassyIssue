#!/usr/bin/env python3
"""build-devereux-revisit.py — Brand Revisited: Devereux Golf, on the same URL as the July 27, 2026 Brand to Know. 9 December 2026.
Lenny: "We need to refresh this page as a brand revisited" -> options sheet (58) -> "build it and include the founder spotlight" (my picks: 45).
FACTS: research/devereux-revisit/brief.md + catalogue.json (devereuxgolf.com products.json, Dec 9 2026; collection pages and the brand's own blog).
Founder spotlight: Robert "Bert" Brunner's Oct 14, 2026 post "From Arizona to Osaka" (verbatim), plus his 2014 interview quotes already on our page.
Prices are list prices; Devereux's holiday discounts apply at checkout. datePublished kept (2026-07-27), dateModified bumped.
Corrections vs. our July page: Devereux makes pants now; the Mineral Snake anorak we ran has a hood; the new Skull Caddie covers are PU, the holiday covers cowhide.
PHOTOS: Devereux's own (research/devereux-revisit/frame.py). Osaka crowd and group shots left out.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"
TITLE = "Devereux Golf Revisited: Pants, Cowhide Covers and Osaka"
DESC = ("Back to Devereux Golf five months on: the El Classico pant, Wayne canvas jackets, sherpa and Western fleece, cowhide "
        "headcovers, the State Pack, a flagship store in Osaka and 45 new picks.")
H1 = "Devereux Golf, Revisited &mdash; Pants, Cowhide and a Store in Osaka"
BC = "Brand Revisited: Devereux Golf"
SLUG = "brand-to-know-devereux-golf"
IMG = "/images/devereux-revisit"
PUB, MOD = "2026-07-27", "2026-12-09"
SK = {o["D"]: o for o in json.loads((ROOT / "research/devereux-revisit/sheet-key.json").read_text())}
FRN = json.loads((ROOT / "research/devereux-revisit/frames.json").read_text())
B = "Devereux"
NAME = {
 "D1": "El Classico Pant, Faded Navy", "D2": "El Classico Pant, Brindle", "D3": "El Classico Pant, Brown",
 "D4": "Wayne Jacket, Tan", "D5": "Wayne Jacket, Black", "D6": "Wayne Vest, Black", "D7": "Full Zip Sherpa Jacket, Natural",
 "D8": "Full Zip Sherpa Jacket, Black", "D9": "Goodnight Jacket, Tan", "D10": "Goodnight Jacket, Catacomb",
 "D11": "Western Fleece, Bone", "D12": "Western Fleece, Brindle",
 "D14": "Smokin&rsquo; Zaleas Crewneck Sweater, Black", "D15": "Member Guest Crew, Black", "D16": "Waffle Crew, Faded Black",
 "D18": "Back9 Checker Polo, Black / Tobacco", "D19": "Back9 Checker Polo, Black / White", "D20": "Tree Camo Long Sleeve Polo",
 "D21": "Scorpion Icon Polo, Catacomb", "D22": "Scorpion Icon Polo, Stone", "D23": "Front9 Polo, White / Black",
 "D25": "Labyrinth Polo, Petrol Blue", "D26": "Camelback Polo, Brown / White Stripe", "D27": "Skull Caddie Tips Polo, Tan",
 "D28": "Cowhide Barrel Driver Cover", "D29": "Cowhide Fairway Cover", "D30": "Cowhide Hybrid Cover", "D31": "Cowhide Blade Putter Cover",
 "D34": "Skull Caddie Driver Cover, Tan", "D36": "Skull Caddie Blade Putter Cover, Black", "D38": "Checkered Barrel Driver Cover, Black / Gold",
 "D41": "Saddle Up Blade Putter Cover", "D43": "A-Player Wool Caddie Hat", "D44": "Heffy Scorpion Club Hat, Cream / Black",
 "D45": "Golden State Country Club Hat", "D47": "Sorry We Are Golfing Hat", "D48": "Breakfast Ball Tee, Forest Green",
 "D49": "Coastal Cruiser Tee, White", "D50": "Smokin&rsquo; Desert Tee, Faded Bone", "D51": "All The Smoke Tee, Faded Black",
 "D52": "Open 24 Hours Tee, Faded Black", "D54": "Grand Canyon Country Club Tee, Brindle", "D55": "Checkered Shoe Bag, Black",
 "D56": "Skull Caddie Knitted Towel", "D57": "Coffee Mug, Smokin&rsquo; Desert",
}
COPY = {
 "D1": "The first real trouser in the line. Devereux cut it roomy, with a 16-inch leg opening, after &ldquo;the guys who made golf look cool before performance pants took over.&rdquo; Faded navy has the best size run.",
 "D2": "The same relaxed pant in brindle, a soft tan. Wear it with the brindle Western Fleece and the whole outfit is one color.",
 "D3": "The brown El Classico. Only two sizes were left on December 9, so move fast or wait for a restock.",
 "D4": "Our pick. A cotton canvas work jacket with a full zip, a Western yoke across the back and a metal Devereux plate at the neck. It is the jacket the Devco Twill was heading toward.",
 "D5": "The Wayne in black, every size in stock. Over a checker polo, it is the darkest look in the post.",
 "D6": "The Wayne without sleeves: same canvas, same Western back yoke and plate. Layer it over a long-sleeve polo.",
 "D7": "A natural sherpa fleece with a stand collar, a contrast back yoke, zip pockets and the Skull Caddie patch. It sits on Devereux&rsquo;s best-sellers page.",
 "D8": "The sherpa in black. Warmer than it looks and quieter than most of the line.",
 "D9": "A snap-front shirt jacket in midweight knitted twill, with two flap chest pockets. Devereux calls it West Coast inspired; it works as a jacket on the course and a shirt off it.",
 "D10": "The Goodnight in catacomb, a dark brown. The more wearable color.",
 "D11": "A fleece pullover with a collar, a snap placket, a Western back yoke and checker-pattern snaps. Nobody else in golf makes this shape.",
 "D12": "The Western Fleece in brindle. Pair it with the brindle El Classico.",
 "D14": "The holiday sweater: the Smokin&rsquo; Caddie in textured chenille on a black cotton crew. &ldquo;Wear it for the round or keep it on for the one after.&rdquo;",
 "D15": "A soft knit crew with the Skull Caddie on the chest and Member Guest embroidered across the back.",
 "D16": "The waffle crew we ran in Mineral in July, now in faded black. Devereux&rsquo;s Course Waffle fabric with a little stretch.",
 "D18": "Devereux&rsquo;s checker print on a long-sleeve performance polo, &ldquo;made for rounds that carry into cooler hours.&rdquo; Black and tobacco is the one to get.",
 "D19": "The Back9 in black and white, for anyone who wants the checker louder.",
 "D20": "An all-over tree camo long-sleeve polo with a contrast collar. Only a large was left on December 9.",
 "D21": "A plain performance pique polo with an embroidered scorpion, in catacomb brown. The quiet Devereux.",
 "D22": "The Scorpion Icon in stone. It goes under every layer above.",
 "D23": "The checker in short sleeves with a knitted mesh collar.",
 "D25": "A petrol blue pique polo with a ribbed contrast collar and a Skull Caddie applique.",
 "D26": "A brushed pique stripe with a contrast collar. The most conventional good polo they make.",
 "D27": "A tipped polo in tan with the Skull Caddie on the chest.",
 "D28": "Devereux&rsquo;s first genuine cowhide covers, from the holiday drop. A barrel driver cover with leather piping and a metal plate on top. At $98 it is the most expensive cover they make.",
 "D29": "White PU leather with DEVEREUX cut out of cowhide across the front. The loudest cover in the post.",
 "D30": "The cowhide barrel in a smaller hybrid size, with leather piping and the metal plate.",
 "D31": "The cowhide blade putter cover, to match the set.",
 "D34": "The refreshed Skull Caddie fitted cover in tan. It is PU leather, not leather, with plush lining and a metal nameplate on the back.",
 "D36": "An oversized Skull Caddie that wraps around a blade putter cover, with a four-magnet closure. Built for Newport-style blades.",
 "D38": "A barrel cover stitched from individual black and gold checker panels.",
 "D41": "Marlboro-style cowboy artwork on a blade putter cover, with a magnetic closure. Devereux calls it a little Wild West for the short game.",
 "D43": "Gray wool, a black suede brim and a leather Skull Caddie patch. The quietest cap Devereux makes.",
 "D44": "A cream canvas cap with black trim and the scorpion stitched flat on the front. From the holiday drop.",
 "D45": "The California cap from the State Pack, with a Golden State Country Club patch.",
 "D47": "Black corduroy with Sorry We Are Golfing in raised embroidery. A winter-weight cap.",
 "D48": "Holiday Caddie Series: the Caddie at a table in the Devereux Caf&eacute;, printed on the back of a green tee.",
 "D49": "Holiday Caddie Series: the Caddie driving through Palm Springs with clubs in the back of a convertible.",
 "D50": "Holiday Caddie Series: an Arizona round in checks and chaps, on a bone tee.",
 "D51": "A cigar-smoking skull in a golf cap and Pioneertown Country Club lettering on the back. From Fall 2.",
 "D52": "A roadside neon sign for the Pioneertown Country Club, open 24 hours.",
 "D54": "The Arizona tee from the State Pack. Devereux&rsquo;s home state, on brindle brown.",
 "D55": "A checker shoe bag with the Skull Icon, zip closures, carry handles and vents.",
 "D56": "A knitted cotton towel with the Skull Caddie and a checker border.",
 "D57": "A 12-ounce ceramic mug with the Smokin&rsquo; Desert artwork. Devereux&rsquo;s first mugs, added in December.",
}
def price(k):
    return f"${float(SK[k]['price'].strip('$').replace(',', '')):,.0f}"
P = {k: (B, NAME[k], price(k), SK[k]["url"], COPY[k]) for k in FRN}
SECTIONS = [
 ("Pants, Finally", "pants", ["D1", "D2", "D3"],
  "<strong>Three pieces &middot; $88</strong>In July we wrote that Devereux didn&rsquo;t make pants. That changed in late September with the El Classico, a relaxed twill trouser in three colors."),
 ("Outerwear for Winter", "outerwear", ["D4", "D5", "D6", "D7", "D8", "D9", "D10", "D11", "D12"],
  "<strong>Nine pieces &middot; $88&ndash;$148</strong>All from Twilight: Fall 2, the second half of the Pioneertown story. Canvas, sherpa, knitted twill and fleece, most of it with a Western yoke across the back."),
 ("Knits", "knits", ["D14", "D15", "D16"],
  "<strong>Three pieces &middot; $74&ndash;$124</strong>The holiday chenille crew, a Member Guest knit and the waffle crew in a new color."),
 ("Polos", "polos", ["D18", "D19", "D20", "D21", "D22", "D23", "D25", "D26", "D27"],
  "<strong>Nine pieces &middot; $68&ndash;$78</strong>Long sleeves for winter, the checker print, and the quiet scorpion polos."),
 ("Headcovers, Now in Cowhide", "headcovers", ["D28", "D29", "D30", "D31", "D34", "D36", "D38", "D41"],
  "<strong>Eight pieces &middot; $58&ndash;$98</strong>All four covers we picked in July are gone from the store. The replacements: genuine cowhide from the holiday drop, the refreshed Skull Caddie set in PU leather, the checker barrels and the Saddle Up putter cover."),
 ("Hats", "hats", ["D43", "D44", "D45", "D47"], "<strong>Four pieces &middot; $38</strong>Wool, canvas and corduroy."),
 ("Tees", "tees", ["D48", "D49", "D50", "D51", "D52", "D54"],
  "<strong>Six pieces &middot; $38&ndash;$44</strong>The holiday Caddie Series, two Pioneertown tees and the Arizona tee from the State Pack."),
 ("Small Stuff", "small", ["D55", "D56", "D57"], "<strong>Three pieces &middot; $28&ndash;$88</strong>A shoe bag, a towel and the first Devereux mug."),
]
N = sum(len(s[2]) for s in SECTIONS)
BANDS = {
 "outerwear": ("In the lookbooks", "Twilight: Fall 2 and the checker, from Devereux&rsquo;s own shoots.",
   [("band-1-1", "A man in the Devereux Goodnight Jacket in catacomb and a green cap standing in the desert with wind turbines behind", "Goodnight Jacket"),
    ("band-1-2", "A golfer in the Devereux Front9 checker polo on the course", "Front9 Polo"),
    ("band-1-3", "A Devereux cowhide barrel driver cover on a wooden table", "Cowhide Barrel")]),
 "polos": ("Desert rounds", "Polos and tees on the course in Arizona.",
   [("band-2-1", "A golfer in a petrol blue Devereux Labyrinth polo and black cap in the Arizona desert", "Labyrinth Polo"),
    ("band-2-2", "A man seen from behind in the Devereux Coastal Cruiser tee", "Coastal Cruiser Tee"),
    ("band-2-3", "A golfer in the Devereux Camelback stripe polo and a cap on a desert course", "Camelback Polo")]),
}
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>We first wrote about Devereux in July, days before Pioneertown Golf Club&rsquo;s first drop came out. Five months on, the Scottsdale brand has done more than restock. It added pants, built a real winter wardrobe, made its first genuine cowhide headcovers and opened a flagship store in Osaka. This page replaces our July profile.</p>
    <p><strong>What&rsquo;s new.</strong> Twilight: Fall 2 arrived in late September with the El Classico pant, the Wayne canvas jacket and vest, a sherpa, the Goodnight shacket, a Western fleece and long-sleeve polos. The State Pack followed in October with Arizona, California and Texas country club tees and caps. The holiday drop, Stay Another Round, landed on December 1 with cowhide covers, a chenille crewneck and three Caddie Series tees.</p>
    <p><strong>Where it is heading.</strong> The Western idea from July got stronger. Yokes, snaps and canvas now run through the outerwear, and Devereux&rsquo;s own line for it is &ldquo;modern Western golf without the cowboy costume.&rdquo; If you buy one thing, make it the Wayne Jacket in tan.</p>
    <p><strong>Prices.</strong> These are list prices from December 9, 2026. Much of the store is on a holiday discount that only shows at checkout.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">What&rsquo;s New</div>
      <div class="sidebar-detail"><span class="l">Twilight: Fall 2</span><span>Late Sept</span></div>
      <div class="sidebar-detail"><span class="l">Osaka flagship</span><span>Fall 2026</span></div>
      <div class="sidebar-detail"><span class="l">State Pack</span><span>Oct 16</span></div>
      <div class="sidebar-detail"><span class="l">Stay Another Round</span><span>Dec 1</span></div>
      <div class="sidebar-detail"><span class="l">Range here</span><span>$28&ndash;$148</span></div>
      <div class="sidebar-detail"><span class="l">Our pick</span><span>Wayne Jacket, Tan</span></div>
      <a href="https://devereuxgolf.com/" class="sidebar-cta" target="_blank" rel="noopener">Shop Devereux &#8599;</a>
      <div class="hashtags">
        <span class="hashtag">#DevereuxGolf</span>
        <span class="hashtag">#BrandRevisited</span>
        <span class="hashtag">#Pioneertown</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">details</a></div>
  </aside>
</section>
"""
SPOTLIGHT = f"""
<section class="products" style="margin-top:8px;">
  <div class="drop-tag grass">Founder Spotlight</div>
  <p class="cat-kicker"><strong>Osaka, Nagoya &middot; from Bert&rsquo;s post</strong>In October Bert wrote about flying to Japan for the opening of a Devereux flagship in Osaka: the store at night, the product wall and a round outside Nagoya.</p>
  <div class="ig-grid">
  <figure><img src="{IMG}/fs-1.jpg" alt="Inside the Devereux Osaka store at night, with a red rug, wood tables and racks of clothing" loading="lazy" /><figcaption class="ig-cap">Inside the Osaka store</figcaption></figure>
  <figure><img src="{IMG}/fs-2.jpg" alt="A shelf of Devereux leather bags above a rack of jackets and shirts in the Osaka store" loading="lazy" /><figcaption class="ig-cap">The product wall</figcaption></figure>
  <figure><img src="{IMG}/fs-3.jpg" alt="A golf cart beside a fairway in the hills outside Nagoya" loading="lazy" /><figcaption class="ig-cap">The round outside Nagoya</figcaption></figure>
</div>
</section>

<div class="pull-quote" style="margin:56px auto 24px">
  <div class="pull-quote-inner">&ldquo;To have a team across the Pacific believe in your vision enough to invest in it, build a store around it, and welcome you into their community is a hell of a feeling.&rdquo;<span class="pull-quote-attr">&mdash; Bert Brunner, co-founder, October 2026</span></div>
</div>

<section class="products" data-btk="founder" style="border-top:none;padding-top:48px">
  <h2 class="products-hdr" id="founders">In Their Words &mdash; Bert and Will Brunner</h2>
  <p class="cat-kicker"><strong>Founders&rsquo; voice</strong>Quotes below are verbatim from a 2014 interview with Bert and his October 2026 post on Devereux&rsquo;s site.</p>
  <div class="bk-founder" style="display:grid;grid-template-columns:420px 1fr;gap:40px;align-items:start;max-width:1100px">
    <div>
      <div style="border:.5px solid var(--ink);overflow:hidden">
        <img src="{IMG}/founders.jpg" alt="Two men in Devereux Golf polos and hats on a desert golf course, from Devereux&rsquo;s Behind the Brand page" loading="lazy" style="width:100%;aspect-ratio:5/4;object-fit:cover;display:block" />
      </div>
      <div class="ig-cap">From Devereux&rsquo;s Behind the Brand page. Photo: Devereux</div>
    </div>
    <div style="font-size:16px;line-height:1.7">
      <p>Devereux is two brothers. Robert, who goes by Bert, studied geology at TCU, went into the gas industry, hated it, and spent a year at fashion school in Los Angeles. He came back with the idea for a golf line and pitched it to his brother Will, who runs the business side. That was 2013. They named it after their grandmother: &ldquo;She still wears high heels to this day, she&rsquo;s a neat old lady,&rdquo; Bert said in 2014.</p>
      <p style="margin-top:16px">The reason was simple. Bert couldn&rsquo;t find anything he wanted to wear. &ldquo;It all came from when I played, thinking, &lsquo;What can I wear?&rsquo;&rdquo; he said then. &ldquo;The problem is that there&rsquo;s nothing that was fun on the course and off the course. Nothing for a night out.&rdquo; Bert is still the one who thinks about how the brand should look and feel; Will, who is based in Fort Worth, runs the operation.</p>
      <p style="margin-top:16px">Osaka is the newest chapter. The store, built by Devereux&rsquo;s Japanese partners, sits in a neighborhood Bert describes as &ldquo;the kind of place where you walk the streets, meet friends, stop into shops, and pay attention to what people are wearing.&rdquo; What struck him was how the team had read the brand: &ldquo;Our friends across the Pacific had taken the culture and character of the American Southwest and interpreted it through their own perspective.&rdquo; The opening ran into a 19th-hole after-party, a round in the hills outside Nagoya (&ldquo;My score wasn&rsquo;t much to talk about. The views and company were.&rdquo;) and a few days in Tokyo.</p>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:28px;padding-top:24px;border-top:.5px solid rgba(20,20,20,.15)">
        <div>
          <div style="font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;opacity:.55;margin-bottom:6px">The Name</div>
          <div style="font-size:14px;line-height:1.6;opacity:.85">&ldquo;We just named it after her, we wanted to keep it in the family.&rdquo;</div>
        </div>
        <div>
          <div style="font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;opacity:.55;margin-bottom:6px">The Long Haul</div>
          <div style="font-size:14px;line-height:1.6;opacity:.85">&ldquo;I&rsquo;ve been in the trenches with Devereux since day one.&rdquo;</div>
        </div>
        <div>
          <div style="font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;opacity:.55;margin-bottom:6px">The Trip</div>
          <div style="font-size:14px;line-height:1.6;opacity:.85">&ldquo;I keep coming back to the fact that golf brought us there.&rdquo;</div>
        </div>
      </div>
    </div>
  </div>
</section>
"""
CHANGES = """
<section class="products" data-btk="story" style="margin-top:8px;padding-bottom:48px">
  <div class="drop-tag grass">What We Got Wrong</div>
  <h2 class="products-hdr" id="corrections">Corrections to Our July Page</h2>
  <div class="writeup-body">
    <p>Our July profile said Devereux didn&rsquo;t make pants. It does now. The Anorak Jacket we featured in Mineral Snake is a full-zip hoodie, not a half-zip. We called every Devereux cover leather; the new Skull Caddie fitted set is PU leather, and most of the holiday covers are genuine cowhide. Four of the covers we picked in July, and the Thunderbird Bomber, are no longer on the store, and the Mount Gay Sunday Bag and Never Lay Up shoe bag are sold out.</p>
    <p>For more Devereux, see our <a href="/drops/fall-drops-eastside-students-devereux">fall drops roundup</a> and the <a href="/brands/devereux-golf">Devereux brand page</a>.</p>
  </div>
</section>
"""
FAQ = [
 ("Does Devereux Golf make pants?", "Yes. The El Classico Pant arrived in late September 2026 in Faded Navy, Brindle and Brown at $88. It is a relaxed twill trouser with a 16-inch leg opening, sized by waist and inseam."),
 ("Who founded Devereux Golf?", "Brothers Robert \"Bert\" and Will Brunner, in 2013. Bert went to fashion school in Los Angeles before starting the brand; Will runs business operations. The brand is named after their grandmother."),
 ("Does Devereux have a store?", "In October 2026 Devereux's Japanese partners opened a Devereux flagship in Osaka. In the US the brand sells through devereuxgolf.com and golf retailers."),
 ("Are Devereux headcovers leather?", "Some are. Most of the holiday 2026 covers are genuine cowhide ($88 to $98). The Skull Caddie fitted covers are premium PU leather ($58)."),
 ("How much is Devereux Golf?", "As of December 9, 2026: hats $38, tees $38 to $44, polos $68 to $78, pants $88, knits $74 to $124, outerwear $88 to $148 and headcovers $58 to $98. Holiday discounts apply at checkout."),
]
HERO_ALT = "Three photos from Devereux: a golfer in the Back9 checker polo in the Arizona desert, a man in the Smokin&rsquo; Zaleas chenille crewneck, and the Smokin&rsquo; Desert tee on a golfer outdoors"
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
GRID_CSS = ('<style>/*TGI-DV-GRID*/.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}'
            '.ig-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:0 0 34px}.ig-grid figure{margin:0}.ig-grid img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:#e8e5dc}.ig-cap{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink);opacity:.5;margin-top:8px;line-height:1.5}@media(max-width:720px){.ig-grid{grid-template-columns:repeat(2,1fr);gap:10px}}.bk-founder{max-width:1100px}@media(max-width:820px){.bk-founder{grid-template-columns:1fr!important}}</style>\n')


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
         "url": URL, "image": og, "datePublished": PUB, "dateModified": MOD,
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


QUOTES = {  # pull quote placed before the section; all verbatim (Bert's Oct 14, 2026 post, his 2014 interview, Devereux's Behind the Brand page)
 "knits": ("It was warm, inviting, and stylish, with a feeling that made you want to stay awhile.", "Bert Brunner, on the Osaka store, 2026"),
 "polos": ("Things took off a lot faster than I expected.", "Bert Brunner, on the brand&rsquo;s first year, 2014"),
 "headcovers": ("We believe golf is more than tradition. It&rsquo;s a lifestyle. It&rsquo;s social. It&rsquo;s evolving.", "Devereux, Behind the Brand"),
 "hats": ("There&rsquo;s a lot you can learn by walking into a shop or sitting in a caf&eacute; and paying attention.", "Bert Brunner, on Tokyo, 2026"),
 "tees": ("We&rsquo;re car fans at Devereux. A vintage Z in Japan was always going to be a highlight.", "Bert Brunner, on the Osaka opening, 2026"),
 "small": ("We&rsquo;re back in Arizona, grateful and ready to keep building.", "Bert Brunner, October 2026"),
}


def pull(k):
    t, a = QUOTES[k]
    return (f'\n<div class="pull-quote" style="margin:56px auto 24px">\n'
            f'  <div class="pull-quote-inner">&ldquo;{t}&rdquo;<span class="pull-quote-attr">&mdash; {a}</span></div>\n</div>\n')


def band(k):
    kick, line, items = BANDS[k]
    figs = "\n".join(f'  <figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>' for f, alt, cap in items)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <p class="cat-kicker"><strong>{kick}</strong>{line}</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


def section(sec, n0):
    h2, anchor, ids, kicker = sec
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{len(ids)} picks</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n'
            f'  <p class="cat-kicker">{kicker}</p>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n'), n0 + len(ids)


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
    <span>Brand Revisited &middot; Scottsdale, Arizona &middot; Since 2013</span><span class="dot"></span>
    <span>{N} picks &middot; prices checked December 9, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{HERO_ALT}" fetchpriority="high" /></div></div>
"""
    body += TAKE + SPOTLIGHT
    n = 1
    for s in SECTIONS:
        if s[1] in QUOTES: body += pull(s[1])
        o, n = section(s, n); body += o
        if s[1] in BANDS: body += band(s[1])
    body += CHANGES + faq_html()
    out = head_top() + head_rest.replace("</head>", GRID_CSS + "</head>", 1) + body + tail
    print(f"  {n-1} cards")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Mackem", "Kalamunda", "Killhope", "Will Devereux"):
        if leak in above: bad.append("leak " + leak)
    if fin.count('class="product-card"') != N: bad.append("card count")
    txt = re.sub(r"\bFort\s+Worth\b", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<script\b.*?</script>", " ", above)))
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out"):
        if re.search(rf"\b{w}\b", txt, re.I): bad.append("banned " + w)
    srcs = re.findall(rf'src="({IMG}/[^"]+)"', above)
    if len(srcs) != len(set(srcs)): bad.append("repeated image")
    for f in set(srcs):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides|brands)/[^"#]+)"', above)):
        p = ROOT / (href.lstrip("/") + ".html")
        if not p.is_file() and not (ROOT / href.lstrip("/") / "index.html").is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
