#!/usr/bin/env python3
"""build-bag-spectrum.py — How fancy should a golf bag be? Six levels, 14 December 2026. Cloned from build-ball-marker-spectrum.py.
Lenny: "the golf bag version of this post ... start with basic affordable bags and then work our way to the super expensive stuff,
I want Mackenzie bags in there but just the collabs from Sentinel and Fyfe" -> options v1 (44) -> "I dont love the level 6 options,
and the collab should be more about a last a lifetime. Let's add jones to level 3 or another super nice golf bag brand. Let's not repeat
vessel so many times" -> options v2 (42) -> "let's build it, but make sure all the images are formatted correctly".
Built with every bag on the v2 sheet except the Valigeria Grignola calfskin bag, whose Artemest listing came down (404) before build.
FORMAT: each level gets darker, a six-segment meter, and a cumulative list of what the level adds (same as the ball marker scale).
FACTS: research/bag-spectrum/cands-levels.json (each store read December 14, 2026) plus fresh reads for Jones (Fairway Jockey / ParWest,
Jones's own site is blocked to us), Hudson Sutler, Sun Mountain Legacy (in stock, both colors), Terrida (Artemest) and Sentinel.
Quotes are verbatim from earlier TGI posts that carry their sources. Fyfe prices in GBP, ~1.27.
PHOTOS: research/bag-spectrum/frame.py — every frame 4:5 with the whole bag in it.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "How Fancy Should a Golf Bag Be? Six Levels, $130 to $2,400"
DESC = ("Six levels of golf bag, from a $130 Sunday Golf Loma to a $2,400 handmade Italian leather bag: Jones, Shoal, Shapland, "
        "Seamus, MacKenzie and more.")
H1 = "How Fancy Should a Golf Bag Be? Six Levels, $130 to $2,400"
BC = "The Golf Bag Scale"
SLUG = "how-fancy-should-a-golf-bag-be"
IMG = "/images/bag-spectrum"
DATE = "2026-12-14"
FRN = json.loads((ROOT / "research/bag-spectrum/frames.json").read_text())
SC = "sold out"

# id: (brand, name, price, url, copy, spec)
P = {
 # Level 1
 "b02": ("Sunday Golf", "Loma, Evergreen", "$130", "https://sundaygolf.com/products/the-loma-evergreen-par-3-bag",
         "The bag Sunday Golf started with: a par 3 bag for the half set you actually use, with a stand that folds flat to the body.", "Par 3 bag &middot; stand"),
 "b03": ("Random Golf Club", "Blank Canvas Carry Bag, Washed Navy", "$135", "https://randomgolfclub.com/products/blank-canvas-carry-bag-navy",
         "Waxed canvas with suede trim and no legs at all. The Washed Navy is in stock; the Tan has sold out.", "Waxed canvas &middot; suede trim"),
 "b04": ("Sunday Golf &times; Bob Marley", "Loma, Rasta", "$140", "https://sundaygolf.com/products/loma-bob-marley-black-par-3-bag",
         "The same Loma in black with red, gold and green on the legs. The collab adds ten dollars and a lot of personality.", "Par 3 bag &middot; collab"),
 "b05": ("Sunday Golf", "Loma S-Class, Cream Vegan Leather", "$170", "https://sundaygolf.com/products/the-loma-s-class-cream-vegan-leather",
         "The Loma in cream vegan leather. The first bag on the scale that is trying to look expensive.", "Vegan leather &middot; stand"),
 "b06": ("Sunday Golf", "Loma XL, Matte Black", "$175", "https://sundaygolf.com/products/loma-xl-matte-black-carry-bag",
         "The bigger Loma: room for eight clubs, a double strap and a stand. Also in Midnight Green.", "8 clubs &middot; double strap"),
 "j1": ("Jones Sports Co.", "Original Jones, Black/White", "$185", "https://www.fairwayjockey.com/products/jones-sports-co-original-jones-bag-black-white",
        "The bag that started Jones in 1971: water-resistant nylon, one strap, an unstructured body and three pockets. No legs. Via Fairway Jockey.", "Single strap &middot; since 1971"),
 # Level 2
 "b07": ("VESSEL", "Sunday Carry", "$199", "https://vesselgolf.com/products/sunday-carry",
         "420D polyester with leather accents and a velour-lined pocket, and it still fits a full fourteen. The one VESSEL at this level.", "420D polyester &middot; 14 clubs"),
 "b08": ("Sunday Golf", "El Camino, Heather Gray", "$200", "https://sundaygolf.com/products/el-camino-heather-gray-mid-size-stand-bag",
         "A 3.9 lb stand bag with a 4-way top for up to ten clubs and an insulated pocket. Six colorways.", "3.9 lb &middot; 10 clubs"),
 "b09": ("Sun Mountain", "Eclipse E-2.5 Stand Bag", "$224", "https://www.sunmountain.com/products/eclipse-e-2-5-stand-bag",
         "The default stand bag in a lot of bag rooms. Twelve of sixteen colorways were in stock when we checked.", "Stand bag &middot; 16 colorways"),
 "b11": ("Shoal Golf Co.", "The Shoal Simple Sunday Bag", "$250", "https://shoalgolfco.com/products/the-shoal-simple-sunday-bag",
         "Waxed canvas, 2.65 lbs, no internal rod, an 8-inch top and one divider. The lightest real bag on this list.", "Waxed canvas &middot; 2.65 lb"),
 "b12": ("Sunday Golf", "Ryder, Burnt Orange", "$250", "https://sundaygolf.com/products/ryder-burnt-orange-full-size-stand-bag",
         "Sunday Golf&rsquo;s full-size stand bag: 5-way full-length dividers for fourteen clubs and backpack straps, at 4.9 lbs.", "14 clubs &middot; 4.9 lb"),
 "b15": ("Sun Mountain", "Matchplay Swift Sunday", "$289.99", "https://www.sunmountain.com/products/matchplay-swift-sunday",
         "A single-strap Sunday bag from the stand bag company, in six colors including Sand-Almond and Green Jacket.", "Sunday bag &middot; 6 colors"),
 "j2": ("Jones Sports Co.", "Rover Stand Bag, Dark Green", "$295", "https://www.fairwayjockey.com/products/rover-stand-bag-dark-green",
        "4.2 lbs of F-35 recycled ripstop, a flex bottom, slip-proof legs and full-length dividers. Via Fairway Jockey.", "4.2 lb &middot; recycled ripstop"),
 "b16": ("Sunday Golf", "Big Rig, Burnt Orange", "$300", "https://sundaygolf.com/products/the-big-rig-burnt-orange-cart-bag",
         "The cart bag: a 14-way top, twelve pockets and a seven-can cooler pocket, at 7 lbs. The ceiling for an everyday bag.", "Cart bag &middot; 14-way top"),
 # Level 3
 "j3": ("Jones Sports Co.", "2026 Trouper, Dark Green", "$340", "https://www.fairwayjockey.com/products/trouper-dark-green",
        "Jones&rsquo;s stand bag, rebuilt for 2026 with a reinforced stand and new zippers. About 5 lbs, a 5-way top and an insulated drink pocket. $340 at Fairway Jockey and ParWest.", "About 5 lb &middot; 5-way top"),
 "j4": ("Jones Sports Co.", "2026 Trouper, Moon Gray", "$340", "https://www.fairwayjockey.com/products/trouper-moon-gray",
        "The same bag in the lighter colorway. ParWest lists Olive Night, Navy, Black, Bone and Cedar at $340, and Ecru at $395.", "About 5 lb &middot; 8 colorways"),
 "b18": ("Malbon Golf", "Malbon Walking Bag", "$368", "https://malbongolf.com/products/malbon-walking-bag-black",
         "Nylon ripstop, a big script logo and a hood cover in the box. 5.95 lbs, in black or white.", "Ripstop &middot; 5.95 lb"),
 "b20": ("STITCH Golf", "SL2 Gen 2", "$398", "https://www.stitchgolf.com/products/sl2-gen-2",
         "STITCH&rsquo;s own touring fabric, which it says looks and feels like leather, with YKK zippers. 5.5 lbs, seven colors.", "Touring fabric &middot; 5.5 lb"),
 "h1": ("Hudson Sutler", "Hudson Looper 2.0, Hunter Green", "$399", "https://www.hudsonsutler.com/products/hudson-looper-bag",
        "4.2 lbs of coated ballistic nylon, carbon fiber legs, a center ball pocket and brass YKK sliders. Monogram it on the valuables pocket.", "Ballistic nylon &middot; 4.2 lb"),
 "b21": ("VESSEL", "Lux Stand", "$399", "https://vesselgolf.com/products/lux-stand",
         "VESSEL calls it its most opulent lightweight stand bag: tour-grade materials with leather accents, in Crosshatch Black.", "Leather accents &middot; stand"),
 "b22": ("Eastside Golf", "Eastside Golf Stand Bag", "$425", "https://eastsidegolf.com/products/ec1380101-000-black-eastside-golf-stand-bag",
         "Black with the Eastside golfer on the pocket. Also in white.", "Stand bag &middot; 2 colors"),
 "b23": ("Malbon Golf", "Malbon Cart Bag", "$448", "https://malbongolf.com/products/malbon-cart-bag-black",
         "Textured PU leather all over, a mesh lining and a hood cover. In black or Forest.", "PU leather &middot; cart"),
 "b24": ("Shoal Golf Co.", "The Shoal Standard Bag", "$450", "https://shoalgolfco.com/products/preorder-for-december-15-ship-date-shoal-standard-black-golf-bag",
         "16 oz. waxed canvas with leather accents, a 4-way divider and a low-profile stand, 6.4 lbs. Black, Salmon, Sage, Navy and Teal in stock.", "16 oz waxed canvas &middot; 6.4 lb"),
 "b25": ("Shoal Golf Co.", "The Shoal Reserve Bag", "$450 &middot; " + SC, "https://shoalgolfco.com/products/the-shoal-reserve-bag-preorder-navy-december-15-ship-date",
         "The Standard with carbon fiber legs and a leather-trimmed single strap. The navy run has sold out.", "Waxed canvas &middot; carbon legs"),
 "b27": ("Malbon Golf", "Artigianale Stand Bag, Cypress Green", "$498", "https://malbongolf.com/products/artigianale-stand-bag-cypress-green",
         "Malbon&rsquo;s dressiest bag: PU leather in Cypress Green and cream, with a rain cover.", "PU leather &middot; stand"),
 # Level 4
 "b29": ("Shapland Bags", "Sunday 4.0", "$475 &middot; " + SC, "https://www.shaplandbags.com/products/custom-sunday-4-0",
         "The lightest Shapland, 4 lbs 3 oz, in waterproof canvas with carbon legs wrapped in hickory. Sold out in minutes on December 14; next run May 2027.", "Canvas + hickory &middot; 4 lb 3 oz"),
 "b30": ("Shapland Bags", "Rye 4.0", "$535 &middot; " + SC, "https://www.shaplandbags.com/products/custom-rye-4-0",
         "The flagship, named for Rye Golf Club. Waterproof, UV-resistant canvas, hickory-wrapped legs, eleven colors. Next batch late February 2027.", "Canvas + hickory &middot; 5 lb 7 oz"),
 "b31": ("Shapland Bags", "Kantle 4.0", "$535 &middot; " + SC, "https://www.shaplandbags.com/products/custom-kantle-4-0",
         "Same build as the Rye, ten colors. Sold out on the December 14 release; next run late February 2027.", "Canvas + hickory &middot; 5 lb 7 oz"),
 "b32": ("Shapland Bags", "Caddy 2.0", "$535 &middot; " + SC, "https://www.shaplandbags.com/products/custom-caddy-2-0",
         "The minimal one, with a dual adjustable strap, in Navy, Rosemary or Granite. Next batch early spring 2027.", "Carbon legs &middot; 5 lb 3 oz"),
 "b40": ("Seamus Golf", "Navy Harris Tweed Sunday Bag", "$995", "https://www.seamusgolf.com/products/navy-harris-tweed-sunday-bag-copy",
         "Harris Tweed on Seamus&rsquo;s Fescue Project Sunday bag, with a shearling strap lined in suede. 3 lbs.", "Harris Tweed &middot; shearling"),
 "b39": ("Seamus Golf", "Pendleton Land of the Buffalo Wool Sunday Bag", "$995", "https://www.seamusgolf.com/products/pendleton-land-of-the-buffalo-wool-sunday-bag",
         "Pendleton virgin wool woven in its Pacific Northwest mills, on the same Sunday bag and shearling strap.", "Pendleton wool &middot; 3 lb"),
 # Level 5
 "b34": ("Sentinel &times; MacKenzie", "X50 Walker, Stealth Gray", "$810", "https://www.sentinelgolf.us/shop/p/ultracomp-walker-mf43f-9nnps-8y9n3",
         "X-Pac: a 500D Cordura face bonded to polyester mesh, made in the USA, with full-grain leather trim and stainless hardware. 3 lbs. Made to order, 8 to 10 weeks.", "X-Pac &middot; 3 lb &middot; to order"),
 "b35": ("Fyfe Golf &times; MacKenzie", "23rd Edition", "&pound;650 (~$826) &middot; " + SC, "https://www.fyfegolf.com/products/mackenzie-golf-bag-x-fyfe-23rd-edtion",
         "Midnight black waxed canvas, a tan leather grab loop, a cream suede strap and a tartan-lined pocket. Numbered, and gone on release.", "Waxed canvas &middot; numbered"),
 "b36": ("Sentinel &times; MacKenzie", "Basecamp Walker, Black Dyneema", "$890", "https://www.sentinelgolf.us/shop/p/ultracomp-walker-mf43f-9nnps-8y9n3-rsxwj",
         "Dyneema composite with full-grain leather trim and stainless hardware; Sentinel lists the Navy at 2 lbs. Eight versions in Dyneema, Aramid or ULTRA.", "Dyneema &middot; to order"),
 "b37": ("Sentinel &times; MacKenzie", "Ultracomp Walker 2.0, Black", "$890", "https://www.sentinelgolf.us/shop/p/ultracomp-walker-mf43f",
         "ULTRAcomp, a Cordura-faced laminate made in the USA, with a leather interior pocket. Coyote, Black or Olive.", "ULTRAcomp &middot; 3 lb"),
 "b38": ("Fyfe Golf &times; MacKenzie", "24th Edition", "&pound;850 (~$1,080) &middot; " + SC, "https://www.fyfegolf.com/products/mackenzie-golf-bag-x-fyfe-24th-edition",
         "Green leather with mahogany trims and a pocket lined in Harris Tweed. Published October 29 and already sold out.", "Leather &middot; Harris Tweed lining"),
 "b43": ("Miura &times; Sentinel &times; MacKenzie", "Walker Bag", "$1,360", "https://www.miuragolf.com/products/miura-x-sentinel-mackenzie-walker-bag-2026",
         "1680D Cordura ballistic nylon woven in Japan on the MacKenzie Walker pattern. Coyote, Olive or Black, sold by Miura.", "1680D Cordura &middot; limited"),
 "b44": ("Sentinel &times; MacKenzie", "S&oslash;rensen Walker, Dark Nubuck", "$1,750", "https://www.sentinelgolf.us/shop/p/ultracomp-walker-mf43f-9nnps-8y9n3-aj82l",
         "Nubuck from S&oslash;rensen, a Danish family tannery, with full-grain trim and a waterproof YKK zipper. The top of Sentinel&rsquo;s range.", "Nubuck &middot; 4 lb &middot; to order"),
 # Level 6
 "s1": ("Sun Mountain", "Legacy Leather Stand Bag", "$1,199.99", "https://www.sunmountain.com/products/legacy-leather-stand-bag",
        "All full-grain leather: a 4-way top, eight pockets including a velour-lined valuables pocket, and a matching rain hood. Brandy or Black, both in stock.", "Full-grain leather &middot; 7.2 lb"),
 "t1": ("Terrida", "Imperiale Brown &amp; Blue Leather Golf Bag", "$2,400", "https://artemest.com/products/imperiale-brown-blue-leather-golf-bag",
        "Water-resistant brown leather with blue leather details, made by hand in Italy in four to five weeks. Your initials go on the front pocket. Sold through Artemest.", "Leather &middot; made to order"),
 "t2": ("Terrida", "Blue &amp; Red Leather Golf Bag", "$2,400", "https://artemest.com/products/blue-and-red-leather-golf-bag",
        "Waterproof leather in navy, red and white, four zip pockets and a lined interior. Also handmade in Italy in four to five weeks.", "Leather &middot; made to order"),
}

# n, slug, level name, maker line, colors (bg, fg, accent), adds, price, kicker, quote, ids
LEVELS = [
 (1, "the-carry", "The Carry", "Sunday Golf &middot; Random Golf Club &middot; Jones", ("#F4F1EA", "#141414", "#2D4A2B"),
  ["One strap", "A half set", "A few pockets"], "$130&ndash;$185",
  "Ronan Galvin built the first Sunday Golf bag after watching players at a nine-hole par 3 in San Diego carry fourteen clubs to use five. That is the whole idea at this level: a strap, a few pockets and room for the clubs you actually hit. Jones has made the Original this way since 1971.",
  ("I saw player after player lug around their full set when you really only use four or five clubs to play the course.", "Ronan Galvin, Sunday Golf co-founder, 2022"),
  ["b02", "b03", "b04", "b05", "b06", "j1"]),
 (2, "the-everyday-bag", "The Everyday Bag", "VESSEL &middot; Sunday Golf &middot; Sun Mountain &middot; Shoal &middot; Jones", ("#E9E2D3", "#141414", "#2D4A2B"),
  ["Full 14-club top", "Double straps", "Cooler pocket"], "$199&ndash;$300",
  "Where most golfers live: a stand bag with full-length dividers, backpack straps and an insulated pocket. Sunday Golf&rsquo;s Ryder holds fourteen clubs at 4.9 lbs, and Jones&rsquo;s Rover weighs 4.2. Shoal&rsquo;s Simple Sunday is the outlier, 2.65 lbs of waxed canvas with no frame at all.",
  ("We didn&rsquo;t want the bags to be a billboard. The logo is small and the quality of the product is what speaks.", "Chris Carnahan, Jones Sports Co."),
  ["b07", "b08", "b09", "b11", "b12", "b15", "j2", "b16"]),
 (3, "the-design-bag", "The Design Bag", "Jones &middot; Hudson Sutler &middot; Shoal &middot; Malbon &middot; STITCH", ("#D3C9B3", "#141414", "#2D4A2B"),
  ["Better fabric", "Leather trim", "A point of view"], "$340&ndash;$498",
  "Same job, more taste. Jones rebuilt the Trouper for 2026 with a stronger stand and new zippers. Hudson Sutler makes the Looper in coated ballistic nylon with brass sliders. Shoal uses 16 oz. waxed canvas that creases as it ages. Malbon goes the other way, all PU leather and a big script logo.",
  ("We build our bags with everything you need and nothing you don&rsquo;t.", "Hudson Sutler"),
  ["j3", "j4", "b18", "b20", "h1", "b21", "b22", "b23", "b24", "b25", "b27"]),
 (4, "the-craft-bag", "The Craft Bag", "Shapland &middot; Seamus Golf, Beaverton, Oregon", ("#3B4A3A", "#EFE8D8", "#D8C79A"),
  ["Small runs", "Hickory-wrapped legs", "Mill fabrics &amp; shearling"], "$475&ndash;$995",
  "Smaller makers and smaller runs. Shapland names its bags after Harry Colt&rsquo;s courses and wraps the carbon legs in hickory; every 4.0 bag sold out on the December 14 release, with the next runs due from late February. Seamus cuts and sews in Beaverton, Oregon, in Harris Tweed and Pendleton wool, with a shearling strap.",
  ("Each evolution has been the result of meeting an artisan, maker, or designer that we are inspired to work with.", "Akbar Chisti, Seamus Golf co-founder"),
  ["b29", "b30", "b31", "b32", "b40", "b39"]),
 (5, "the-lifetime-bag", "The Lifetime Bag", "MacKenzie, with Sentinel and Fyfe", ("#232B25", "#EDE6D6", "#D9B06A"),
  ["Handmade to order", "Full-grain leather", "Stainless hardware", "A 1985 pattern"], "$810&ndash;$1,750",
  "The bag you buy once. Every bag at this level is a MacKenzie Walker, and MacKenzie says today&rsquo;s Walker is nearly indistinguishable from the first one it made in 1985. Sentinel builds its versions to order in the USA, in X-Pac, Dyneema, Cordura or Danish nubuck, and they ship in 8 to 10 weeks. Fyfe&rsquo;s numbered editions sell out on release. MacKenzie doesn&rsquo;t publish a lifetime warranty that we could find; the case for these is how they are made.",
  ("The MacKenzie mantra has always been simple, beautiful, useful.", "Todd Rohrer, who revived MacKenzie in 2006"),
  ["b34", "b35", "b36", "b37", "b38", "b43", "b44"]),
 (6, "the-heirloom", "The Heirloom", "Sun Mountain &middot; Terrida, Italy", ("#101310", "#F1EADB", "#C9A44C"),
  ["All leather", "Made by hand in Italy", "Your initials"], "$1,199.99&ndash;$2,400",
  "At the top, a golf bag starts to look like luggage. Sun Mountain&rsquo;s Legacy is full-grain leather from top to base, with a matching rain hood, at 7.2 lbs. Terrida makes its bags by hand in Italy in four to five weeks, sells them through Artemest, and will embroider your initials on the front pocket.",
  ("Built to carry a Legacy.", "Sun Mountain, on the Legacy Collection"),
  ["s1", "t1", "t2"]),
]
N = sum(len(l[9]) for l in LEVELS)
MATERIALS = {1: "Nylon, waxed canvas, vegan leather", 2: "Polyester, ripstop, waxed canvas", 3: "Ballistic nylon, waxed canvas, PU leather",
             4: "Canvas, hickory, tweed, wool", 5: "X-Pac, Dyneema, Cordura, nubuck", 6: "Full-grain leather"}
MADE = {1: "Built to be light", 2: "Built for the full set", 3: "Designed to be seen", 4: "Small runs, sewn in Oregon",
        5: "By hand, to order", 6: "By hand, some in Italy"}

TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>A golf bag has one job: carry the clubs from the car to the 18th green. A $130 Sunday Golf Loma does that. So does a $2,400 Italian leather bag. Everything in between is a choice about weight, materials and how long you want the thing to last.</p>
    <p><strong>How this works.</strong> Six levels, cheapest to most expensive. Each level adds something: a full 14-club top, better fabric, small-batch craft, a bag built by hand to order, full leather. The page gets darker as the bags get more serious, and the meter shows how far up the scale you are.</p>
    <p><strong>What we were looking for.</strong> Not the most expensive bag, the right amount of bag. Level 5 is where we think a bag stops being something you replace. Every MacKenzie here comes through a collaboration, with Sentinel or Fyfe.</p>
    <p><strong>What is in here.</strong> @@N@@ bags, checked on December 14, 2026 on each maker&rsquo;s store or an authorized retailer (Jones&rsquo;s own store is not reachable for us, so Jones prices come from Fairway Jockey and ParWest). Fyfe prices are in pounds with a US estimate. Shapland and the Fyfe editions were sold out; they stay in because they are the bags to get on the list for.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">The Details</div>
      <div class="sidebar-detail"><span class="l">Levels</span><span>6</span></div>
      <div class="sidebar-detail"><span class="l">Bags</span><span>@@N@@</span></div>
      <div class="sidebar-detail"><span class="l">Brands</span><span>17</span></div>
      <div class="sidebar-detail"><span class="l">Range</span><span>$130&ndash;$2,400</span></div>
      <div class="sidebar-detail"><span class="l">Our pick</span><span>Jones 2026 Trouper, $340</span></div>
      <div class="hashtags">
        <span class="hashtag">#GolfBags</span>
        <span class="hashtag">#CarryBag</span>
        <span class="hashtag">#WalkTheCourse</span>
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
    <h2 class="products-hdr" id="how-fancy">So, How Fancy Should It Be?</h2>
    <p><strong>Lighter beats fancier.</strong> If you walk, the number that matters most is weight. Shoal&rsquo;s Simple Sunday is 2.65 lbs, Sentinel&rsquo;s Navy Dyneema Basecamp 2, and the leather Sun Mountain 7.2. A bag that is too heavy to carry ends up on a cart, and then it is a different bag.</p>
    <p><strong>The jump that matters is materials.</strong> Between Level 2 and Level 3, bags go from printed polyester to waxed canvas, ballistic nylon and leather trim, the kind of fabric that wears in instead of wearing out. That is why our pick is the 2026 Jones Trouper: about five pounds, a stand that Jones rebuilt this year, from a company that has kept the same idea since 1971, for $340.</p>
    <p><strong>Past that, buy it once.</strong> Levels 5 and 6 cost more than most drivers. A MacKenzie Walker from Sentinel or Fyfe, or a handmade leather bag from Italy, is something you keep, repair and hand down. If you are going to spend that much, spend it on the bag you will still be carrying in twenty years.</p>
    <p>For more, see <a href="/drops/upgrading-your-golf-bag">Upgrading Your Golf Bag</a>, <a href="/drops/fyfe-x-mackenzie-every-edition">every Fyfe &times; MacKenzie edition</a>, our <a href="/drops/brand-to-know-sentinel-golf">Sentinel Golf profile</a>, <a href="/drops/brand-revisited-jones-sports-co">Jones Sports Co.</a> and <a href="/drops/how-intricate-should-a-golf-ball-marker-be">the ball marker scale</a>.</p>
  </div>
</section>
"""
FAQ = [
 ("How much should a golf bag cost?", "Most of the bags in this post that carry a full set on foot cost between $200 and $450. Below that are par 3 and Sunday bags for a half set; above it are small-batch and handmade bags from about $475 to $2,400. Prices were checked on December 14, 2026."),
 ("What is the most expensive golf bag in this post?", "Terrida's handmade Italian leather bags at $2,400 each, sold through Artemest. The most expensive MacKenzie collaboration is Sentinel's Sørensen Walker in Danish nubuck at $1,750."),
 ("What is a Sunday bag?", "A light carry bag with a single strap and little or no structure, built for a half set of clubs. Jones has made the Original in this style since 1971, and Seamus, Sun Mountain and Shoal all make versions in this post."),
]
HERO_ALT = "Three golf bags, cheapest to most expensive: a Random Golf Club canvas carry bag against a tree, a Shapland stand bag on a fairway and a Terrida leather bag on the grass"

OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
CSS = """<style>/*TGI-BM-SCALE*/
.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}
@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}
.scale-row{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;margin-top:6px}
.scale-row a{display:block}.scale-row img{width:100%;aspect-ratio:4/5;object-fit:cover;border:.5px solid var(--ink);transition:transform .2s}.scale-row a:hover img{transform:translateY(-3px)}
.scale-row .sn{display:block;font-family:var(--serif);font-size:30px;line-height:1;margin-top:12px}.scale-row .st{display:block;font-family:var(--serif);font-style:italic;font-size:16px;margin-top:4px}.scale-row .sp{display:block;font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin-top:4px}
.lvl{background:var(--bg);color:var(--fg);padding:72px 0 64px;margin-top:56px}
.lvl+.lvl{margin-top:0}
.lvl .products{border-top:none;padding-top:0}
.lvl-head{max-width:1100px;margin:0 auto 36px;padding:0 32px;display:grid;grid-template-columns:170px 1fr;gap:36px;align-items:start}
.lvl-num{font-family:var(--serif);font-size:128px;line-height:.82;letter-spacing:-.04em}
.lvl-k{font-family:var(--mono);font-size:10px;letter-spacing:.18em;text-transform:uppercase;opacity:.65;margin-bottom:10px}
.lvl h2{font-family:var(--serif);font-weight:600;font-size:clamp(28px,3vw,40px);line-height:1.1;margin:0 0 6px}
.lvl-maker{font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--ac);margin-bottom:18px}
.meter{display:flex;gap:5px;margin:0 0 18px;max-width:420px}.meter i{flex:1;height:9px;border:1px solid currentColor;opacity:.3}.meter i.on{background:var(--ac);border-color:var(--ac);opacity:1}
.meter-l{font-family:var(--mono);font-size:9px;letter-spacing:.16em;text-transform:uppercase;opacity:.6;margin-bottom:6px}
.adds{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 20px}.adds span{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;padding:5px 9px;border:.5px solid currentColor;opacity:.42}
.adds span.new{opacity:1;background:var(--ac);border-color:var(--ac);color:var(--bg)}.adds span.new:before{content:"+ "}
.lvl-body p{font-size:16px;line-height:1.7;max-width:720px}
.lvl-q{font-family:var(--serif);font-style:italic;font-size:21px;line-height:1.4;margin:22px 0 0;padding-left:18px;border-left:2px solid var(--ac);max-width:680px}
.lvl-q small{display:block;font-family:var(--mono);font-style:normal;font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;opacity:.6;margin-top:8px}
.lvl-spec{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;max-width:720px;margin-top:24px;border:.5px solid currentColor}
.lvl-spec div{padding:12px 14px}.lvl-spec div+div{border-left:.5px solid currentColor}.lvl-spec b{display:block;font-family:var(--mono);font-weight:400;font-size:9px;letter-spacing:.16em;text-transform:uppercase;opacity:.6;margin-bottom:4px}
.lvl.dark .product-card{background:#F1ECE1;color:#141414;border-color:rgba(0,0,0,.25)}
.lvl.dark .product-card:hover{box-shadow:0 6px 0 -2px var(--ac)}
.lvl .product-spec{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;opacity:.55;margin:-2px 0 8px}
.lvl .product-card.so .product-gallery{filter:grayscale(.35)}.so-tag{display:inline-block;font-family:var(--mono);font-size:9px;letter-spacing:.14em;text-transform:uppercase;background:#141414;color:#F4F1EA;padding:3px 7px;margin-bottom:6px}
.scale-tbl{width:100%;max-width:1000px;margin:0 auto;border-collapse:collapse;font-size:14px}
.scale-tbl th,.scale-tbl td{text-align:left;padding:11px 10px;border-bottom:.5px solid rgba(20,20,20,.25);vertical-align:top}
.scale-tbl th{font-family:var(--mono);font-weight:400;font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;opacity:.6}
.scale-tbl td:first-child{font-family:var(--serif);font-size:22px;width:44px}
.lvl-pill{position:fixed;left:18px;bottom:18px;z-index:12;display:flex;align-items:center;gap:10px;padding:9px 12px;background:#141414;color:#F4F1EA;font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;opacity:0;transform:translateY(8px);transition:opacity .25s,transform .25s;pointer-events:none}
.lvl-pill.on{opacity:1;transform:none}.lvl-pill .pm{display:flex;gap:3px}.lvl-pill .pm i{width:12px;height:6px;border:1px solid #F4F1EA;opacity:.45}.lvl-pill .pm i.on{background:#C9A44C;border-color:#C9A44C;opacity:1}
@media(max-width:820px){.lvl-head{grid-template-columns:1fr;gap:6px;padding:0 20px}.lvl-num{font-size:84px}.lvl{padding:52px 0 44px}
.scale-row{grid-template-columns:repeat(3,1fr);gap:12px 10px}
.lvl-spec{grid-template-columns:1fr}.lvl-spec div+div{border-left:none;border-top:.5px solid currentColor}.scale-tbl{font-size:13px}.scale-tbl .hide-m{display:none}}
</style>
"""
JS = """<script>/*TGI-BM-PILL*/(function(){var p=document.getElementById('lvlPill');if(!p||!('IntersectionObserver' in window))return;
var t=p.querySelector('.pt'),m=p.querySelectorAll('.pm i'),cur=null;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){cur=e.target;var n=+cur.dataset.level;
t.textContent='Level '+n+' of 6 \\u00b7 '+cur.dataset.name;for(var i=0;i<m.length;i++)m[i].className=i<n?'on':'';p.classList.add('on');}
else if(cur===e.target){p.classList.remove('on');cur=null;}});},{rootMargin:'-45% 0px -45% 0px'});
document.querySelectorAll('.lvl[data-level]').forEach(function(s){io.observe(s);});})();</script>
"""


def card(k, idx):
    brand, item, price_, url, copy, spec = P[k]
    fr = FRN[k]
    so = "sold out" in price_
    label = H.unescape(f"{brand} {item}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} golf bag &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    nav = ""
    if len(fr) > 1:
        dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
        nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
               f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>')
    tag = '<div class="so-tag">Sold out</div>' if so else ""
    link = "See it &#8599;" if so else "Shop &#8599;"
    return (f'<div class="product-card{" so" if so else ""}" id="p-{idx}" data-frames="{len(fr)}"><div class="product-gallery">'
            f'<div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body">{tag}<div class="product-brand">{brand}</div>'
            f'<div class="product-name">{item} &middot; {price_}</div>'
            f'<div class="product-spec">{spec}</div>'
            f'<div class="product-desc">{copy}</div>'
            f'<a href="{url}" target="_blank" rel="noopener" class="product-link">{link}</a></div></div>')


SHORT, EMPTY = ", when you can get one", ""


SCALE_ALT = [
 "Golfers walking a fairway with Sunday Golf Loma XL carry bags",
 "A golfer carrying a Sunday Golf El Camino stand bag across the grass",
 "A Hudson Sutler Looper bag in hunter green on a cliff above the ocean",
 "A golfer walking a fairway with a Seamus Harris Tweed Sunday bag under his arm",
 "The Fyfe x MacKenzie 23rd Edition bag standing in a wooden locker",
 "A golfer on the course beside a Sun Mountain Legacy leather stand bag",
]


def scale_row():
    tiles = []
    for (n, slug, name, maker, _c, adds, price, *_), alt in zip(LEVELS, SCALE_ALT):
        mk = H.unescape(maker).split(" · ")[0]
        tiles.append(f'  <a href="#{slug}"><img src="{IMG}/scale-{n}.jpg" alt="{H.escape(alt)}" loading="lazy" />'
                     f'<span class="sn">{n:02d}</span><span class="st">{name}</span>'
                     f'<span class="sp">{H.escape(mk)} &middot; {price.replace(SHORT, EMPTY)}</span></a>')
    return ('\n<section class="products" style="padding-top:40px">\n  <div class="drop-tag grass">The Scale</div>\n'
            '  <h2 class="products-hdr" id="the-scale">Six Levels, Cheapest to Most Expensive</h2>\n'
            '  <p class="cat-kicker"><strong>One from each level, out on the course</strong>Tap a photo to jump to its level.</p>\n'
            '  <div class="scale-row">\n' + "\n".join(tiles) + '\n  </div>\n</section>\n')


def level(L, n0, seen):
    n, slug, name, maker, (bg, fg, ac), adds, price, kicker, (q, qby), ids = L
    dark = n >= 4
    meter = "".join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(6))
    chips = "".join(f'<span>{a}</span>' for a in seen) + "".join(f'<span class="new">{a}</span>' for a in adds)
    seen.extend(adds)
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    lo, made = MATERIALS[n], MADE[n]
    return (f'\n<div class="lvl{" dark" if dark else ""}" id="{slug}" data-level="{n}" data-name="{name}" style="--bg:{bg};--fg:{fg};--ac:{ac}">\n'
            f'  <div class="lvl-head"><div class="lvl-num">{n:02d}</div><div class="lvl-body">\n'
            f'    <div class="lvl-k">Level {n} of 6 &middot; {len(ids)} bags</div>\n'
            f'    <h2>{name}</h2><div class="lvl-maker">{maker}</div>\n'
            f'    <div class="meter-l">Complexity</div><div class="meter" aria-label="Complexity {n} of 6">{meter}</div>\n'
            f'    <div class="meter-l">What this level adds</div><div class="adds">{chips}</div>\n'
            f'    <p>{kicker}</p>\n'
            f'    <div class="lvl-spec"><div><b>Price</b>{price}</div><div><b>Materials</b>{lo}</div><div><b>Made</b>{made}</div></div>\n'
            f'    <p class="lvl-q">&ldquo;{q}&rdquo;<small>&mdash; {qby}</small></p>\n'
            f'  </div></div>\n'
            f'  <section class="products">\n    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n  </section>\n</div>\n'), n0 + len(ids)


def table():
    rows = []
    for n, slug, name, maker, _c, adds, price, *_ in LEVELS:
        mk = H.unescape(maker).split(" · ")[0]
        rows.append(f'<tr><td>{n}</td><td><a href="#{slug}" style="border-bottom:1px solid currentColor">{name}</a></td><td>{H.escape(mk)}</td>'
                    f'<td>{price}</td><td class="hide-m">{", ".join(a for a in adds)}</td></tr>')
    return ('\n<section class="products" style="padding-top:56px">\n  <h2 class="products-hdr" id="at-a-glance">The Scale at a Glance</h2>\n'
            '  <table class="scale-tbl"><thead><tr><th>#</th><th>Level</th><th>Maker</th><th>Price</th><th class="hide-m">What it adds</th></tr></thead><tbody>\n'
            + "\n".join(rows) + '\n  </tbody></table>\n</section>\n')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>' for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for L in LEVELS:
        for h in L[9]:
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


def main(apply_):
    ids = [k for L in LEVELS for k in L[9]]
    assert len(ids) == N == len(set(ids)) and set(ids) == set(P), (len(ids), set(P) ^ set(ids))
    for k in ids:
        assert FRN.get(k) and all((ROOT / f.lstrip("/")).is_file() for f in FRN[k]), k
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
    <span>The Kit &middot; Six levels, cheapest to most expensive</span><span class="dot"></span>
    <span>{N} bags &middot; prices checked December 14, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{H.escape(HERO_ALT)}" fetchpriority="high" /></div></div>
"""
    body += TAKE.replace("@@N@@", str(N))
    body += scale_row()
    n, seen = 1, []
    for L in LEVELS:
        o, n = level(L, n, seen); body += o
    body += table() + CLOSE + faq_html()
    body += '<div class="lvl-pill" id="lvlPill" aria-hidden="true"><span class="pm"><i></i><i></i><i></i><i></i><i></i><i></i></span><span class="pt"></span></div>\n'
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail.replace("</body>", JS + "</body>", 1)
    print(f"  {n-1} cards")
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
    txt = txt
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
