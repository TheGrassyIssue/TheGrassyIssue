#!/usr/bin/env python3
"""build-walker-revisit.py — Brand Revisited: Walker Golf Things. 28 November 2026. Cloned from build-casualist-revisit.py.
Lenny: "do a brand revisited post for walker golf, follow the template closely" -> options sheet (40) -> "let's build it" (no picks named: every in-stock men's piece, colors merged).
FACTS: research/walker-revisit/research.json (walkergolfthings.com /en-us products.json + product pages, journal; founder quotes from 2022 and 2025 interviews, outlet not named).
Prices: US store, Black Friday prices shown with full price struck (as in the Casualist revisit). No FAQ. Never "worth".
Avoided images: public figures (Osaka/Mizuno, adidas yacht, Liam Wall, Nullarbor), the annotated cargo-short PNGs.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "Walker Golf Things Revisited: Gold Label, G'Day With Shortees and the Kooka in Cream"
DESC = ("Back to Walker Golf Things: a new Gold Label drop, a second capsule with Shortees, the Dancing Kooka covers in cream, "
        "how the Gold Coast label has grown since 2022, 38 picks with US prices and a look back at what has sold out.")
H1 = "Brand Revisited: Walker Golf Things"
BC = "Brand Revisited: Walker Golf Things"
SLUG = "brand-revisited-walker-golf-things"
IMG = "/images/walker-revisit"
SHOP = "https://www.walkergolfthings.com/en-us/products/"
W = "Walker Golf Things"
WS = "Walker &times; Shortees"
S_ = '<s style="opacity:.5">'
def pr(now, was=None):
    return f"${now} {S_}${was}</s>" if was else f"${now}"
P = {
 # Gold Label, Summer Drop 4 (Oct 21)
 "k2": (W, "Dip Dye Polo, Forest/Gold", pr(77, 110), "dip-dye-polo",
   "New on October 21 in the fourth Gold Label drop. A raised-check knit dip-dyed from forest green into gold, with the Kooka on the chest. The best stocked of the new knits, S to XXL."),
 "k3": (W, "Jersey Stripe Polo, Black", pr(70, 100), "jersey-stripe-polo",
   "Yarn-dyed cotton stripes and a buttonless placket. Walker calls it the everyday polo of Gold Label, with nothing to distract you between the tee box and a cold beer."),
 "k4": (W, "Stripe Knit T-Shirt, Forest/Gold", pr(49, 70), "stripe-knit-t-shirt",
   "A knit tee with an open-stitch stripe across the chest and a Kooka patch on the sleeve. It looks like a knit and wears like a tee."),
 "k5": (W, "Panelled Windshirt, Forest/Gold", pr(84, 120), "panelled-windshirt",
   "A cut-and-sew full-zip windshirt in the drop&rsquo;s forest, gold and white panels. Only an XXL is left."),
 "k6": (W, "Monogram 6-Panel Cap, Ivory/Navy", pr(45, 50), "mongoram-6-panel-cap",
   "Herringbone twill with a big collegiate W, a faux-suede brim and an antique brass buckle."),
 "k7": (W, "Monogram Classic Cap, Forest/Gold", pr(45, 50), "monogram-classic-cap",
   "The same herringbone twill in the drop&rsquo;s forest and gold, with a suede-look brim, a big W and a Kooka patch on the front."),
 # G'Day with Shortees (Oct 31)
 "k10": (WS, "G&rsquo;Day T-Shirt, Navy", pr(45, 50), "gday-t-shirt",
   "From Walker&rsquo;s second capsule with Shortees, the par-3 course in Sydney. A 250gsm oversized tee with Come Say G&rsquo;day on the chest and a hand-drawn harbor scene across the back. M, L and XXL left."),
 "k11": (WS, "G&rsquo;Day Cap, Navy", pr(45, 50), "gday-cap",
   "A washed navy high-crown snapback with the same hand-drawn Sydney scene across the front."),
 "k12": (WS, "G&rsquo;Day 2 Can Cooler, Navy", pr(27, 30), "gday-can-cooler",
   "An Oxford canvas cooler that holds two cans. Walker&rsquo;s pitch: the essential piece for a barefoot round at Shortees."),
 # Headcovers
 "k8": (W, "Dancing Kooka Leather Driver Cover, Cream/Pinot", pr(81, 90), "dancing-kooka-leather-driver-cover-2",
   "The leather cover we liked in black in August, now in cream with pinot Kookas dancing across it and a velvet lining. Out October 22. A fairway cover is in stock at the same price."),
 "k9": (W, "Dancing Kooka Leather Blade Cover, Cream/Pinot", pr(81, 90), "dancing-kooka-leather-blade-cover",
   "The matching blade putter cover: same leather, same Kookas, same velvet inside."),
 "k39": (W, "Kooka Leather Driver Cover, Forest/White", "$89.95", "kooka-leather-driver-cover",
   "The original. Full-grain leather in forest green with the Dancing Kooka embroidered all over, and one of the few things not in the sale."),
 "k40": (W, "Kooka Canvas Driver Cover, Tobacco", "$48.96 " + S_ + "$69.95</s>", "kooka-canvas-driver-cover-tobacco",
   "The canvas alternative, in tobacco with white Kookas. A navy driver cover and a navy blade cover are in stock at the same price."),
 # Knits and Kooka Classics
 "k1": (W, "Outback Knit Polo, Dust/Blue", pr(84, 120), "outback-knit-polo",
   "Our pick. The loudest thing Walker has made: a six-color jacquard of the outback, windmill and horsemen included, knitted through the body rather than printed on. Walker calls it the polo you notice from across the car park, or the pub. M to XXL."),
 "k35": (W, "Kooka Loom Knit Polo, Oat/Cream", pr(55, 110), "kooka-loom-knit-polo",
   "A light acrylic marl with a buttonless knit placket: the look of a knit without the weight. Half price, M to XXL."),
 "k36": (W, "Kooka Knit Polo, Cream/Mustard", "$110", "kooka-knit-polo",
   "Jacquard stripes in a cream knit with a mustard striped collar. Not in the sale, and down to an XL."),
 "k13": (W, "Kooka Two-Tone Polo, Navy/White", pr(81, 90), "kooka-two-tone-polo-1",
   "Navy pique with a white collar and tortoiseshell buttons, the plainest polo here and the one you would wear most. M to XXL."),
 "k19": (W, "Crest Rugby Polo, Navy/Forest", "$140", "crest-rugby-polo",
   "The Heritage line&rsquo;s rugby, with stripes across the chest and an embroidered crest. Full price, and only a large left."),
 # Par-Tec
 "k14": (W, "Featherlite Kooka Polo, Pine and Sand", pr(70, 100), "featherlite-kooka-polo-7",
   "The everyday Par-Tec polo, built on the line&rsquo;s standard polo block in a cotton-poly stretch pique with contrast tipping. Pine runs M to XXL; the sand is M to XL."),
 "k16": (W, "Members Polo, Sky", pr(70, 100), "members-polo-5",
   "190gsm polyester and elastane with a three-color knit collar and a flecked body. The performance end of the range, new on October 14."),
 "k20": (W, "Night Check V Polo, Midnight", pr(55, 110), "night-check-v-polo",
   "A V-neck Par-Tec polo in a blurred midnight check. The Knockout V we picked in August has sold out; this is the V-neck in stock now, at half price."),
 "k21": (W, "All Weather Pullover, Navy", pr(77, 110), "all-weather-pullover-2",
   "A V-neck pullover with a stretch lining and contrast tipping, for wind and drizzle. The most technical layer in stock, out September 18."),
 # Vacation, Graphics and hoods
 "k17": (W, "Vacation Terry Polo, Cream/Choc", pr(70, 100), "vacation-terry-polo",
   "Cotton terry with jacquard stripes and a chocolate collar, from the Vacation collection. Only M and L left."),
 "k18": (W, "Whitsundays SS Shirt, Sunrise", pr(84, 120), "whitsundays-ss-shirt",
   "A rayon camp-collar shirt in a palm-and-coastline print named for the Whitsunday Islands. Walker calls it the high point of the Vacation collection."),
 "k32": (W, "Scorecard T-Shirt, Navy", pr(35, 50), "scorecard-t-shirt",
   "A six-color print of a scorecard and a cap on the front, from the Kooka Graphics drop."),
 "k22": (W, "Hedge Hood, Navy", pr(77, 110), "hedge-hood",
   "400gsm brushed fleece with the Hedge script chain-stitched across the chest. In August we called this the December buy from Blooming Grounds; it is now $33 cheaper."),
 "k23": (W, "Walker Applique Hood, Navy", "$90.97 " + S_ + "$129.95</s>", "applique-hood-navy",
   "340gsm brushed fleece with WALKER GOLF THINGS in felt applique across the chest. L to XXL."),
 # Pants and shorts
 "k24": (W, "Pitch Cargo Short, Sand and Black", pr(90, 100), "pitch-cargo-short-1",
   "Stretch ripstop with cargo pockets and tee slots. Both colors in a full run, 30 to 38."),
 "k27": (W, "Pleated Easy Pant, Navy", pr(108, 120), "pleated-easy-pant-1",
   "Pleated and relaxed. Walker calls it the pant between the fairway and Friday night. 32 to 38."),
 "k28": (W, "Kooka All Day Twill Pant, Forest", pr(99, 110), "kooka-all-day-twill-pant-forest",
   "A dry-touch stretch twill with a tee pocket, in forest green. 34 to 38 left."),
 "k26": (W, "Members Pant, Tan", pr(77, 110), "members-pant-1",
   "A lightweight stretch Par-Tec trouser, 32 to 38."),
 "k29": (W, "Members Short, Tan", pr(70, 100), "members-short-2-0",
   "The Par-Tec short, in a full run from 30 to 38."),
 # Caps and small things
 "k30": (W, "Rodeo Cap, Ecru/Choc", pr(45, 50), "rodeo-cap",
   "A Kookaburra riding a kangaroo, embroidered in seven colors, on an ecru crown with a chocolate brim."),
 "k31": (W, "Hedge Mid Cap, Navy", pr(35, 50), "hedge-mid-cap",
   "Contrast stitching and the chain-stitched Hedge script from Blooming Grounds."),
 "k37": (W, "Kooka Mid Box Cap, Red Corduroy", pr(25, 50), "kooka-mid-box-cap-red-corduroy",
   "Nine-wale cord with a Kooka patch. We called the red one the one to have in August, and it is now half price."),
 "k33": (W, "Kooka Ribbon Belt, Forest/Cream", pr(42, 60), "kooka-ribbon-belt-1",
   "Woven Kooka ribbon on a braided back with leather tabs. Only the 28&ndash;32 size is left."),
 "k34": (W, "Ball Marker 3-Pack, The Australian Pack", "$24.50 " + S_ + "$35</s>", "ball-marker-3-pack-the-australian-pack",
   "A Kooka, a bottle cap and the map of Australia. The cheapest way into the brand."),
 "k38": (W, "Kooka Icon Towel, Walker Green/Cream", pr(28, 40), "kooka-icon-towel-6",
   "A 490gsm cotton velour tour towel with the Kooka woven through it, new this fall in Walker green."),
}

# From the Archive (research/walker-revisit/archive.json; sold-out status = Walker's US store, 28 Nov 2026)
P.update({
 "a13": (W, "Blooming Grounds Knit Polo, Garden Sky", "$120 &middot; sold out", "https://walkergolfthings.com/products/blooming-grounds-knit-polo",
   "The hero knit of August&rsquo;s Blooming Grounds collection, with the hand-drawn course scene knitted through the body as a full jacquard. Gone from the US store and sold out in every size in Australia."),
 "a14": (W, "Knockout V Polo, Maple", "$120 &middot; sold out", "https://www.walkergolfthings.com/en-us",
   "The V-neck Par-Tec polo we picked in August, in a maple Kooka print. It has since sold out; the V-neck in stock now is the Night Check V."),
 "a8": (W, "Kooka Windbreaker, Sand/Navy", "$130 &middot; " + 'sold out in the US', "kooka-windbreaker",
   "A printed sand-check nylon pullover from the October Kooka drop, which we picked in October. It sold through in the US in about six weeks, though the Australian store still had it on November 28."),
 "a7": (W, "Classic Jacket, Tan Canvas", "$156 &middot; " + 'sold out in the US', "classic-jacket-1",
   "Heavyweight cotton canvas with a corduroy collar and a brass zip, released in July as the brand&rsquo;s all-weather staple. Gone in every size."),
 "a5": (W, "Par-Tec Quarter Zip Fleece, Black", "$110 &middot; " + 'sold out in the US', "par-tec-quarter-zip-fleece-1",
   "The mid-weight tech fleece Walker called its essential cool-weather layer, and the piece our August profile led with. The black is out in every size."),
 "a3": (W, "Gold Label Stripe Knit, Almond", "$109 &middot; " + 'sold out in the US', "gold-label-stripe-knit",
   "The brushed wool-blend knit that opened Gold Label for 2026 in February, the start of the premium line that now drops every quarter."),
 "a4": (W, "Gold Label Boucle Knit Pullover, Club Gold", "$102 &middot; " + 'sold out in the US', "boucle-knit-pullover",
   "The boucle version of the stripe knit from May, in a gold, grey and cream fade with a fisherman-rib neck. The whole run is gone in the US."),
 "a2": (W, "Georgia Knit Polo, Heathered Green", "$109.95 &middot; " + 'sold out in the US', "georgia-knit-polo",
   "From the spring Georgia collection: a green herringbone knit with a striped V-neck and Walker Georgia embroidered on the chest, sold as an April golf polo."),
 "a12": (W, "Flight SS Shirt, Sky Blue", "$109.95 &middot; " + 'sold out in the US', "flight-ss-shirt-sky-blue",
   "Seersucker with chain-stitched Kookas in flight across the front and the Walker script on the back, from the In-Flight collection of late 2025."),
 "a6": (W, "Club 6-Panel Cap, Forest", "$50 &middot; " + 'sold out in the US', "club-6-panel-cap",
   "A forest felt crown, a faux-suede brim and an antique brass buckle. The dressiest cap Walker has made, and gone since the summer."),
 "a9": ("Walker &times; Hiroki", "Leather Sunday Bag, Almond", "$400 &middot; " + 'sold out in the US', "walker-x-hiroki-leather-sunday-bag",
   "Walker&rsquo;s first bag partnership, with Hiroki in New Zealand: a full-leather Sunday bag with Dancing Kooka pockets embossed into it, released in September."),
 "a1": (W, "Perched T-Shirt, Forest", "Sold out in the US", "perched-tshirt-forest",
   "The Perched graphic, the Kooka sitting on a golf club, goes back to the first drop. Walker reissued it in 2025 as its reimagined classic, and that is gone too."),
})
SECTIONS = [
 ("New: Gold Label, Drop Four", "gold", ["k2", "k3", "k4", "k5", "k6", "k7"],
  "<strong>Six pieces &middot; $45&ndash;$84</strong>Released October 21. Knits, a windshirt and two caps in forest, gold and navy."),
 ("New: G&rsquo;Day, With Shortees", "gday", ["k10", "k11", "k12"],
  "<strong>Three pieces &middot; $27&ndash;$45</strong>The second capsule with the par-3 course in Sydney, out October 31."),
 ("Headcovers", "covers", ["k8", "k9", "k39", "k40"],
  "<strong>Four pieces &middot; $48.96&ndash;$89.95</strong>The Dancing Kooka in cream and pinot, new October 22, and the originals."),
 ("Knits and Kooka Classics", "knits", ["k1", "k35", "k36", "k13", "k19"],
  "<strong>Five pieces &middot; $55&ndash;$140</strong>Where Walker is at its best: pictures knitted in, not printed on."),
 ("Par-Tec, Now Every Quarter", "partec", ["k14", "k16", "k20", "k21"],
  "<strong>Four pieces &middot; $55&ndash;$77</strong>The performance line, which now gets a new drop each season."),
 ("Vacation, Graphics and Hoods", "vacation", ["k17", "k18", "k32", "k22", "k23"],
  "<strong>Five pieces &middot; $35&ndash;$90.97</strong>Terry, rayon and fleece, for the pub end of the day."),
 ("Pants and Shorts", "pants", ["k24", "k27", "k28", "k26", "k29"],
  "<strong>Five pieces &middot; $70&ndash;$108</strong>Pleats, twill, ripstop and the Par-Tec pair."),
 ("Caps and Small Things", "caps", ["k30", "k31", "k37", "k33", "k34", "k38"],
  "<strong>Six pieces &middot; $24.50&ndash;$45</strong>The cheapest ways in, most of them with a Kooka on."),
 ("From the Archive: Sold Out", "archive", ["a13", "a14", "a8", "a7", "a5", "a3", "a4", "a2", "a12", "a6", "a9", "a1"],
  "<strong>Twelve pieces &middot; gone from the US store</strong>Older pieces from four years of Walker, all sold out on the US store as of November 28, shown at their original prices. A few may still turn up on the Australian store."),
]
N = 50
PQ = {
 "gold": ("You can walk onto a country club and not get in trouble. Then go to the pub, or go skate, and still be wearing the same thing.", "Jack Fardell, co-founder, 2025"),
 "knits": ("It&rsquo;s personal. It means something.", "Jack Fardell, on the Kooka, 2025"),
 "vacation": ("Choose the course over a simulator. Walk the course over riding in a cart. Use a physical scorecard over a digital screen.", "Mackenzie Wright, in Walker&rsquo;s journal, September 2026"),
 "caps": ("If golf is a good walk ruined, consider our days ruined because there&rsquo;s nowhere else we want to be.", "Walker Golf Things"),
}
BANDS = {
 "gday-after": ("Come Say G&rsquo;day", "From the Shortees capsule.",
   [("band-4", "The back of a navy Walker and Shortees tee with a hand-drawn Sydney harbor scene and Come Say G&rsquo;day", "The back print"),
    ("band-5", "A hand pulling a can from the navy G&rsquo;Day can cooler clipped to a golf bag", "Two cans, one bag"),
    ("band-6", "An aerial view of the Shortees par-3 course at dusk with golfers on a green", "Shortees, Sydney")]),
 "partec-after": ("The Kooka Visits the Home of Golf", "From Walker&rsquo;s September journal: a camper-van trip around the links of Scotland.",
   [("band-1", "A golfer carrying a bag across a links course beside the sea in Scotland", "On the road"),
    ("band-2", "A golfer walking toward a green on the Moray Firth with a white clubhouse behind", "Castle Stuart"),
    ("band-3", "A golfer on a clifftop links fairway above the North Sea", "Kingsbarns")]),
}
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>We have written about Walker Golf Things three times this year, starting with a profile in August, then the Blooming Grounds drop and the Kooka drop in October. This page now replaces that first profile. Six weeks on, the Gold Coast label has put out a fourth Gold Label drop, a cream version of its leather headcovers and a second capsule with Shortees, the par-3 course in Sydney. Almost everything else is on sale for Black Friday.</p>
    <p><strong>What&rsquo;s new.</strong> Gold Label&rsquo;s fourth drop landed on October 21: a dip-dyed knit polo, a jersey stripe polo, a stripe knit tee, a paneled windshirt and two monogram caps. The Dancing Kooka leather covers came out in cream and pinot the next day, and the G&rsquo;Day capsule with Shortees, a tee, a cap and a can cooler, followed on October 31. Par-Tec, the performance line, now gets a new drop every quarter.</p>
    <p><strong>Black Friday.</strong> Most of the shop is 10% to 50% off, and the code FINAL10 takes another 10% off any three pieces. The sale prices are below. A few things are full price and staying that way: the Crest Rugby, the cream and mustard Kooka Knit and the forest leather driver cover. If you buy one thing, make it the Outback Knit Polo at $84.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">What&rsquo;s New</div>
      <div class="sidebar-detail"><span class="l">Gold Label, drop four</span><span>Oct 21</span></div>
      <div class="sidebar-detail"><span class="l">Kooka covers in cream</span><span>Oct 22</span></div>
      <div class="sidebar-detail"><span class="l">G&rsquo;Day, with Shortees</span><span>Oct 31</span></div>
      <div class="sidebar-detail"><span class="l">Black Friday</span><span>10&ndash;50% off, FINAL10</span></div>
      <div class="sidebar-detail"><span class="l">Range here</span><span>$24.50&ndash;$140</span></div>
      <div class="sidebar-detail"><span class="l">Our pick</span><span>Outback Knit Polo</span></div>
      <a href="https://www.walkergolfthings.com/en-us" class="sidebar-cta" target="_blank" rel="noopener">Shop Walker &#8599;</a>
      <div class="hashtags">
        <span class="hashtag">#WalkerGolfThings</span>
        <span class="hashtag">#Kooka</span>
        <span class="hashtag">#BrandRevisited</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">details</a></div>
  </aside>
</section>
"""
IDEA = """
<section class="products" data-btk="idea" style="margin-top:8px;padding-bottom:24px">
  <div class="drop-tag grass">The Idea</div>
  <h2 class="products-hdr" id="idea">What Walker Is Going For</h2>
  <div class="writeup-body">
    <p>Walker&rsquo;s own description, on every page of its site, is short: things for golf that you want to wear to the course and the pub, things that show off the best of Australia, for a game it believes is for all. Four years in, that is still the test every piece has to pass. The Jersey Stripe is sold on getting you from the tee box to a cold beer, the Pleated Easy Pant on getting you from the fairway to Friday night.</p>
    <p><strong>Skate, then golf.</strong> Co-founder Jack Fardell is a professional skater who has ridden for adidas Skateboarding since 2015, and in 2022 he described the brand as a skate vibe you can play golf in and still go to a country club or your public course. The skate side shows in the attitude more than the graphics.</p>
    <p><strong>The Kooka.</strong> The kookaburra perched on a golf club was on every piece in the first drop and is still on most of the range. It comes from Fardell&rsquo;s grandfather&rsquo;s regiment in the Second World War and is the family emblem. Around it the brand has built a cast: the Dancing Kooka on the headcovers, a Kooka riding a kangaroo on the Rodeo cap, the Kooka as a ball marker.</p>
    <p><strong>Knitted, not printed.</strong> The loudest pieces are knits. The Outback polo is a six-color jacquard knitted through the body, and the Blooming Grounds knit before it was a full custom jacquard too. Some of the graphics are drawn by hand, including the G&rsquo;Day tee, the Blooming Grounds tee and the watercolor on the Clubhouse hood. Not all of them are, and we said otherwise in August.</p>
  </div>
</section>
"""
STORY = """
<section class="products" data-btk="story" style="margin-top:8px;padding-bottom:48px">
  <div class="drop-tag grass">The Story</div>
  <h2 class="products-hdr" id="story">From a Kooka on a Club to a Full Wardrobe</h2>
  <div class="writeup-body">
    <p><strong>2022.</strong> Walker Golf Things started on the Gold Coast as a group of friends who had worked at adidas, Volcom and Nike. The first collection post was signed by Jake, Jack, Sonny, Blair and Glenn. The name comes from co-founder Glenn Walker, and from walking the course. Fardell grew up with a father who loved the game, and in 2022 he put it simply: &ldquo;I didn&rsquo;t really have a choice but to play golf.&rdquo;</p>
    <p><strong>The collabs.</strong> The early ones were big names from outside golf: adidas from 2024, with women&rsquo;s pieces as recently as this fall; Coopers, the Australian brewery, the same year, with a trip to the Nullarbor Links; and Wahine in 2025. Since then the partners have come from inside the game: KBS shafts in 2025, Shortees in 2024 and again this fall, Mizuno for events and trips in 2026 and a leather Sunday bag with Hiroki, the New Zealand bag maker.</p>
    <p><strong>Now.</strong> What started as a small range around one bird is a full seasonal wardrobe. Kooka Classics, Par-Tec, Gold Label, Heritage, Graphics and Vacation each drop through the year, with capsules like Blooming Grounds and G&rsquo;Day in between. The journal has gone with it, from launch posts to trips: the latest, in September, follows a camper van around the links of Scotland. What has not changed is the line on the website about the course and the pub.</p>
    <p><strong>Corrections.</strong> Our earlier coverage got some things wrong. Walker is not named after Jack Nicklaus; Fardell&rsquo;s father named him after Nicklaus, and the brand is named after Glenn Walker. Par-Tec is a line of performance pieces in several fabrics, not one proprietary fabric. Walker draws some of its graphics by hand, not all of them. Blooming Grounds was Walker&rsquo;s own collection, not a collaboration. Fardell still rides for adidas, and by 2025 he had moved from New York to Hawaii.</p>
    <p>For more, read our <a href="/drops/walker-golf-blooming-grounds-drop">Blooming Grounds drop</a>, the <a href="/drops/fresh-fall-drops-students-walker-sugarloaf">Kooka drop in our fresh fall drops</a> and the <a href="/brands/walker-golf-things">Walker Golf Things brand page</a>.</p>
  </div>
</section>
"""
FAQ = []
LOOKBOOK = ""
FRN = json.loads((ROOT / "research/walker-revisit/frames.json").read_text())
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
GRID_CSS = ('<style>/*TGI-R3-GRID*/.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}</style>\n')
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
            f'<a href="{url}" target="_blank" rel="noopener" class="product-link">{"See it" if k.startswith("a") else "Shop"} &#8599;</a></div></div>')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>'
                     for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')




def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for sec in SECTIONS:
        for h in sec[2]:
            items.append({"@type": "ListItem", "position": pos, "url": (P[h][3] if P[h][3].startswith("http") else SHOP + P[h][3]), "name": H.unescape(f"{P[h][0]} {P[h][1]}")})
            pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": "2026-11-28", "dateModified": "2026-11-28",
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington",
                    "url": "https://thegrassyissue.com/about", "sameAs": ["https://instagram.com/thegrassyissue"]},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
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
    <span>Brand Revisited &middot; Gold Coast, Australia &middot; Since 2022</span><span class="dot"></span>
    <span>38 picks and 12 from the archive &middot; prices checked November 28, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Walker&rsquo;s cream leather Dancing Kooka headcovers on a set of irons in a golf bag" fetchpriority="high" /></div></div>
"""
    body += TAKE + IDEA  # Lenny 28 Oct: the story closes the post in place of The Questions
    n = 1
    for s in SECTIONS:
        if s[1] + "-before" in BANDS: body += band(s[1] + "-before")
        if s[1] in BANDS: body += band(s[1])
        if s[1] in PQ: body += pq(s[1])
        o, n = section(s, n); body += o
        if s[1] + "-after" in BANDS: body += band(s[1] + "-after")
    body += STORY
    out = head_top() + head_rest.replace("</head>", GRID_CSS + "</head>", 1) + body + tail
    print(f"  {n-1} cards")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    if fin.count('class="product-card"') != N: bad.append("card count")
    if re.search(r"\bworth\b", re.sub(r"\bFort\s+Worth\b", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<script\b.*?</script>", " ", above))), re.I): bad.append("banned word")
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
