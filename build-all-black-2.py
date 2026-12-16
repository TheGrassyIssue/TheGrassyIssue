#!/usr/bin/env python3
"""build-all-black-2.py — The All-Black Edit Vol. 2, 15 December 2026. Cloned from build-bag-spectrum.py (sections darken as you scroll).
Lenny: "let's do an All black edit vol 2" -> options sheet (90 pulled, 47 passed a photo check) -> "no more puma golf" (cut, and
PUMA is now off-limits) -> "build it". Built with the sheet minus four more pieces cut at the framing stage:
  Malbon Fesque Hoodie (the chest script photographs white, not tonal), Midiron After Dark polo (reads dark grey and is only
  shot at night on black), Found Short Game shorts (read navy), 686 Everywhere pant (only photo is a chin-down crop and the
  colour is unclear). Holderness & Bourne Harwood short kept on its one clean flat detail.
COLOUR RULE (from Vol. 1): true black, judged from the product photo, not the colourway name. Small tonal or small white marks OK.
FACTS: research/all-black-2/cands.json, each store read December 15, 2026 (Macade and Local Rule re-read for images; Macade
trouser is on sale at $95). Non-USD prices shown with a US estimate: AUD 0.66, GBP 1.27, SEK 0.095, ZAR 0.055.
PHOTOS: research/all-black-2/frame.py. No women, no cut-off heads, no black backgrounds.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "The All-Black Edit Vol. 2: 61 Golf Pieces in Black, Charcoal and Graphite"
DESC = ("The All-Black Edit Vol. 2: 61 golf pieces from 34 brands in black, washed black, charcoal, graphite and navy, "
        "plus Carhartt WIP and Brain Dead.")
H1 = "The All-Black Edit Vol. 2"
BC = "The All-Black Edit Vol. 2"
SLUG = "the-all-black-edit-vol-2"
IMG = "/images/all-black-2"
DATE = "2026-12-15"
FRN = json.loads((ROOT / "research/all-black-2/frames.json").read_text())
SC = "sold out"

def usd(local, cur, approx):
    return f"{local} (~${approx})"

# id: (brand, name, price, url, copy, spec)
P = {
 # 1 The Collar
 "6": ("Criquet", "Performance Players Shirt", "$104", "https://criquetshirts.com/products/performance-players-shirt-black",
       "The Austin brand&rsquo;s performance version of its players shirt: a poly, cotton and spandex blend with removable collar stays, made in Peru.", "Tri-blend &middot; made in Peru"),
 "16": ("Public Drip", "Triborough Waffle Knit Polo", "$110", "https://publicdrip.com/products/triborough-waffle-knit-polo-black",
        "Long sleeves and a waffle knit, so it holds shadow instead of shine. The P on the chest is a tonal silicone applique.", "Nylon/elastane waffle &middot; long sleeve"),
 "37": ("Whim Golf", "Merino Long Sleeve Golf Shirt, Light-Weight", "$300", "https://whimgolf.com/products/merino-long-sleeve-golf-shirt-light-weight-black",
        "100% American RWS merino at 3.5 oz, horn buttons, grown and sewn in the USA. The most expensive collar here and the quietest.", "US merino &middot; S&ndash;L in stock"),
 "40": ("Penta Golf", "Pique Polo", "A$140 (~$92)", "https://penta-golf.com/products/pique-polo-2",
        "New this month from Penta. A plain black pique with a small wordmark on the chest and a short zip at the neck.", "Pique &middot; new for December"),
 "54": ("tasc Performance", "Everywear Polo", "$78", "https://tascperformance.com/products/everywear-polo",
        "Bamboo jersey that tasc says regulates temperature and fights odor. The easy one to wear twice before washing.", "Bamboo jersey"),
 # 2 The Layer
 "32": ("Macade Golf", "Therma Quarter Zip", "$140", "https://macadegolf.com/products/black-therma-quarter-zip",
        "A stretch thermal layer with an athletic fit and a small mark on the chest. Sizes S to XXL.", "Thermal stretch &middot; athletic fit"),
 "33": ("Greyson Clothiers", "Sequoia Quarter-Zip", "$198", "https://greysonclothiers.com/products/sequoia-quarter-zip",
        "An Italian windproof shell over a brushed fleece back, with the Greyson wolf in reflective print at the hem.", "Windproof shell &middot; fleece back"),
 "53": ("tasc Performance", "Stratford Performance Quarter Zip", "$90", "https://tascperformance.com/products/stratford-performance-quarter-zip-2",
        "Recycled-material quarter zip, down from $128. Final sale at this price.", "Recycled &middot; final sale"),
 "76": ("Local Rule", "Q-zip Fleece Sweatshirt", "SEK 1,099 (~$104)", "https://local-rule.com/products/q-zip-fleece-sweatshirt-black",
        "Recycled polyester fleece with the zip hidden under the placket, from the Swedish brand. Reads like a sweatshirt, layers like a quarter zip.", "Recycled fleece &middot; hidden zip"),
 "3": ("Metalwood Studio", "Quilted Zip Hooded Sweatshirt", "$228", "https://metalwood.studio/products/quilted-zip-hooded-sweatshirt-black",
       "A cotton hoodie with a quilted lining and fill, and one small patch on the chest. The warmest thing in this section.", "Cotton shell &middot; quilted lining"),
 "13": ("Odd Ritual", "ORGC Sweater", "R1,000 (~$55)", "https://oddritualgolf.com/products/orgc-sweater-black",
        "A boxy sweater made in Cape Town, with tonal embroidery at the chest and wrist. Limited release; M and XL left.", "Made in Cape Town &middot; M, XL"),
 "36": ("Greyson Clothiers", "Colorado Hoodie", "$170", "https://greysonclothiers.com/products/colorado-hoodie",
        "A light knit hoodie with blind seams, a funnel-neck hood and a small wolf on the shoulder.", "Light knit &middot; funnel neck"),
 "42": ("Eastside Golf", "Black Fairway Knit Crew", "$55", "https://eastsidegolf.com/products/el2070752-000-black-fairway-knit-crew",
        "Double knit with a tonal debossed logo, half off at $55 (was $110). The best price on a black layer in the post.", "Double knit &middot; was $110"),
 "50": ("Holderness &amp; Bourne", "The Jackson Hoodie", "$150", "https://holdernessandbourne.com/products/the-jackson-pullover-black",
        "Light performance jersey with UPF 50+, and no drawstrings or pouch to flap around in a swing.", "Jersey &middot; UPF 50+"),
 "55": ("Ibex", "Men&rsquo;s Indie Hoodie", "$175", "https://ibex.com/products/mens-indie-hoodie",
        "Merino with a scuba hood, a quarter zip and flatlock seams. Ibex is a Vermont wool company, and this is the base layer that looks like a hoodie.", "Merino &middot; scuba hood"),
 "56": ("Ibex", "Men&rsquo;s Shak Hoodoo Hoodie", "$242", "https://ibex.com/products/mens-shak-hoodoo-hoodie",
        "Dense merino ponte with a full zip and side pockets. Heavier than the Indie, built to be the outer layer on a cold morning.", "Merino ponte &middot; full zip"),
 # 3 The Outer Layer
 "5": ("Criquet", "Quilted Shacket", "$208", "https://criquetshirts.com/products/quilted-shacket-black-nylon",
       "A diamond-quilted nylon shirt jacket with recycled fill and black pearl snaps down the front, cuffs and pocket.", "Quilted nylon &middot; pearl snaps"),
 "29": ("Found Golf", "Collared Windcheater", "A$260 (~$172)", "https://found.golf/products/wind-breaker",
        "A lined technical nylon coach&rsquo;s jacket from Melbourne, with big front pockets and a vented back.", "Lined nylon &middot; unisex"),
 "35": ("Greyson Clothiers", "Yukon Ultralight Hybrid Vest", "$230", "https://greysonclothiers.com/products/yukon-ultralight-hybrid-vest",
        "PrimaLoft-insulated and quilted through the body, windproof and water resistant, with zip pockets.", "PrimaLoft &middot; windproof"),
 "60": ("ThruDark", "Hybrid Jacket (G2)", "&pound;227.50 (~$289)", "https://www.thrudark.com/products/hybrid-jacket-obsidian-black",
        "An overshirt in high-tenacity cotton with stretch vents across the back and shoulders and Cordura on the elbows. From the British outdoor brand; small only right now.", "Cotton + Cordura &middot; S only"),
 # 4 The Bottoms
 "2": ("Malbon Golf", "Condor Coolcore Pant", "$158", "https://malbon.com/products/condor-coolcore-pant-black",
       "A straight-leg Coolcore pant with a 30-inch inseam. The Malbon script is on the back, not the front.", "Coolcore &middot; straight leg"),
 "10": ("Merrill Golf", "Baggy Trousers", "$125", "https://merrillgolf.com/products/baggy-trousers-black",
        "Pleated and wide, with belt loops and an elastic waistband. Poly, viscose and a little spandex.", "Pleated &middot; wide leg"),
 "28": ("Found Golf", "Pleated Pants", "A$198 (~$131)", "https://found.golf/products/pleated-trouser",
        "A baggy poly-rayon twill with a slight taper and a drawstring waist. Sizes 34 to 40 in stock.", "Poly-rayon twill &middot; unisex"),
 "31": ("Macade Golf", "Lightweight Slim Trouser", "$95 (was $115)", "https://macadegolf.com/products/black-lightweight-trouser",
        "Four-way stretch with a silicone-lined waistband that keeps a tucked shirt tucked. The slim one in a section of wide legs.", "4-way stretch &middot; slim"),
 "41": ("Penta Golf", "Storm Pant", "A$220 (~$145)", "https://penta-golf.com/products/storm-pant",
        "Penta&rsquo;s new weather pant, cut wide and straight, with a small wordmark at the hem.", "Weather pant &middot; new"),
 "75": ("Local Rule", "Lightweight Tech Pants", "SEK 1,299 (~$123)", "https://local-rule.com/products/lightweight-tech-pants-new-black",
        "Stretch ripstop with a PFC-free water-repellent finish, a gusseted crotch, an elastic waistband and a hook-and-bar close. Straight leg.", "Ripstop &middot; water repellent"),
 "51": ("Holderness &amp; Bourne", "The Harwood Short", "$135", "https://holdernessandbourne.com/products/the-harwood-short-black",
        "Quiet stretch performance fabric, a non-slip waistband and a pocket sized for a ball marker. 8.75-inch inseam.", "Stretch &middot; 8.75&Prime; inseam"),
 "77": ("Local Rule", "Tech Shorts", "SEK 999 (~$95)", "https://local-rule.com/products/tech-shorts-black",
        "The same ripstop as the pants, cut short, with four-way stretch and a zip side pocket.", "Ripstop &middot; zip pocket"),
 # 5 Head and Hands
 "11": ("Merrill Golf", "Thermal Knit Beanie", "$42", "https://merrillgolf.com/products/thermal-knit-beanie-black",
        "A light waffle-knit beanie with one small woven label at the cuff.", "Waffle knit &middot; one size"),
 "15": ("Students Golf", "Society Structured 5-Panel", "$52", "https://studentsgolf.com/products/society-structured-5-panel-acrylic-wool-hat-3",
        "Black on black: a raised S on the front and tonal embroidery on the side, in a poly and acrylic wool blend.", "Wool blend &middot; snapback"),
 "58": ("ThruDark", "ThruDark Cap", "&pound;50 (~$64)", "https://www.thrudark.com/products/thrudark-cap-obsidian-black",
        "A trucker cap with a tonal trident on the front, a mesh back and a clasp.", "Trucker &middot; mesh back"),
 "85": ("Kraken Golf", "BLACKOUT Signature Snapback", "$58", "https://krakengolf.com/products/blackout-signature-snapback-hat",
        "Tonal black camo, a laser-perforated crown, black rope and a debossed octopus. Kraken lists no contrast stitching anywhere.", "Perforated &middot; water resistant"),
 "57": ("Ibex", "Glove Liner", "$50", "https://ibex.com/products/glove-liner",
        "Not a golf glove, but the black glove Vol. 1 could not find: stretch merino with touchscreen fingertips, for the walk between shots in January.", "Merino &middot; touchscreen"),
 # 6 The Kit
 "64": ("VESSEL", "Player V Pro Stand", "$389", "https://vesselgolf.com/products/player-v-pro-stand",
        "Pebbled black, the only colorway, with a matching black leather rain hood. Down from $489.", "Stand bag &middot; was $489"),
 "65": ("VESSEL", "Lux Cart II", "$469", "https://vesselgolf.com/products/lux-cart-series-ii-black",
        "Twenty-two pockets, a 15- or 7-way top and smooth leather at the touchpoints, with a matching hood.", "Cart bag &middot; 22 pockets"),
 "25": ("Takomo Golf", "Lumo B1 Putter, Black DLC", "$239", "https://takomogolf.com/products/lumo-b1-putter",
        "A low-torque blade in a black DLC finish ($20 over the satin), with a SuperStroke grip and a headcover in the box.", "Black DLC &middot; low torque"),
 "88": ("Bettinardi", "Blackout BB1 Fitz Flow", "$650", "https://bettinardi.com/products/blackout-bb1-fitz-flow-limited-run-putter",
        "A limited run: a 303 stainless head milled to 350 grams, black PVD on the head and the shaft, and a matching blade cover.", "Black PVD &middot; limited"),
 "68": ("VESSEL", "Metal Ball Marker", "$15", "https://vesselgolf.com/products/vessel-ball-marker",
        "The cheapest thing here: a light metal marker cut in the shape of VESSEL&rsquo;s V.", "Metal &middot; $15"),
 "84": ("Kraken Golf", "Rotor Ball Marker, Black Oxide", "$89", "https://krakengolf.com/products/rotor-golf-ball-marker-black-oxide-carbon-steel-kraken-golf",
        "A drilled brake rotor machined from carbon steel and finished in black oxide. 20 grams, and it will patina.", "Carbon steel &middot; 20g"),
 "70": ("BUNX Golf", "DRT Divot Repair Tool", "$45", "https://www.bunxgolf.com/products/drt-divot-repair-tool",
        "CNC-machined stainless in black PVD, with a magnetic seat for a matching black marker.", "Black PVD &middot; magnetic"),
 "83": ("Clint Orms", "1.5&Prime; Straight Black Bison Pebble Belt", "$160", "https://clintorms.com/products/1-5-straight-black-bison-pebble-leather-belt",
        "American bison in a pebble grain, hand-stitched and made in the USA. Strap only; it snaps onto any 1.5-inch buckle, so the buckle can be black too.", "Bison &middot; strap only"),
 # ---- Rework: near-black shades + streetwear ----
 "bd1": ("Brain Dead", "Pique Thermal Polo Shirt", "$175", "https://wearebraindead.com/products/pique-thermal-polo-shirt-washed-black",
         "Garment-dyed cotton pique with a slubby thermal texture and a boxy cut. The dye leaves it washed black, a half shade lighter than a black trouser, which is the whole idea. One woven label at the hem.", "Garment-dyed pique &middot; M, XL"),
 "c21": ("Midiron", "After Dark Jacquard Polo", "A$129 (~$85)", "https://midiron.shop/products/after-dark-jacquard-polo",
         "A boxy nylon polo with a black jacquard stripe and raised black-on-black prints. Next to true black it reads graphite, so the stripe actually shows.", "Nylon jacquard &middot; L&ndash;XXL"),
 "c43": ("Eastside Golf", "Snap Placket Polo v2", "$88", "https://eastsidegolf.com/products/ep2040301-000-black-snap-placket-polo",
         "Sold as black; in the photo it reads as a very dark navy. Nylon and spandex with a snap placket and an athletic fit. The small golfer on the chest is the one light detail.", "Nylon/spandex &middot; snap placket"),
 "s0": ("Devereux", "Waffle Crew", "$74", "https://devereuxgolf.com/products/waffle-crew-faded-black",
        "Devereux&rsquo;s course waffle, a soft cotton blend with a little stretch, in a colorway it calls Faded Black. No front graphic.", "Course waffle &middot; faded black"),
 "s2": ("Devereux", "Waffle Hoodie", "$84", "https://devereuxgolf.com/products/waffle-hoodie-faded-black",
        "The same faded waffle as a pullover hoodie with ribbed cuffs. Clean front, one Devereux label at the hem.", "Waffle knit &middot; clean front"),
 "c30": ("Found Golf", "Box Crew", "A$107.25 (~$71)", "https://found.golf/products/box-crew-black",
         "Medium-weight unbrushed cotton, cut boxy, on sale from A$165. Found calls it black; the photos say charcoal, which makes it the easiest crew here to wear over a true-black polo.", "Unbrushed cotton &middot; was A$165"),
 "s8": ("Holderness &amp; Bourne", "The Fletcher Hoodie Sweater", "$285", "https://holdernessandbourne.com/products/the-fletcher-hoodie-sweater-heathered-dark-charcoal",
        "A merino-blend hoodie sweater in Heathered Dark Charcoal, with four-way stretch, knit side panels and no pockets or drawcords. L to XXL in stock.", "Merino blend &middot; L&ndash;XXL"),
 "s18": ("Ibex", "Men&rsquo;s Nomad Henley", "$125", "https://ibex.com/products/mens-nomad-henley",
         "A merino performance henley in charcoal, with a double shoulder panel, offset shoulder seams and UPF 35+. Choose Charcoal on the page.", "Merino &middot; UPF 35+"),
 "c39": ("Vollebak", "Graphene T Shirt, Long Sleeve", "&pound;145 (~$184)", "https://vollebak.com/products/graphene-t-shirt-long-sleeve-black-edition",
         "Vollebak&rsquo;s graphene-infused long sleeve, light and fast-cooling. It is the Black edition, but on camera it has a graphite sheen, which is why it is here.", "Graphene &middot; long sleeve"),
 "s1": ("Devereux", "Western Fleece", "$88", "https://devereuxgolf.com/products/western-fleece-faded-black",
        "A fleece pullover with a collared snap placket and a Western yoke across the back, in Faded Black. The only branding is a metal piece at the back of the neck.", "Fleece &middot; snap placket"),
 "cw1": ("Carhartt WIP", "Regular Cargo Pant", "&pound;110 (~$140)", "https://www.carhartt-wip.com/en-gb/p/regular-cargo-pant-black-rinsed-309",
         "6.5 oz cotton Columbia ripstop in Black Rinsed, a regular fit with a low waist, double-layer knees and tie cuffs. The rinse takes the black down a half shade, so a true-black knit on top stands out against it.", "Cotton ripstop &middot; rinsed"),
 "gr1": ("Gramicci", "Gadget Pant", "$115", "https://gramicci.com/products/gadget-pant",
         "Organic cotton twill washed for a vintage look, with wraparound canvas pockets and Gramicci&rsquo;s webbing belt. A climbing pant first, and a good golf pant second.", "Washed twill &middot; webbing belt"),
 "bd3": ("Brain Dead", "Equipment Nylon Utility Pant", "$175", "https://wearebraindead.com/products/brain-dead-equipment-nylon-utility-pant-black",
         "Gridded nylon ripstop with an elastic waist and a small logo embroidered on the left thigh. True black, with the grid giving it texture up close.", "Nylon ripstop &middot; elastic waist"),
 "s13": ("Odd Ritual", "Script Dad Cap", "R490 (~$27)", "https://oddritualgolf.com/products/script-dad-cap-charcoal",
         "An unstructured six-panel in charcoal, with the Odd Ritual script stitched in a deeper charcoal on the front. Charcoal over black is the easiest version of this whole idea.", "Unstructured &middot; six-panel"),
 "kt1": ("Kith", "Kith Classics for Stance 2.0 Crew Socks", "$16", "https://kith.com/products/stm556a19kit-blk",
         "Vol. 1 found one black sock and the golf brands had none this time. These are Kith and Stance: a black cotton-blend crew with a small Kith label and a Stance mark at the calf.", "Cotton blend &middot; crew"),
 "s7": ("Fyfe Golf", "Modern Herringbone Harris Tweed Headcover", "&pound;65 (~$83)", "https://www.fyfegolf.com/products/modern-herringbone",
        "Harris Tweed in a dark charcoal herringbone with a black fleece lining and a black tag, made in Scotland. The fairway is in stock; the driver is sold out.", "Harris Tweed &middot; fairway"),
 "or1": ("Odd Ritual", "The Caddie Jacket", "R1,900 (~$104)", "https://oddritualgolf.com/products/the-caddie-jacket-navy",
         "A 230gsm cotton twill work jacket with a washed cotton lining, a YKK zip and brass-coated press studs, made in Cape Town. Navy with a small gold script on the chest, marked down from R3,200. M to 2XL in stock.", "Cotton twill &middot; made in Cape Town"),
 "or2": ("Odd Ritual", "Pleated Daily Trouser", "R990 (~$54), sold out", "https://oddritualgolf.com/products/pleated-daily-trouser-black",
         "A loose 235gsm cotton twill trouser with front pleats, an elastic back waistband and a slight carrot shape, made in Cape Town. Sold out in every size on December 15; the black pair to watch for when it comes back.", "Cotton twill &middot; sold out"),
 "s25": ("Seamus Golf", "Navy Harris Tweed Driver Cover", "$130", "https://seamusgolf.com/products/navy-harris-tweed-headcovers",
         "Hand-woven Harris Tweed herringbone that Seamus describes as mostly navy with black running through it. Grey fleece shows at the opening; matching fairway and hybrid covers are in stock.", "Harris Tweed &middot; navy"),
 "78": ("Patrick Gibbons Handmade", "Black Alligator Cash Cover", "$179", "https://gibbonshandmade.com/products/black-alligator-no-stitching-cash-cover",
        "Black alligator with no stitching, a black leather interior with two card pockets, and an O-ring. One of a kind, down from $209.", "Alligator &middot; one of one"),
}

LEVELS = [
 (1, "the-collar", "The Collar", "Criquet &middot; Public Drip &middot; Whim &middot; Penta &middot; tasc &middot; Brain Dead &middot; Midiron &middot; Eastside", ("#F4F1EA", "#141414", "#2D4A2B"),
  [], "$78&ndash;$300",
  "Eight polos. Five are true black, and three are the shades this post is about: Brain Dead&rsquo;s washed-black pique, Midiron&rsquo;s graphite jacquard and an Eastside polo that reads as midnight navy. Wear any of the three under a true-black layer and the collar becomes the contrast.",
  ("Black on black. Always. This one is for when you want something premium yet understated.", "Midiron, on the After Dark Jacquard Polo"), ["54", "40", "bd1", "c21", "6", "16", "c43", "37"]),
 (2, "the-layer", "The Layer", "Eastside &middot; Devereux &middot; tasc &middot; Macade &middot; Local Rule &middot; Found &middot; Greyson &middot; Odd Ritual &middot; Holderness &amp; Bourne &middot; Ibex &middot; Vollebak &middot; Metalwood", ("#ECE7DC", "#141414", "#2D4A2B"),
  [], "$55&ndash;$285",
  "The biggest section, and the one where mixing shades does the most work. A faded-black Devereux waffle or a charcoal Found crew over a true-black polo gives you two blacks that don&rsquo;t match on purpose. Eastside&rsquo;s knit crew is half off at $55; Ibex&rsquo;s merino hoodie is the one to buy if you only buy one.",
  ("A timeless layering piece built from Devereux&rsquo;s signature Course Waffle fabric&hellip; made for cool mornings, late afternoons, and everyday wear.", "Devereux, on the Faded Black Waffle Crew"), ["42", "s0", "53", "32", "76", "c30", "33", "13", "s2", "50", "36", "s18", "55", "s8", "c39", "3", "56"]),
 (3, "the-outer-layer", "The Outer Layer", "Devereux &middot; Found &middot; Odd Ritual &middot; Criquet &middot; Greyson &middot; ThruDark", ("#DFD8CA", "#141414", "#2D4A2B"),
  [], "$88&ndash;$289",
  "Six pieces for the cold mornings: a faded-black Western fleece, a lined coach&rsquo;s jacket from Melbourne, Odd Ritual&rsquo;s navy Caddie Jacket from Cape Town, a quilted shacket with black pearl snaps, a PrimaLoft vest and a cotton-and-Cordura overshirt from a British outdoor brand.",
  ("A timeless layer that balances utility, comfort, and a modern expression of heritage, designed to age beautifully with wear.", "Odd Ritual, on The Caddie Jacket"), ["s1", "29", "or1", "5", "35", "60"]),
 (4, "the-bottoms", "The Bottoms", "Macade &middot; Holderness &amp; Bourne &middot; Local Rule &middot; Gramicci &middot; Merrill &middot; Found &middot; Odd Ritual &middot; Carhartt WIP &middot; Penta &middot; Malbon &middot; Brain Dead", ("#625F58", "#F1EBDF", "#D8C9A2"),
  [], "$54&ndash;$175",
  "Ten trousers and two shorts. The golf trousers are mostly wide and pleated; the streetwear ones are ripstop and cargo. Carhartt WIP&rsquo;s rinsed cargo and Gramicci&rsquo;s washed Gadget Pant sit a half shade off true black, which is what lets a black knit on top stand out.",
  ("For me, building clothing is like architecture and engineering. And those were the ideas I put into Gramicci, to make things function in a better way.", "Mike Graham, Gramicci founder"), ["31", "51", "77", "75", "gr1", "10", "28", "or2", "cw1", "41", "2", "bd3"]),
 (5, "head-hands-feet", "Head, Hands and Feet", "Odd Ritual &middot; Merrill &middot; Ibex &middot; Kith &middot; Students &middot; Kraken &middot; ThruDark", ("#55534D", "#F1EBDF", "#D8C29A"),
  [], "$16&ndash;$64",
  "A charcoal cap, a beanie, three black caps with tonal logos, one glove and, finally, a black sock. Caps are the easiest place to try the shade mix: a charcoal crown over an all-black outfit looks planned, not faded.",
  ("My past as a designer is rooted in streetwear, so it gets me excited to bring those principles to golf in ways that the sport hasn&rsquo;t had access to yet.", "Michael Huynh, Students founder, November 2022"), ["s13", "11", "57", "kt1", "15", "85", "58"]),
 (6, "the-kit", "The Kit", "VESSEL &middot; BUNX &middot; Kraken &middot; Patrick Gibbons &middot; Clint Orms &middot; Fyfe &middot; Seamus &middot; Takomo &middot; Bettinardi", ("#47463F", "#F1EBDF", "#D2BC8E"),
  [], "$15&ndash;$650",
  "Two VESSEL bags with no contrast anywhere, two black putters, a belt, a cash cover and the small things that live in your pocket. Then two Harris Tweed headcovers, one charcoal and one navy, for the same trick in the bag: a woven near-black next to smooth black leather.",
  ("Most products begin with either a material or a story.", "Neil Rennie, Fyfe Golf founder"), ["68", "70", "84", "78", "83", "s7", "s25", "25", "64", "65", "88"]),
]
N = sum(len(l[9]) for l in LEVELS)
BRANDS = len({H.unescape(P[k][0]) for L in LEVELS for k in L[9]})
MATERIALS = {1: "Pique, jacquard, bamboo, merino", 2: "Waffle, fleece, merino, graphene", 3: "Fleece, nylon, PrimaLoft, Cordura",
             4: "Ripstop, twill, Coolcore, stretch", 5: "Cotton, wool blend, merino", 6: "Leather, Harris Tweed, PVD, DLC"}
MADE = {L[0]: f"{len({H.unescape(P[k][0]) for k in L[9]})} brands" for L in LEVELS}
# shade tag per piece (anything not listed is true black)
SHADE = {"bd1": "Washed black", "c21": "Graphite", "c43": "Midnight navy", "s0": "Washed black", "s2": "Washed black", "s1": "Washed black",
         "c30": "Charcoal", "s8": "Charcoal", "s18": "Charcoal", "c39": "Graphite", "cw1": "Washed black", "gr1": "Washed black",
         "s13": "Charcoal", "s7": "Charcoal", "s25": "Midnight navy", "or1": "Navy"}
BG2 = {1: "#ECE7DC", 2: "#DFD8CA", 3: "#625F58", 4: "#55534D", 5: "#47463F", 6: "#3A3935"}
SWATCH = {"Black": "#0B0B0B", "Washed black": "#35332F", "Charcoal": "#45474A", "Graphite": "#55585C", "Midnight navy": "#1A2234", "Navy": "#22304E"}

TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>In August the first All-Black Edit found nineteen pieces, one per brand, and two holes it could not fill: no black glove, and one black sock. Four months later the black is easier to find, mostly because it is December, and the winter layers have come in.</p>
    <p><strong>The rule changed.</strong> Vol. 1 was strict: true black or nothing. This time the near-blacks are in on purpose: charcoal, washed black, graphite, and a navy so dark it only shows up in daylight. Head-to-toe in one black can look flat. Put a washed-black polo under a true-black knit, or a charcoal crew over black trousers, and the outfit gets depth without adding a color. It only works because the base is black. Try the same thing with navy or brown and it just looks like the pieces don&rsquo;t match.</p>
    <p><strong>How this works.</strong> Head to toe, in six sections. Every card is tagged with its shade, so you can build the contrast on purpose. Nothing repeats from Vol. 1.</p>
    <p><strong>The streetwear shelf.</strong> Some of the best near-black right now isn&rsquo;t from golf brands. Carhartt WIP&rsquo;s rinsed ripstop cargo, Brain Dead&rsquo;s washed pique polo and ripstop utility pant, Gramicci&rsquo;s washed Gadget Pant and a pair of Kith x Stance socks sit next to the golf pieces. They earn the spot by fitting the palette.</p>
    <p><strong>What is in here.</strong> @@N@@ pieces from @@B@@ brands, checked on December 15, 2026. Penta, Found, Local Rule, ThruDark, Odd Ritual, Midiron, Fyfe, Vollebak and Carhartt WIP price in their own currencies; we show a US estimate. Still missing: a black golf shoe without a white or colored sole.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">The Details</div>
      <div class="sidebar-detail"><span class="l">Pieces</span><span>@@N@@</span></div>
      <div class="sidebar-detail"><span class="l">Brands</span><span>@@B@@</span></div>
      <div class="sidebar-detail"><span class="l">Shades</span><span>5</span></div>
      <div class="sidebar-detail"><span class="l">Range</span><span>$15&ndash;$650</span></div>
      <div class="sidebar-detail"><span class="l">Checked</span><span>Dec 15, 2026</span></div>
      <div class="sidebar-detail"><span class="l">Our pick</span><span>Ibex Indie Hoodie, $175</span></div>
      <div class="hashtags">
        <span class="hashtag">#AllBlack</span>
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
    <h2 class="products-hdr" id="how-to-wear">How to Mix Black With Charcoal, Graphite and Navy</h2>
    <p><strong>Keep black as the anchor.</strong> At least one piece should be true black, usually the trousers, the cap or the bag. Everything else can sit a shade lighter around it.</p>
    <p><strong>Move one step at a time.</strong> Black next to washed black next to charcoal reads as depth. Black next to light grey reads as two different outfits. Stay within a step or two of black.</p>
    <p><strong>Use navy in small doses.</strong> A navy polo or a navy tweed headcover next to black only shows in sunlight, which is the effect you want. A mostly navy outfit with one black piece looks like a mistake.</p>
    <p><strong>Mix the textures too.</strong> A waffle crew over a pique polo over ripstop trousers looks like you meant it. That is why this edit leans on knits, merino, tweed, quilting and pebbled leather.</p>
    <p><strong>Our pick</strong> is the Ibex Indie Hoodie at $175: merino, a quarter zip and a scuba hood, warm enough for a January round and thin enough to swing in. For more, see <a href="/drops/the-all-black-edit">the first All-Black Edit</a>, <a href="/drops/winter-golf-earth-tones">winter earth tones</a> and <a href="/drops/how-fancy-should-a-golf-bag-be">the golf bag scale</a>.</p>
  </div>
</section>
"""
FAQ = [
 ("Why mix charcoal and washed black with true black?", "Head-to-toe black in one fabric can look flat. Pairing black with near-black shades like charcoal, washed black, graphite and very dark navy adds contrast while keeping the outfit monochrome. It works because black is the base. Every piece in this post is tagged with its shade, checked against its photos on December 15, 2026."),
 ("Can you wear streetwear pants like Carhartt WIP cargos to play golf?", "At most public and casual courses, yes. Private clubs with dress codes may want tailored trousers without cargo pockets, so check before you go. The golf trousers in the Bottoms section cover those days."),
 ("Is there an all-black golf shoe?", "Not this time. Every black golf shoe we found had a white, red or orange sole. Vol. 1 used Duca del Cosma's Grado; we didn't find a new one that passed."),
 ("What is the cheapest piece in the post?", "VESSEL's metal ball marker at $15, then the Kith x Stance socks at $16. Odd Ritual's charcoal Script Dad Cap is about $27, and the cheapest top is Eastside Golf's Black Fairway Knit Crew at $55, half off its $110 price."),
]
HERO_ALT = "A golfer in a black Odd Ritual tee holding the flagstick on a misty fairway, shot in black and white"

OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
CSS = """<style>/*TGI-BM-SCALE*/
.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}
@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}
.scale-row{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;margin-top:6px}
.scale-row a{display:block}.scale-row img{width:100%;aspect-ratio:4/5;object-fit:cover;border:.5px solid var(--ink);transition:transform .2s}.scale-row a:hover img{transform:translateY(-3px)}
.scale-row .sn{display:block;font-family:var(--serif);font-size:30px;line-height:1;margin-top:12px}.scale-row .st{display:block;font-family:var(--serif);font-style:italic;font-size:16px;margin-top:4px}.scale-row .sp{display:block;font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin-top:4px}
.lvl{background:var(--bg);color:var(--fg);padding:64px 0 48px;margin-top:40px;border-top:.5px solid rgba(20,20,20,.18)}
.lvl+.lvl{margin-top:0}
.lvl .products{border-top:none;padding-top:0}
.lvl-head{max-width:1100px;margin:0 auto 36px;padding:0 32px;display:grid;grid-template-columns:1fr;max-width:784px;align-items:start}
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
.shade{display:inline-flex;align-items:center;gap:5px}.shade i{display:inline-block;width:9px;height:9px;border-radius:50%;border:.5px solid rgba(255,255,255,.35);box-shadow:0 0 0 .5px rgba(0,0,0,.4)}
.lvl .product-spec{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;opacity:.55;margin:-2px 0 8px}
.lvl .product-card.so .product-gallery{filter:grayscale(.35)}.so-tag{display:inline-block;font-family:var(--mono);font-size:9px;letter-spacing:.14em;text-transform:uppercase;background:#141414;color:#F4F1EA;padding:3px 7px;margin-bottom:6px}
.scale-tbl{width:100%;max-width:1000px;margin:0 auto;border-collapse:collapse;font-size:14px}
.scale-tbl th,.scale-tbl td{text-align:left;padding:11px 10px;border-bottom:.5px solid rgba(20,20,20,.25);vertical-align:top}
.scale-tbl th{font-family:var(--mono);font-weight:400;font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;opacity:.6}
.scale-tbl td:first-child{font-family:var(--serif);font-size:18px}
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
t.textContent=cur.dataset.name;for(var i=0;i<m.length;i++)m[i].className=i<n?'on':'';p.classList.add('on');}
else if(cur===e.target){p.classList.remove('on');cur=null;}});},{rootMargin:'-45% 0px -45% 0px'});
document.querySelectorAll('.lvl[data-level]').forEach(function(s){io.observe(s);});})();</script>
"""


def card(k, idx):
    brand, item, price_, url, copy, spec = P[k]
    fr = FRN[k]
    so = "sold out" in price_
    label = H.unescape(f"{brand} {item}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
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
            f'<div class="product-spec"><span class="shade"><i style="background:{SWATCH[SHADE.get(k, "Black")]}"></i>{SHADE.get(k, "Black")}</span> &middot; {spec}</div>'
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
    n, slug, name, maker, (bg, fg, ac), adds, price, kicker, quote, ids = L
    dark = False
    bg, fg, ac = "transparent", "inherit", "#2D4A2B"  # same page background for every section
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    lo, made = MATERIALS[n], MADE[n]
    return (f'\n<div class="lvl{" dark" if dark else ""}" id="{slug}" data-level="{n}" data-name="{name}" style="--bg:{bg};--fg:{fg};--ac:{ac}">\n'
            f'  <div class="lvl-head"><div class="lvl-body">\n'
            f'    <div class="lvl-k">{len(ids)} pieces</div>\n'
            f'    <h2>{name}</h2><div class="lvl-maker">{maker}</div>\n'
            f'    <p>{kicker}</p>\n'
            f'    <div class="lvl-spec"><div><b>Price</b>{price}</div><div><b>Fabric</b>{lo}</div><div><b>Makers</b>{made}</div></div>\n'
            f'  </div></div>\n'
            + (f'  <div class="pull-quote" style="margin:8px auto 32px"><div class="pull-quote-inner">&ldquo;{quote[0]}&rdquo;'
               f'<span class="pull-quote-attr">&mdash; {quote[1]}</span></div></div>\n' if quote else '') +
            f'  <section class="products">\n    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n  </section>\n</div>\n'), n0 + len(ids)


def table():
    rows = []
    for n, slug, name, maker, _c, adds, price, *_ in LEVELS:
        rows.append(f'<tr><td><a href="#{slug}" style="border-bottom:1px solid currentColor">{name}</a></td><td>{len(LEVELS[n-1][9])}</td>'
                    f'<td>{price}</td><td class="hide-m">{MATERIALS[n]}</td></tr>')
    return ('\n<section class="products" style="padding-top:56px">\n  <h2 class="products-hdr" id="at-a-glance">The Edit at a Glance</h2>\n'
            '  <table class="scale-tbl"><thead><tr><th>Section</th><th>Pieces</th><th>Price</th><th class="hide-m">Fabrics</th></tr></thead><tbody>\n'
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
    <span>The Edit &middot; Six sections, head to toe</span><span class="dot"></span>
    <span>{N} pieces &middot; prices checked December 15, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{H.escape(HERO_ALT)}" fetchpriority="high" /></div></div>
"""
    body += TAKE.replace("@@N@@", str(N)).replace("@@B@@", str(BRANDS))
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
