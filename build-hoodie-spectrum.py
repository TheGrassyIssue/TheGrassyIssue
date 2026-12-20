#!/usr/bin/env python3
"""build-hoodie-spectrum.py — The Hoodie Spectrum, 20 December 2026. Structure cloned from build-all-black-2.py.
Lenny: "a hoodie round up that follows the color spectrum organized from white to black with the rainbow in the middle.
All our favorite picks" -> options sheet (133) -> "let's build it with a bunch of options" -> layout A (paint-chip wall)
mixed with B (color chapters). The wall is a clickable index of paint chips (measured from each hoodie's own photo);
each chip jumps to its card in the color chapters below.
PICKS: research/hoodie-spectrum/final.json (Hoodie & Shorts Vol. 2 sheet, the Fall Hoodie Edit, and fresh rainbow finds).
Past picks were re-shot from each store's other photos so nothing repeats on the site; picks with no unused photo were cut.
PRICES: each store's own listing, checked December 18-20, 2026. Non-USD with a US estimate: AUD 0.66, GBP 1.27, EUR 1.08, JPY 150 to the dollar.
PHOTOS: research/hoodie-spectrum/frame.py. No women, no cut-off heads, no black backgrounds.
"""
import colorsys
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"
SLUG = "the-hoodie-spectrum"
IMG = "/images/hoodie-spectrum"
DATE = "2026-12-20"
K = {o["n"]: o for o in json.loads((ROOT / "research/hoodie-spectrum/final.json").read_text())}
FR = json.loads((ROOT / "research/hoodie-spectrum/frames.json").read_text())

# n: (brand, name, price, shade, spec)
C = {
 1: ("Dual Sport", "Cloud Performance Hoodie", "$78", "Light Grey", "Nylon-poly stretch &middot; slimmer athletic fit"),
 3: ("Ashworth", "Golfman Cotton Hoodie", "$98", "Oatmeal Heather", "Cotton-rich terry with a little stretch"),
 4: ("Birds of Condor", "Norm Hood", "A$53.95 (~$36)", "Off White", "Organic cotton blend &middot; shark print, green cuffs"),
 9: ("Macade Golf", "TX Range Hoodie", "$180", "Sand", "100% cotton jacquard knit &middot; one big front pocket"),
 11: ("Devereux Golf", "Golden State Country Club Hoodie", "$84", "White Heather", "Fleece &middot; California club graphic"),
 14: ("Students Golf", "Sequence Fleece Zip Hoodie", "$84", "Cream", "100% cotton &middot; eagles embroidered across the shoulders"),
 15: ("Ashworth", "Ashworth Fleece Hoodie", "$105", "Grey", "Cotton fleece &middot; embroidered wordmark"),
 16: ("Dual Sport", "RealTree MAX-1 XT Hoodie", "$94", "RealTree Camo", "Cotton-poly &middot; wide boxy fit, vintage wash"),
 18: ("Juniper &amp; James", "Rib Knit Hoodie", "$149", "Quiet Gray", "Tencel Lyocell rib knit"),
 19: ("Parmore Golf", "Varsity Heritage Hoodie", "&pound;65 (~$83)", "Charcoal", "Collegiate Parmore print on the chest"),
 21: ("Radry Golf", "Belly Up Hoodie", "$95", "Faded Grey", "9.4 oz garment-dyed fleece &middot; screen print"),
 25: ("Apr&egrave;s Golf", "Cotton Candy Scratch Text Hoodie", "$98", "Tie-Dye", "9 oz fleece, garment tie-dyed so no two match"),
 27: ("Avoda Golf", "Avoda Golf Hoodie", "$49.99", "Dusty Rose", "Cotton-face fleece &middot; made to order"),
 28: ("Quiet Golf", "Monterey Hoodie", "$148", "Rose", "Cotton, modal and nylon, milled in Portugal"),
 30: ("STITCH Golf", "Scout Heathered Hoodie", "$128", "Laguna Pink", "Lightweight performance &middot; banded hem"),
 32: ("Winslow", "Full Zip Hoodie", "$90", "Pink", "520 GSM washed cotton &middot; double zip"),
 35: ("Malbon Golf", "Divide Hoodie", "$188", "Crimson Red/Black", "Lined, colorblocked cotton fleece &middot; art by Makoto Yamaki"),
 36: ("Golf Wang", "Glass Hoodie", "$95", "Red", "All-cotton fleece &middot; pre-order, final sale"),
 37: ("Greyson Clothiers", "Koko Sweater Hoodie", "$320", "Red Admiral", "70% wool, 30% cashmere"),
 40: ("Metalwood Studio", "Quilted Zip Hooded Sweatshirt", "$228", "Red", "Cotton shell over quilted insulation"),
 41: ("Golf Wang", "Save The Bees Hoodie", "$120", "Orange", "Heavyweight fleece &middot; bees down both sleeves"),
 42: ("Gramicci", "Hemp Zip Hooded Sweatshirt", "$55", "Burnt Orange", "Fleeceback cotton full zip &middot; down from $110"),
 43: ("Malbon x UNDEFEATED", "Fesque Champions Hoodie", "$178", "Burnt Sienna", "Heavyweight cotton &middot; felt sleeve applique"),
 44: ("Matize", "M Hoodie", "&euro;40 (~$43)", "Coral", "Organic cotton French terry &middot; down from &euro;80"),
 45: ("Gramicci", "Ladybug Hooded Sweatshirt", "$115", "Yellow", "Fleeceback jersey &middot; small ladybug graphic"),
 46: ("J.Lindeberg", "Maclean Zip Hood", "$155", "Bumblebee", "TX Stretch Fleece &middot; two-way zip"),
 47: ("Malbon x Curry Brand", "Fesque Hoodie", "$168", "Yellow", "Heavyweight cotton fleece &middot; lined hood"),
 48: ("Quiet Golf", "Monterey Hoodie", "$148", "Yellow", "Cotton, modal and nylon, milled in Portugal"),
 49: ("Birds of Condor", "Golf Sux Hood", "A$53.95 (~$36)", "Green", "Fleece &middot; flaming Golf Sux embroidery"),
 50: ("Bunker Mentality", "Azalea Organic Cotton Hoodie", "&pound;69 (~$88)", "Green", "Organic cotton fleece &middot; azalea back print"),
 52: ("Radmor", "Higgins 2.0 Hoodie", "$145", "Celtic", "Pima cotton loop terry"),
 54: ("water when dry", "Canopy Zip Hoodie", "$68", "Leaf", "380 GSM garment-dyed cotton &middot; down from $98"),
 55: ("Macade Golf", "Flow Light Knit Hoodie", "$245", "Pine", "Merino-blend knit &middot; low-profile hood"),
 56: ("Apr&egrave;s Golf", "I Will Not Apr&egrave;s-Golf Hoodie", "$98", "Mint", "9.4 oz cotton fleece &middot; chalkboard lines on the back"),
 58: ("Bad Birdie", "Velocity Hoodie", "$77", "Alexandrite", "Stretch performance &middot; raglan sleeves, final sale"),
 59: ("Druids", "Tee-Time Hoodie", "&pound;20 (~$25)", "Green", "Lightweight performance &middot; down from &pound;30"),
 60: ("Eastside Golf", "Core Fleece Hoodie", "$145", "Mineral Green", "Shaved fleece &middot; relaxed oversized fit"),
 62: ("Juniper &amp; James", "Rib Knit Hoodie", "$149", "Double J Hook Blue", "Tencel Lyocell blend &middot; tonal hook print"),
 63: ("Rookline", "Southside Hoodie", "$110", "Vintage Green", "Peruvian French terry"),
 64: ("Juniper &amp; James", "Performance Hoodie", "$129", "Bluebird", "Diamond-textured performance fabric"),
 65: ("Metalwood Studio", "Moto Zip Hooded Sweatshirt", "$170", "Dusty Blue", "Poly-cotton &middot; printed sleeves"),
 69: ("Galvin Green", "Donnie Insulating Hoodie", "$149", "Crystal Blue", "INSULA thermal fabric &middot; S and XXL left"),
 70: ("Golf Wang", "Save The Bees Hoodie", "$120", "Baby Blue", "Heavyweight fleece &middot; bees down both sleeves"),
 72: ("Greyson Clothiers", "Koko Sweater Hoodie", "$320", "Harbor", "Wool and cashmere"),
 74: ("Mantra Golf", "Essential Hoodie", "$64", "Desert Sky", "Performance hoodie &middot; half off"),
 75: ("Olydoe", "Merino Aire Hoodie", "$145", "Windward Blue Heather", "Merino and Tencel over recycled nylon"),
 77: ("Radmor", "Higgins 2.0 Hoodie", "$145", "Sky", "Pima cotton loop terry"),
 78: ("STITCH Golf", "Scout Heathered Hoodie", "$128", "Gulf", "Lightweight performance &middot; banded hem"),
 80: ("Mantra Golf", "Essential Hoodie", "$64", "Cascade", "Performance hoodie"),
 82: ("Eastside Golf", "Sequence Fleece Hoodie", "$73", "Electric Blue", "Shaved fleece &middot; swing sequence across the chest"),
 83: ("Huega House", "Fleece Hoodie", "$110", "Cobalt", "Midweight cotton-blend fleece"),
 84: ("Purple Mountain Observatory", "Polartec Alpha Wool Hoodie", "&pound;220 (~$279)", "Blue", "Polartec Alpha Wool half zip &middot; thumb loops"),
 85: ("Siegelman Stable", "Racing Stable Hoodie", "$248", "Cobalt", "Organic cotton fleece &middot; boxy cropped fit"),
 86: ("Avoda Golf", "Avoda Golf Hoodie", "$49.99", "Purple", "Ring-spun cotton blend &middot; made to order"),
 88: ("Greyson Clothiers", "Koko Sweater Hoodie", "$240", "Dewberry", "Wool and cashmere"),
 89: ("Winslow", "Box Hoodie", "$90", "Blue", "520 GSM French terry &middot; XS and XXL left"),
 91: ("Bunker Mentality", "Sunrise Hoodie", "&pound;69 (~$88)", "Mocha", "Organic cotton blend &middot; sunrise back print"),
 92: ("Gray + Haast", "Off Course Hoodie", "A$59 (~$39)", "Oat", "From the Australian brand&rsquo;s Off Course line"),
 94: ("J.Lindeberg", "Kolton Wool Hoodie", "&euro;240 (~$259)", "Kelp", "Chunky wool-blend knit &middot; two-way zip"),
 95: ("Mantra Golf", "Essential Hoodie", "$64", "Desert Sage", "Performance hoodie"),
 96: ("Palm Golf Co.", "Swing and Smile Hoodie", "$79.99", "Camo", "Soft fleece &middot; back print"),
 97: ("Gray + Haast", "Off Course Hoodie", "A$59 (~$39)", "Deep Forest", "From the Australian brand&rsquo;s Off Course line"),
 98: ("Macade Golf", "TX Course Hoodie", "$150", "Sage", "Structured performance pullover"),
 101: ("Students Golf", "Grantsville Camo Zip Hoodie", "$98", "Camo", "500 GSM cotton French terry &middot; oversized"),
 102: ("Rookline", "Ottoman Rib Cashmere Hoodie", "$335", "Navy", "100% cashmere in an ottoman rib"),
 103: ("Ashworth", "Golfman Cotton Hoodie", "$98", "Navy", "Cotton-rich terry with a little stretch"),
 104: ("Bunker Mentality", "Sunrise Hoodie", "&pound;69 (~$88)", "Navy", "Organic cotton blend &middot; sunrise back print"),
 105: ("Bunker Mentality", "Azalea Organic Cotton Hoodie", "&pound;69 (~$88)", "Navy", "Organic cotton fleece &middot; azalea back print"),
 107: ("Macade Golf", "TX Course Hoodie", "$150", "Navy", "Structured performance pullover"),
 108: ("Malbon Golf", "Divide Hoodie", "$188", "Navy/White", "Lined, colorblocked cotton fleece &middot; art by Makoto Yamaki"),
 109: ("Mantra Golf", "Essential Hoodie", "$78", "Ocean", "Performance hoodie"),
 110: ("Mantra Golf", "Essential Hoodie", "$64", "Fjord Blue", "Performance hoodie"),
 111: ("Devereux Golf", "Lonestar Country Club Hoodie", "$84", "Navy", "Fleece &middot; Texas club graphic"),
 113: ("Devereux Golf", "Grand Canyon Country Club Hoodie", "$84", "Faded Black", "Fleece &middot; Arizona club graphic"),
 115: ("Dual Sport", "RealTree MAX-1 XT Overdye Hoodie", "$94", "Black Overdye", "Cotton-poly &middot; wide boxy fit"),
 116: ("Forden Golf", "Cut Spin Hoodie", "$77", "Black", "14 oz US cotton, made in the USA &middot; oversized"),
 117: ("Juniper &amp; James", "Performance Hoodie", "$129", "Dark Emerald", "Diamond-textured performance fabric"),
 118: ("Metalwood Studio", "Moto Zip Hooded Sweatshirt", "$170", "Tar", "Poly-cotton &middot; printed sleeves"),
 119: ("Metalwood Studio", "Cotton Twill Zip Hoodie", "$328", "Real Bark Camo", "Japanese cotton twill &middot; two-way zip"),
 121: ("Ashworth", "Golfman Cotton Hoodie", "$98", "Black", "Cotton-rich terry with a little stretch"),
 122: ("Mount Tee Golf", "Mountaineering Hoodie", "A$55 (~$36)", "Black", "Brushed cotton jersey &middot; raglan sleeves"),
 123: ("Students Golf", "Alignment Fleece Pullover Hoodie", "$91", "Black", "500 GSM cotton French terry &middot; blurry on purpose"),
 124: ("Students Golf", "Camargo Nylon Hoodie", "$178", "Black", "Nylon shell &middot; mesh lining"),
 125: ("Birds of Condor", "Golf Sux Hood", "A$53.95 (~$36)", "Vintage Black", "Fleece &middot; flaming Golf Sux embroidery"),
 126: ("Dual Sport", "Cloud Performance Hoodie", "$78", "Black", "Nylon-poly stretch &middot; slimmer athletic fit"),
 128: ("Malbon Golf", "Quincey Hanley Sparring Hoodie", "$168", "Black", "French terry &middot; prints front and back"),
 129: ("Merrill Golf", "Target Practice Zip Hoodie", "$150", "Vintage Black", "Heavy French terry &middot; boxy fit"),
 130: ("Radry Golf", "Logo Zip Hoodie", "$70", "Black", "11.8 oz fleece &middot; double YKK zips"),
 131: ("Rookline", "Ottoman Rib Cashmere Hoodie", "$335", "Black", "100% cashmere in an ottoman rib"),
 201: ("No Laying Up x Holderness &amp; Bourne", "Wallace Sweater Hoodie", "$225", "Heathered Vinyard", "Egyptian cotton jacquard knit &middot; ribbed side panels"),
 202: ("No Laying Up x Rhoback", "Hesi Hoodie", "$98", "Heathered Barn Red", "Poly-nylon stretch &middot; modern comfort fit"),
 203: ("Golf Tee Repair", "Classic Solid Sport Hoodie", "$89", "Coral", "Bamboo, cotton and soybean blend"),
 204: ("Druids", "Scramble Hoodie", "&pound;20 (~$25)", "Orange/Black", "Stretch polyester &middot; down from &pound;36"),
 205: ("Axxa Golf", "Staple Hoodie", "A$119 (~$79)", "Sunlight Yellow", "420gsm fleece &middot; slightly oversized"),
 206: ("Axxa Golf", "Staple Hoodie", "A$119 (~$79)", "Royal Blue", "420gsm fleece &middot; slightly oversized"),
 207: ("ANTi Country Club Tokyo", "Plaid Waffle Thermal Zip Hoodie", "&yen;35,200 (~$235)", "Yellow Plaid", "Double-layer cotton waffle &middot; punk graphic on the back"),
 208: ("ANTi Country Club Tokyo", "College Logo Hoodie", "&yen;21,000 (~$140)", "Green", "100% cotton &middot; silk-printed college logo"),
 210: ("Bettinardi x Holderness &amp; Bourne", "Wizard Ellison Hoodie", "$170", "Heathered Pacific Blue", "Honeycomb performance knit &middot; UPF 50+"),
 211: ("Grind City Golf", "Always Loyal Hoodie", "$58", "Coffee", "430gsm heavyweight &middot; oversized, dropped shoulders"),
 212: ("EGLZ Golf", "Range Hoodie", "$64", "Walnut", "10 oz fleece with a cotton face &middot; no drawcord"),
 213: ("Messy Teddy", "Mariner Hoodie", "$138", "Tan", "Four-way stretch &middot; side welt pocket"),
 215: ("Swannies", "Camden Hoodie", "$99", "Maroon", "Swannies&rsquo; core-collection pullover"),
 216: ("Sun Mountain", "Soltra Sun Hoodie", "$125", "Mauve", "Lightweight nylon-spandex knit"),
 217: ("Aim&eacute; Leon Dore", "Unisphere Waffle Lined Full-Zip Hoodie", "$300", "Pine Grove", "530 GSM loopback terry &middot; waffle lining"),
 218: ("Forrester&rsquo;s Outerwear", "Range Hoodie", "$148", "North Sea", "Double-knit fleece with DWR &middot; zip stash pocket"),
 220: ("Pluto Golf", "Evil Twin Hoodie", "$99", "Smooth Grey", "Shibo fleece &middot; embroidered patches, down from $114"),
 221: ("J. Press", "Heavyweight Hoodie", "$145", "Grey", "Heavyweight cotton &middot; made in the USA"),
 222: ("Masterpiece Sports Club", "Performance Tech Hoodie", "$138", "Cream", "Ponte lycra blend &middot; tee holder in the zip pocket"),
 223: ("Fiori Golf", "Tech Hoodie", "$115", "Ecru/Navy", "Lightweight fleece &middot; raglan sleeves"),
 224: ("Criquet", "Quilted Hoodie", "$158", "Olive", "Pima cotton jacquard &middot; made in Peru"),
 227: ("SLOAT", "Organic Cotton Fleece Hoodie", "$245", "Aluminum", "480 gsm organic cotton, made in Portugal"),
 228: ("Maison Par", "Find More Birdies Hoodie", "$60", "Ash", "Cotton-poly &middot; mallards front and back"),
}

# band key: (label, swatch, note)
BANDS = [
 ("white", "White &amp; Cream", "#F1ECDD", "Off white, bone, oatmeal and cream. The hardest hoodies to keep clean and the easiest to wear with everything."),
 ("grey", "Grey", "#A9A9A6", "The default hoodie color, done here in camo, garment-dyed fleece, a Tencel rib knit and made-in-USA heavyweight cotton."),
 ("pink", "Pink", "#E79AA6", "Dusty rose to Nantucket red. Pink looks softer on a heavy hoodie than it does on a polo."),
 ("red", "Red", "#C4262E", "Cranberry, crimson and true red. Wear one loud layer and keep everything else quiet."),
 ("orange", "Orange", "#E8742A", "Safety orange, burnt sienna and coral. The hardest color to find on a golf hoodie."),
 ("yellow", "Yellow", "#ECC94A", "Lemon, butter, bumblebee and a Tokyo plaid."),
 ("green", "Green", "#2F8A4C", "Kelly, leaf, forest and pine. Golf already owns this one."),
 ("teal", "Teal", "#3F8F8A", "Mint to petrol. It sits between green and blue and goes with both."),
 ("light-blue", "Light Blue", "#9CC3E4", "Sky, powder and dusty blue. Most of the performance hoodies landed here."),
 ("royal-blue", "Royal Blue", "#2350C8", "Cobalt and electric blue, in fleece and Polartec wool."),
 ("purple", "Purple", "#7A4AB0", "Lavender cashmere, a purple fleece and a plum sweater knit."),
 ("tan", "Brown &amp; Tan", "#9B7350", "Coffee, walnut, oat, kelp and mocha."),
 ("olive", "Olive &amp; Sage", "#6E7445", "Sage, sun-faded olive and three takes on camo."),
 ("navy", "Navy", "#1F2A4A", "The safest dark hoodie, plus a few with something to say on the back."),
 ("charcoal", "Charcoal", "#3B3B3B", "Faded black, washed camo and tar."),
 ("black", "Black", "#111111", "True black, from a $70 zip to $335 of cashmere."),
]
BMAP = {"cream": "white"}
FX = {"A$": .66, "&pound;": 1.27, "&euro;": 1.08}


def usd(p):
    m = re.search(r"~\$([\d.,]+)", p) or re.search(r"\$([\d.,]+)", p)
    return float(m.group(1).replace(",", ""))


def lum(c):
    return colorsys.rgb_to_hls(*[v / 255 for v in c])[1]


def band_of(n):
    b = K[n]["band"]
    return BMAP.get(b, b)


ORDER = []
for key, *_ in BANDS:
    ns = [n for n in C if band_of(n) == key]
    ns.sort(key=lambda n: -lum(FR[str(n)]["color"]))
    ORDER.append((key, ns))
SEQ = [n for _, ns in ORDER for n in ns]
NUM = {n: i + 1 for i, n in enumerate(SEQ)}
N = len(SEQ)
BRANDS = len({H.unescape(C[n][0]).split(" x ")[0].replace("Malbon Golf", "Malbon") for n in SEQ})
LO = min(SEQ, key=lambda n: usd(C[n][2]))
HI = max(SEQ, key=lambda n: usd(C[n][2]))

TITLE = f"The Hoodie Spectrum: {N} Golf Hoodies, White to Black"
DESC = (f"One simple product, {N} directions: golf hoodies from {BRANDS} independent brands, sorted by color "
        "from white through the rainbow to black.")
H1 = "The Hoodie Spectrum"
BC = "The Hoodie Spectrum"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
OUT = ROOT / f"drops/{SLUG}.html"
HERO_ALT = "A color wheel made of hoodies from this post, bright colors around the outside and neutrals from cream to black inside"

TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>A hoodie is about as simple as golf clothing gets: a body, two sleeves, a hood and a pocket. Give that same brief to @@B@@ independent golf brands and you get @@N@@ different answers. Independent golf has a spectrum, and when you zoom out, the hoodie is a good place to see how wide it runs right now.</p>
    <p><strong>How wide.</strong> One end is a lightweight performance pullover from Druids at about $25. The other is $335 of Rookline cashmere. In between: garment-dyed fleece, Pima loop terry, Japanese cotton twill, Polartec wool, a Tencel rib knit and merino. RealTree camo hangs next to a Makoto Yamaki colorblock and a garment-dyed tie-dye. There&rsquo;s a shark, a ladybug, a flaming Golf Sux and a Texas country club. Same product, taken in every direction.</p>
    <p><strong>Why sort by color.</strong> Lined up white to black, with the rainbow in the middle, the brand names and price tags stop being the point and the range shows. Navy and black are crowded, because nearly everyone makes one. Purple is the thinnest, with three, and orange and yellow aren&rsquo;t far behind. That&rsquo;s where the few brands willing to go bright stand out. If your brand makes a good purple hoodie, we want to see it.</p>
    <p><strong>How it works.</strong> The paint-chip wall below is the index. Every chip is a hoodie, its color sampled from that hoodie&rsquo;s own product photo, not the name on the tag. Tap a chip to land on the hoodie, or tap a band on the color bar to jump to a whole color. A few pieces show up more than once because the brand makes them in more than one good color.</p>
    <p><strong>A glimpse, not a census.</strong> This isn&rsquo;t every hoodie in independent golf. It&rsquo;s a cross-section, checked December 18&ndash;20, 2026, all in stock in at least one adult size. Birds of Condor, Gray + Haast, Mount Tee, Axxa, Parmore, Bunker Mentality, Druids, Purple Mountain Observatory, Matize, J.Lindeberg and ANTi Country Club Tokyo price in their own currencies; we show a US estimate.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">The Details</div>
      <div class="sidebar-detail"><span class="l">Hoodies</span><span>@@N@@</span></div>
      <div class="sidebar-detail"><span class="l">Brands</span><span>@@B@@</span></div>
      <div class="sidebar-detail"><span class="l">Colors</span><span>@@BANDS@@</span></div>
      <div class="sidebar-detail"><span class="l">Range</span><span>@@RANGE@@</span></div>
      <div class="sidebar-detail"><span class="l">Checked</span><span>Dec 18&ndash;20, 2026</span></div>
      <div class="sidebar-detail"><span class="l">Our pick</span><span>Radmor Higgins 2.0, $145</span></div>
      <div class="hashtags">
        <span class="hashtag">#GolfHoodie</span>
        <span class="hashtag">#GolfStyle</span>
        <span class="hashtag">#IndieGolf</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">details</a></div>
  </aside>
</section>
"""
CLOSE = """
<section class="products" style="margin-top:0;padding-top:56px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="how-to-pick">How to Pick a Hoodie Color for Golf</h2>
    <p><strong>Match it to what you already wear below the waist.</strong> Most golf trousers are khaki, grey, navy or black. Cream, olive, light blue and navy hoodies go with all four. Red, orange and yellow look best over grey or navy.</p>
    <p><strong>Go loud in winter.</strong> A bright hoodie is the outer layer for months, so it&rsquo;s the one piece people see. If you only own one colorful golf piece, make it this one.</p>
    <p><strong>Light colors show everything.</strong> Grass, sunscreen and the cart&rsquo;s cupholder all end up on a cream hoodie. Grey and the heathers hide it best.</p>
    <p><strong>Our pick</strong> is Radmor&rsquo;s Higgins 2.0 at $145, in Celtic green or Sky. Pima cotton loop terry, two colors that sit on opposite sides of the spectrum and both look right on a course. For more, see <a href="/drops/the-fall-hoodie-edit-2026">the Fall Hoodie Edit</a>, <a href="/drops/the-all-black-edit-vol-2">the All-Black Edit Vol. 2</a> and <a href="/drops/how-fancy-should-a-golf-bag-be">the golf bag scale</a>.</p>
  </div>
</section>
"""
FAQ = [
 ("What is the best color for a golf hoodie?", "One that goes with the trousers you already own. Cream, olive, light blue and navy hoodies work with khaki, grey, navy and black trousers. Bright colors like red, orange and yellow look best over grey or navy."),
 ("What is the cheapest hoodie in this list?", "Druids' Tee-Time Hoodie at £20 (about $25), down from £30. Avoda Golf's made-to-order hoodies are $49.99 and Grind City Golf's Always Loyal Hoodie is $58."),
 ("What is the most expensive?", "Rookline's Ottoman Rib Cashmere Hoodie at $335, here in navy and black. Metalwood Studio's Japanese cotton twill zip hoodie is $328 and Greyson's wool-and-cashmere Koko Sweater Hoodie is $320."),
 ("Can you wear a hoodie on a golf course?", "At most public and casual courses, yes. Some private clubs with dress codes don't allow them, so check before you go."),
]

CSS = """<style>/*TGI-HOODIE-SPECTRUM*/
.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}
@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}
.hs-bar{display:flex;height:46px;max-width:1100px;margin:0 auto 18px;border:.5px solid #141414}
.hs-bar a{flex:var(--w) 1 0;position:relative;background:var(--c);transition:flex-grow .2s}
.hs-bar a:hover{flex-grow:calc(var(--w) * 2.2)}
.hs-bar a span{position:absolute;left:50%;top:calc(100% + 6px);transform:translateX(-50%);white-space:nowrap;font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;opacity:0;transition:opacity .2s;pointer-events:none}
.hs-bar a:hover span{opacity:.75}
.hs-wall{display:grid;grid-template-columns:repeat(auto-fill,minmax(98px,1fr));gap:10px;max-width:1100px;margin:34px auto 0}
.chip{display:flex;flex-direction:column;background:#F6F3EC;border:.5px solid rgba(20,20,20,.28);box-shadow:0 1px 0 rgba(0,0,0,.06);transition:transform .15s,box-shadow .15s;border-bottom:none}
.chip:hover{transform:translateY(-3px);box-shadow:0 6px 12px -6px rgba(0,0,0,.35)}
.chip i{display:block;aspect-ratio:1/1;background:var(--c);border-bottom:.5px solid rgba(20,20,20,.18)}
.chip b{display:block;font-family:var(--mono);font-weight:500;font-size:8.5px;letter-spacing:.12em;padding:6px 7px 0;color:#141414;opacity:.55}
.chip em{display:block;font-family:var(--serif);font-style:normal;font-size:12.5px;line-height:1.15;padding:2px 7px 0;color:#141414;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.chip small{display:block;font-family:var(--mono);font-size:8.5px;letter-spacing:.06em;text-transform:uppercase;padding:2px 7px 7px;color:#141414;opacity:.6;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.chap{margin-top:56px;scroll-margin-top:70px}.product-card[id^=p-],#the-wall{scroll-margin-top:84px}
.chap-band{background:var(--c);color:var(--fg);padding:42px 0 38px}
.chap-in{max-width:1100px;margin:0 auto;padding:0 32px;display:grid;grid-template-columns:auto 1fr;gap:10px 34px;align-items:end}
.chap-n{font-family:var(--serif);font-size:112px;line-height:.8;letter-spacing:-.04em}
.chap-k{font-family:var(--mono);font-size:10px;letter-spacing:.18em;text-transform:uppercase;opacity:.75;margin-bottom:8px}
.chap h2{font-family:var(--serif);font-weight:600;font-size:clamp(30px,3.4vw,46px);line-height:1.05;margin:0 0 8px;color:inherit}
.chap-note{font-size:16px;line-height:1.55;max-width:620px;margin:0;opacity:.9}
.chap-strip{display:flex;gap:4px;margin-top:16px}.chap-strip a{width:22px;height:22px;background:var(--s);border:.5px solid rgba(127,127,127,.55)}
.chap .products{padding-top:36px;border-top:none}
.shade{display:inline-flex;align-items:center;gap:5px}.shade i{display:inline-block;width:10px;height:10px;border-radius:50%;box-shadow:0 0 0 .5px rgba(0,0,0,.45)}
.product-spec{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin:-2px 0 8px}
.product-card .tgi-no{font-family:var(--mono);font-size:9px;letter-spacing:.14em;opacity:.5;margin-bottom:4px}
.hs-tbl{width:100%;max-width:1000px;margin:0 auto;border-collapse:collapse;font-size:14px}
.hs-tbl th,.hs-tbl td{text-align:left;padding:10px 10px;border-bottom:.5px solid rgba(20,20,20,.25);vertical-align:middle}
.hs-tbl th{font-family:var(--mono);font-weight:400;font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;opacity:.6}
.hs-tbl td:first-child{font-family:var(--serif);font-size:18px}.hs-tbl td:first-child i{display:inline-block;width:14px;height:14px;margin-right:10px;vertical-align:-1px;box-shadow:0 0 0 .5px rgba(0,0,0,.45)}
.hs-pill{position:fixed;left:18px;bottom:18px;z-index:12;display:flex;align-items:center;gap:9px;padding:9px 13px;background:#141414;color:#F4F1EA;font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;opacity:0;transform:translateY(8px);transition:opacity .25s,transform .25s;text-decoration:none}
.hs-pill.on{opacity:1;transform:none}.hs-pill i{width:12px;height:12px;border-radius:50%;box-shadow:0 0 0 1px rgba(244,241,234,.6)}
@media(max-width:820px){.chap-in{grid-template-columns:1fr;padding:0 20px;gap:4px}.chap-n{font-size:72px}.chap-band{padding:32px 0 30px}
.hs-wall{grid-template-columns:repeat(auto-fill,minmax(76px,1fr));gap:7px;padding:0 4px}.chip em{font-size:11px}.hs-bar{height:34px}.hs-tbl{font-size:13px}.hs-tbl .hide-m{display:none}}
</style>
"""
JS = """<script>/*TGI-HS-PILL*/(function(){var p=document.getElementById('hsPill');if(!p||!('IntersectionObserver' in window))return;
var t=p.querySelector('.pt'),d=p.querySelector('i'),cur=null;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){cur=e.target;t.textContent=cur.dataset.name;d.style.background=cur.dataset.c;p.classList.add('on');}
else if(cur===e.target){p.classList.remove('on');cur=null;}});},{rootMargin:'-40% 0px -55% 0px'});
document.querySelectorAll('.chap[data-name]').forEach(function(s){io.observe(s);});})();</script>
"""


def hexc(c):
    return "#%02X%02X%02X" % tuple(c)


def fg_for(sw):
    r, g, b = (int(sw[i:i + 2], 16) for i in (1, 3, 5))
    return "#141414" if (0.299 * r + 0.587 * g + 0.114 * b) > 150 else "#F4F1EA"


def card(n):
    brand, item, price_, shade, spec = C[n]
    fr = FR[str(n)]["frames"]
    col = hexc(FR[str(n)]["color"])
    label = H.unescape(f"{brand} {item} in {shade}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    nav = ""
    if len(fr) > 1:
        dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
        nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
               f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>')
    sizes = H.escape(K[n]["sizes"].replace(" listed", ""))
    return (f'<div class="product-card" id="p-{NUM[n]}" data-frames="{len(fr)}"><div class="product-gallery">'
            f'<div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body"><div class="tgi-no">No. {NUM[n]:03d}</div><div class="product-brand">{brand}</div>'
            f'<div class="product-name">{item} &middot; {price_}</div>'
            f'<div class="product-spec"><span class="shade"><i style="background:{col}"></i>{shade}</span> &middot; {sizes}</div>'
            f'<div class="product-desc">{spec}.</div>'
            f'<a href="{K[n]["url"]}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


def wall():
    bar = "".join(f'<a href="#c-{k}" style="--c:{sw};--w:{len(dict(ORDER)[k])}" aria-label="{H.unescape(lab)}"><span>{lab}</span></a>'
                  for k, lab, sw, _ in BANDS)
    chips = []
    for n in SEQ:
        brand, item, _, shade, _ = C[n]
        chips.append(f'<a class="chip" href="#p-{NUM[n]}" style="--c:{hexc(FR[str(n)]["color"])}" title="{H.escape(H.unescape(brand + " " + item + ", " + shade))}">'
                     f'<i></i><b>TGI {NUM[n]:03d}</b><em>{shade}</em><small>{brand}</small></a>')
    return ('\n<section class="products" style="padding-top:44px">\n  <div class="drop-tag grass">The Wall</div>\n'
            f'  <h2 class="products-hdr" id="the-wall">{N} Hoodies, One Paint-Chip Wall</h2>\n'
            '  <p class="cat-kicker"><strong>Every chip is a hoodie, colored from its own photo</strong>Tap a chip to jump to it, or a band to jump to a color.</p>\n'
            f'  <div class="hs-bar">{bar}</div>\n'
            '  <div class="hs-wall">\n    ' + "\n    ".join(chips) + '\n  </div>\n</section>\n')


def chapter(i, key, lab, sw, note, ns):
    fg = fg_for(sw)
    lo, hi = min(usd(C[n][2]) for n in ns), max(usd(C[n][2]) for n in ns)
    rng = f"${lo:,.0f}&ndash;${hi:,.0f}" if lo != hi else f"${lo:,.0f}"
    strip = "".join(f'<a href="#p-{NUM[n]}" style="--s:{hexc(FR[str(n)]["color"])}" aria-label="No. {NUM[n]:03d}"></a>' for n in ns)
    cards = "\n".join(card(n) for n in ns)
    return (f'\n<div class="chap" id="c-{key}" data-name="{H.unescape(lab)}" data-c="{sw}">\n'
            f'  <div class="chap-band" style="--c:{sw};--fg:{fg}"><div class="chap-in">\n'
            f'    <div class="chap-n">{i:02d}</div>\n'
            f'    <div><div class="chap-k">{len(ns)} hoodies &middot; {rng}</div><h2>{lab}</h2><p class="chap-note">{note}</p>'
            f'<div class="chap-strip">{strip}</div></div>\n'
            f'  </div></div>\n'
            f'  <section class="products">\n    <div class="products-grid" data-n="{len(ns)}">\n{cards}\n    </div>\n  </section>\n</div>\n')


def table():
    rows = []
    for (key, lab, sw, _), (_, ns) in zip(BANDS, ORDER):
        lo, hi = min(usd(C[n][2]) for n in ns), max(usd(C[n][2]) for n in ns)
        ch = min(ns, key=lambda n: usd(C[n][2]))
        rows.append(f'<tr><td><i style="background:{sw}"></i><a href="#c-{key}" style="border-bottom:1px solid currentColor">{lab}</a></td>'
                    f'<td>{len(ns)}</td><td>${lo:,.0f}&ndash;${hi:,.0f}</td><td class="hide-m">{C[ch][0]} {C[ch][1]}</td></tr>')
    return ('\n<section class="products" style="padding-top:64px">\n  <h2 class="products-hdr" id="at-a-glance">The Spectrum at a Glance</h2>\n'
            '  <table class="hs-tbl"><thead><tr><th>Color</th><th>Hoodies</th><th>Price</th><th class="hide-m">Cheapest</th></tr></thead><tbody>\n'
            + "\n".join(rows) + '\n  </tbody></table>\n</section>\n')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>' for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items = [{"@type": "ListItem", "position": NUM[n], "url": K[n]["url"], "name": H.unescape(f"{C[n][0]} {C[n][1]}, {C[n][3]}")} for n in SEQ]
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
    assert set(C) == set(K), set(C) ^ set(K)
    for n in SEQ:
        assert FR.get(str(n)) and all((ROOT / f.lstrip("/")).is_file() for f in FR[str(n)]["frames"]), n
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    rng = f"{C[LO][2]}&ndash;{C[HI][2]}".replace("&pound;20 (~$25)", "~$25")
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Drops &amp; Brands</a><span>/</span>
  {BC}</div>

<header class="drop-header">
  <h1>{H1}</h1>
  <div class="drop-meta">
    <span>The Edit &middot; White to black, rainbow in the middle</span><span class="dot"></span>
    <span>{N} hoodies &middot; prices checked December 18&ndash;20, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{H.escape(HERO_ALT)}" fetchpriority="high" /></div></div>
"""
    lo_txt = f"Druids&rsquo; Tee-Time Hoodie at about $25"
    hi_txt = f"Rookline&rsquo;s $335 cashmere hoodie"
    body += (TAKE.replace("@@N@@", str(N)).replace("@@B@@", str(BRANDS)).replace("@@BANDS@@", str(len(BANDS)))
             .replace("@@RANGE@@", rng).replace("@@LO@@", lo_txt).replace("@@HI@@", hi_txt))
    body += wall()
    for i, ((key, lab, sw, note), (_, ns)) in enumerate(zip(BANDS, ORDER), 1):
        assert ns, key
        body += chapter(i, key, lab, sw, note, ns)
    body += table() + CLOSE + faq_html()
    body += '<a class="hs-pill" id="hsPill" href="#the-wall" aria-label="Back to the paint-chip wall"><i></i><span class="pt"></span><span style="opacity:.55">&uarr; wall</span></a>\n'
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail.replace("</body>", JS + "</body>", 1)
    print(f"  {N} hoodies, {BRANDS} brands, " + ", ".join(f"{k} {len(ns)}" for k, ns in ORDER))
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<script\b.*?</script>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Mackem", "Kalamunda", "Killhope"):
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
    ids = re.findall(r'href="#(p-\d+|c-[\w-]+)"', above)
    have = set(re.findall(r'id="(p-\d+|c-[\w-]+)"', above))
    if set(ids) - have: bad.append("dead anchor " + ", ".join(sorted(set(ids) - have))[:80])
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
