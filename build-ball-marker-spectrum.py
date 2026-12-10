#!/usr/bin/env python3
"""build-ball-marker-spectrum.py — How intricate should a ball marker be? Six levels, 10 December 2026. Cloned from build-winter-earth-tones.py.
Lenny: "a post exploring how intricate a ball marker can and should be from most simple to most involved ... Kraken golf, Swell, Omen golf,
matchstick ... Hatch Golf, to super lux like doubloongolf.com" -> options sheet (ball-marker-options.html, 143) -> "build it let's do a cool
format where the complexity increases as we proceed". Picks = my 28 starred, plus six sold-out Hatch markers for the drop level (Lenny: "section 3 looks thin, let's add some of the sold out options"); Matchstick's
Flaming Coffee Mug swapped for Iced Coffee (the mug is a Big Step Coffee listing, not Matchstick's own).
FORMAT: each level gets darker (paper -> near-black with gold), a six-segment meter, and a cumulative list of what the level adds.
FACTS: research/ball-markers/<brand>.json, each store's own product pages read December 9, 2026 (Omen in AUD; USD from its own storefront
where it gave one, otherwise ~0.677). Quotes are verbatim from those JSON files with their sources.
PHOTOS: each maker's own (research/ball-markers/frame.py). No Doubloon "_gemini" files or templated fairway composites.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "How Intricate Should a Golf Ball Marker Be? Six Levels"
DESC = ("Six levels of golf ball marker, from a $20 enamel Putterade to a $2,700 meteorite coin: Matchstick, Swell Marks, Hatch, "
        "Kraken, Omen and Doubloon.")
H1 = "How Intricate Should a Ball Marker Be? Six Levels, $20 to $2,700"
BC = "The Ball Marker Scale"
SLUG = "how-intricate-should-a-golf-ball-marker-be"
IMG = "/images/ball-markers"
DATE = "2026-12-10"
FRN = json.loads((ROOT / "research/ball-markers/frames.json").read_text())

# id: (brand, name, price, url, copy, spec)
P = {
 "MA4": ("Matchstick Golf", "Cash Stack", "$20", "https://matchstickgolf.com/products/cash",
         "A banded stack of hundreds in enamel on black nickel. The joke lands before your partner reads the line.", "Enamel &middot; magnetic &middot; matchbox"),
 "MA6": ("Matchstick Golf", "Putterade", "$20", "https://matchstickgolf.com/products/putterade",
         "A late-90s sports-drink bottle in eight flavors. Matchstick lists it at 6 grams and 2mm thick.", "Enamel &middot; 6g &middot; 2mm"),
 "MA8": ("Matchstick Golf", "Old Fashioned", "$20", "https://matchstickgolf.com/products/old-fashioned",
         "Dane Delgado says the early drafts were plainer, &ldquo;without the smoke billowing off the cigar.&rdquo; The detail that got added is the cigar.", "Enamel &middot; hand painted"),
 "MA9": ("Matchstick Golf", "Devil Horns", "$20", "https://matchstickgolf.com/products/devil-horns",
         "A gloved hand throwing the horns, in white, yellow, pink, blue, orange and black and gold.", "Enamel &middot; six colors"),
 "MA14": ("Matchstick Golf", "Skeleton Key", "$20", "https://matchstickgolf.com/products/skeleton-key",
          "Part of a limited Astoria set marking the 40th anniversary of a piece of Oregon history. Still a flat enamel key.", "Enamel &middot; limited"),
 "MA15": ("Matchstick Golf", "Iced Coffee", "$20", "https://matchstickgolf.com/products/iced-coffee",
          "A to-go iced coffee with the straw in, drawn in a few flat colors.", "Enamel &middot; hand painted"),
 "SW2": ("Swell Marks", "Coronado", "$65", "https://swellmarks.com/products/coronado",
         "Brass, laser engraved in deep relief with a wave pattern, then given a blue-green patina and polished back by hand. Swell says four elements are hidden in the waves.", "Brass &middot; 32mm &middot; 19g"),
 "SW5": ("Swell Marks", "Mavericks", "$75", "https://swellmarks.com/products/mavericks",
         "Hammered and torch-colored stainless steel. The back is a relief map of the seafloor at Mavericks, built from real depth data. $150 as a three-marker set with Pipeline and Trestles.", "Stainless &middot; 38mm &middot; two sides"),
 "SW13": ("Swell Marks", "Retro Sunrise", "$65", "https://swellmarks.com/products/retro-sunrise",
          "Several colors worked into the engraved recesses by hand, cured, then sanded flush. The back is engraved away to leave raised lettering.", "Brass &middot; 32mm &middot; 19.8g"),
 "SW15": ("Swell Marks", "Good Bones", "$65", "https://swellmarks.com/products/good-bones",
          "A shaka engraved deep into brass, filled with surfboard resin and worked back by hand. Sea Glass, Deep Ocean or Sunset.", "Brass + resin &middot; 20.3g"),
 "SW18": ("Swell Marks", "Trestles", "$65", "https://swellmarks.com/products/trestles",
          "Solid copper with a cobblestone texture, torched and sanded. The back is left unsealed so it patinas in your pocket.", "Copper &middot; 32mm &middot; 20g"),
 "SW21": ("Swell Marks", "Weathered Glass", "$65", "https://swellmarks.com/products/weathered-glass",
          "Brass with a resin stringer down the middle like a surfboard, a satin finish and a paisley back.", "Brass + resin &middot; 20.1g"),
 "HA10": ("Hatch Golf", "Electric Brass &amp; Navy", "$65 &middot; sold out", "https://www.hatchgolf.com/products/eleggtric-brass-steel-blue-ball-marker",
          "Hatch&rsquo;s Electric egg, CNC milled from 360 brass with a navy fill, shipped in a tin.", "Brass &middot; CNC milled"),
 "HA39": ("Hatch Golf", "Ramses Sugar Skull", "$85 &middot; sold out", "https://www.hatchgolf.com/products/pre-order-ramses-ball-marker",
          "Milled brass with the skull painted in by hand, made with Legacy Golf Goods. Sold as a pre-order, like most Hatch drops.", "Brass &middot; hand painted"),
 "HA8": ("Hatch Golf", "Raw Copper Electric Egg", "$65 &middot; sold out", "https://www.hatchgolf.com/products/raw-copper-electric-egg-marker",
         "The Electric egg milled from copper and left bare: no paint, no fill. The plainest marker in this level, and still a CNC part.", "Copper &middot; CNC milled"),
 "HA49": ("Hatch Golf", "Electric Shamrock", "$85 &middot; sold out", "https://www.hatchgolf.com/products/electric-shamrock-ball-marker",
          "A four-leaf clover milled from stainless and brass and painted green by hand.", "Stainless + brass &middot; hand painted"),
 "HA48": ("Hatch Golf", "Electric Swirl Peach", "$85 &middot; sold out", "https://www.hatchgolf.com/products/electric-peach-ball-marker",
          "A milled stainless peach with a hand-painted orange swirl and a green leaf.", "Stainless &middot; hand painted"),
 "HA58": ("Hatch Golf", "Drainage Dept.", "$95 &middot; sold out", "https://www.hatchgolf.com/products/copy-of-hatch-awesome-mix-vol-1-marker-1",
          "A manhole cover milled from raw carbon steel. Hatch says it will develop &ldquo;a rusty, raw, and gritty patina with every round.&rdquo;", "Carbon steel &middot; 1.25in"),
 "KR1": ("Kraken Golf", "Rotor", "$89", "https://www.krakengolf.com/products/rotor-golf-ball-marker-black-oxide-carbon-steel-kraken-golf",
         "A drilled disc-brake rotor in black oxide carbon steel, sold as &ldquo;built to patina.&rdquo; The plainest thing Kraken makes, and already a machined object.", "Carbon steel &middot; 20g"),
 "KR3": ("Kraken Golf", "Machiya", "$99", "https://www.krakengolf.com/products/machiya-the-house-mark-stainless-steel",
         "An open-frame house cut from stainless, no logo and no engraving. &ldquo;The tool paths are left on the face exactly as the mill drew them. Ten grams.&rdquo;", "Stainless &middot; 10g"),
 "KR4": ("Kraken Golf", "Here Be", "$99", "https://www.krakengolf.com/products/here-be-titanium-puzzle-ball-marker",
         "A titanium puzzle piece colored blue, gold and black by laser, not paint. You get one of six pieces of a sea chart, at random.", "Titanium &middot; 1 of 6"),
 "KR11": ("Kraken Golf", "The Octopus Coin", "$129", "https://www.krakengolf.com/products/the-octopus-coin-copper",
          "Solid copper with a raised kraken over a blackened field and a scalloped edge. At 35 grams, it weighs three and a half Machiyas.", "Copper &middot; 35g"),
 "KR13": ("Kraken Golf", "Nacre", "$149", "https://www.krakengolf.com/products/nacre-golf-ball-marker",
          "Stainless steel set with natural abalone shell, the kraken mark raised over it. No two shells match.", "Stainless + abalone &middot; 22g"),
 "KR14": ("Kraken Golf", "The Awakening", "$169", "https://www.krakengolf.com/products/the-awakening-timascus-golf-ball-marker",
          "Timascus, layered titanium, heat-colored by hand with no dyes or plating. A kraken and a tall ship on the front; the kraken cut clean through on the back.", "Timascus &middot; 18g"),
 "OM3": ("Omen Golf", "Hole In One", "A$130 (~$88)", "https://omen.golf/products/hole-in-one-commemorative-marker",
         "Solid brass with a deep-engraved pattern. Omen engraves the back with your name, date, course, hole and yardage, and sends a proof first.", "Brass &middot; 4mm &middot; personalized"),
 "OM5": ("Omen Golf", "Ace of Spades", "A$165 (~$112)", "https://omen.golf/products/ace-of-spades-hole-in-one-edition-personalised",
         "A brass playing card tumbled 12 hours, given a gunmetal patina, with a steel or copper ace inlaid. Up to three initials on the back.", "Brass + inlay &middot; 38 x 26mm"),
 "OM11": ("Omen Golf", "Ryukyu Crest", "A$180 (~$122)", "https://omen.golf/products/ryukyu-crest-ball-marker-as",
          "Machined from raw brass bar with the tool paths left in, patinated and brushed back by hand, with a red inlay. Numbered, 50 pieces.", "Brass &middot; 41g &middot; /50"),
 "OM14": ("Omen Golf", "Midnight Marigold, Second Bloom", "A$230 (~$156) &middot; sold out", "https://omen.golf/products/mm-second-bloom-ti",
          "Solid titanium torched by hand, so no two come out the same color, with a deep-engraved floral skull and steel inlays on both sides. Numbered.", "Titanium &middot; 38mm &middot; numbered"),
 "OM15": ("Omen Golf", "Suicide King", "A$245 (~$166) &middot; sold out", "https://omen.golf/products/suicide-king-304",
          "A king of hearts machined in layers from 8mm stainless bar, with a brass crown and red resin hearts. At 61 grams, Omen calls it its heaviest marker to date. Edition of 52.", "Stainless + brass + resin &middot; 61g &middot; /52"),
 "OM17": ("Omen Golf", "Vault Relic 2077", "A$295 (~$199)", "https://omen.golf/products/2077-vault-relic-disk",
          "Aluminum and patinated brass with an acrylic window you swap with a hex key. Comes in a case with three spare windows. Edition of 77.", "Aluminum + brass &middot; 46g &middot; /77"),
 "DO1": ("Doubloon Golf", "The Phantom", "$79", "https://doubloongolf.com/products/the-phantom",
         "Forged carbon fiber in a tungsten ring. The cheapest way into Doubloon, and it still ships with a stand and a signed card.", "Tungsten + carbon &middot; 30mm"),
 "DO8": ("Doubloon Golf", "The Ocean Currents", "$119", "https://doubloongolf.com/products/the-ocean-currents",
         "Natural abalone set in titanium; $159 in tungsten. Put it next to Kraken&rsquo;s Nacre and you can see two ways to set the same shell.", "Titanium + abalone"),
 "DO30": ("Doubloon Golf", "The Colossus", "$325", "https://doubloongolf.com/products/the-colossus",
          "A slice of Aletai meteorite in titanium, showing the crosshatched crystal pattern iron meteorites form as they cool.", "Titanium + meteorite"),
 "DO36": ("Doubloon Golf", "The Majesty", "$600", "https://doubloongolf.com/products/the-majesty",
          "Black titanium with an X of 21 lab-grown diamonds and one more set in the corner.", "Black titanium + 22 diamonds"),
 "DO45": ("Doubloon Golf", "The Rex Premier", "$1,000", "https://doubloongolf.com/products/the-rex-premier",
          "Black dinosaur bone with a band of raw 22K Alaskan gold nuggets through it. Listed down from $1,300.", "Dinosaur bone + 22K gold"),
 "DO49": ("Doubloon Golf", "The Eminence", "$2,700", "https://doubloongolf.com/products/the-eminence",
          "Solid tungsten, Gibeon meteorite from Namibia and a 14K gold alignment line. The most expensive marker we found.", "Tungsten + meteorite + 14K gold"),
}

# n, slug, level name, maker line, colors (bg, fg, accent), adds, price, kicker, quote, ids
LEVELS = [
 (1, "flat-art", "Flat Art", "Matchstick Golf &middot; Portland", ("#F4F1EA", "#141414", "#2D4A2B"),
  ["Stamped shape", "Enamel color", "Hand painted", "Magnet"], "$20",
  "Dane Delgado started Matchstick in 2021 after losing a favorite marker. The rules haven&rsquo;t changed since: small, flat, a drawing in oven-cured enamel, a magnet, a matchbox. Almost everything is $20.",
  ("They shouldn&rsquo;t be large, chunky, ostentatious objects to brag about.", "Matchstick Golf, 2021"),
  ["MA6", "MA4", "MA8", "MA9", "MA15", "MA14"]),
 (2, "hand-finished", "Hand-Finished", "Swell Marks &middot; Coronado, California", ("#E9E2D3", "#141414", "#2D4A2B"),
  ["Deep relief engraving", "Patina &amp; torch color", "Resin filled by hand", "A second side"], "$65&ndash;$75",
  "Nick, a Navy oceanographer, makes these in his garage in Coronado. A laser cuts the art; everything after that is by hand: patina, torch color, surfboard resin worked into the recesses and sanded back. Most are 32mm and about 20 grams, and the backs are designed too.",
  ("The goal isn&rsquo;t a flawless factory finish. It&rsquo;s character, depth, and craftsmanship.", "Swell Marks"),
  ["SW13", "SW15", "SW2", "SW18", "SW21", "SW5"]),
 (3, "the-drop", "The Drop", "Hatch Golf &middot; Brighton, Michigan", ("#D3C9B3", "#141414", "#2D4A2B"),
  ["CNC milled", "Hand-painted fill", "Limited drops"], "$65&ndash;$95, when you can get one",
  "Sean Farrell designs Hatch&rsquo;s markers and partner shops mill them. They come out in small drops and pre-orders, and every marker on the Hatch store was sold out when we checked. At this level, part of the cost is timing.",
  ("I loved customizing my golf equipment to my style and wanted to create one-of-a-kind designs.", "Sean Farrell, Hatch Golf, 2023"),
  ["HA8", "HA10", "HA49", "HA48", "HA39", "HA58"]),
 (4, "machined", "The Machined Object", "Kraken Golf &middot; Acushnet, Massachusetts", ("#3B4A3A", "#EFE8D8", "#D8C79A"),
  ["Solid billet", "Cut-through shapes", "Shell &amp; stone inlays", "Heat-colored metal"], "$89&ndash;$169",
  "Marc Cordeira runs Kraken alone, with the mill twenty feet from his kitchen. Every piece is milled from solid metal, and the detail moves from the paint into the shape: cut-through frames, raised relief, inlaid shell, titanium colored by heat.",
  ("Every item I make is crafted to be used on the course&mdash;not just admired on a shelf.", "Marc Cordeira, Kraken Golf"),
  ["KR1", "KR3", "KR4", "KR11", "KR13", "KR14"]),
 (5, "numbered", "The Numbered Edition", "Omen Golf &middot; Melbourne", ("#232B25", "#EDE6D6", "#D9B06A"),
  ["Numbered runs", "Your name engraved", "Moving parts", "Its own case"], "~$88&ndash;$199",
  "Mark Ruitenberg spent 27 years as a designer before Omen, and every marker is made in his Melbourne workshop. Most are numbered editions of 50 to 77. They are bigger, heavier and more layered than anything above, and some have parts you can take off.",
  ("people don&rsquo;t buy complexity. They buy clarity.", "Mark Ruitenberg, Omen Golf, 2026"),
  ["OM3", "OM5", "OM11", "OM14", "OM15", "OM17"]),
 (6, "jewelry", "Jewelry", "Doubloon Golf &middot; Utah", ("#101310", "#F1EADB", "#C9A44C"),
  ["Meteorite &amp; dinosaur bone", "Solid gold", "Set diamonds", "Signed card &amp; stand"], "$79&ndash;$2,700",
  "Doubloon is built on Lashbrook Designs, a jeweler, and uses the same techniques it uses for fine jewelry: a 30mm coin of tungsten or titanium set with whatever has the best story. Every marker ships with a stand, a signed authentication card and a year of free replacement if you lose it.",
  ("We don&rsquo;t use materials because they&rsquo;re available. We use them because they have stories.", "Doubloon Golf"),
  ["DO1", "DO8", "DO30", "DO36", "DO45", "DO49"]),
]
N = sum(len(l[9]) for l in LEVELS)

TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>A ball marker has one job: sit behind your ball on the green while you clean it. A coin does that. So does a tee. And yet independent makers have turned it into one of the most designed objects in the bag, from $20 enamel drawings to a $2,700 coin of meteorite and gold.</p>
    <p><strong>How this works.</strong> We put six makers on a scale from simplest to most involved. Each level adds something: color, hand finishing, milling, rare materials, numbered editions, gemstones. The page gets darker as the markers get more serious. The meter on each level shows how far up the scale you are.</p>
    <p><strong>What we were looking for.</strong> Not the most expensive marker, the right amount of marker. The question running through the post is one Matchstick raised in its first blog post in 2021: how big and how showy should a ball marker be?</p>
    <p><strong>What is in here.</strong> @@N@@ markers from six makers, checked on each maker&rsquo;s own store on December 9, 2026. Omen prices in Australian dollars; we show the US price its store gave, or an estimate. Hatch was sold out across the board, so its level is a look at what you missed.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">The Details</div>
      <div class="sidebar-detail"><span class="l">Levels</span><span>6</span></div>
      <div class="sidebar-detail"><span class="l">Markers</span><span>@@N@@</span></div>
      <div class="sidebar-detail"><span class="l">Makers</span><span>6</span></div>
      <div class="sidebar-detail"><span class="l">Range</span><span>$20&ndash;$2,700</span></div>
      <div class="sidebar-detail"><span class="l">Our pick</span><span>Kraken Machiya, $99</span></div>
      <div class="hashtags">
        <span class="hashtag">#BallMarker</span>
        <span class="hashtag">#GolfAccessories</span>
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
    <h2 class="products-hdr" id="how-intricate">So, How Intricate Should It Be?</h2>
    <p><strong>Small enough to disappear.</strong> Every maker on this list, at every price, agrees on one thing: a marker should not get in anyone&rsquo;s way. Matchstick wrote it into its first post. Kraken&rsquo;s Machiya is ten grams and &ldquo;disappears in a pocket until you need it.&rdquo; Even Doubloon&rsquo;s $2,700 coin is 30mm across. The detail can go up; the footprint should not.</p>
    <p><strong>Detail you can feel, not just see.</strong> The jump that matters is between Level 1 and Level 2. A flat enamel drawing is a joke you get once. A deep-cut, hand-finished brass coin changes in your pocket and feels different in your hand every time you pull it out. That is why our pick is Kraken&rsquo;s Machiya: no logo, no paint, ten grams of stainless with the tool marks left in, $99.</p>
    <p><strong>Past that, it&rsquo;s a different object.</strong> Omen&rsquo;s numbered pieces and Doubloon&rsquo;s meteorite and diamonds are closer to a watch than a ball marker. Nothing wrong with that, and Omen&rsquo;s founder said it best: &ldquo;more detail doesn&rsquo;t necessarily create more value.&rdquo; Buy the top levels as something to keep, not something to lose on the 14th green.</p>
    <p>For more, see <a href="/drops/10-indie-ball-marker-brands-worth-knowing">ten more indie ball marker brands</a>, our <a href="/drops/brand-to-know-matchstick-golf">Matchstick Golf profile</a>, <a href="/drops/swell-marks-hinotori-studio-grain-indie-golf-brands">Swell Marks, Hinotori and Studio Grain</a>, and <a href="/drops/7-divot-tools-actually-worth-carrying">the Divot Tool Edit</a>.</p>
  </div>
</section>
"""
FAQ = [
 ("What can you use as a golf ball marker?", "Under the Rules of Golf, almost any small artificial object can mark your ball, including a tee or a coin. The markers in this post run from about 30 to 38mm at their longest and a few millimeters thick, so they lie flat and stay out of other players' lines."),
 ("What is the most expensive ball marker in this post?", "Doubloon Golf's The Eminence at $2,700: solid tungsten, Gibeon meteorite from Namibia and a 14K gold alignment line. Prices were checked on December 9, 2026."),
 ("Why are some ball markers so expensive?", "Material and hand work. A $20 Matchstick marker is enamel on stamped metal. A $65 Swell Marks coin is laser engraved and then patinated and resin-filled by hand. Kraken and Omen mill from solid metal in small numbered runs, and Doubloon sets meteorite, gold and diamonds the way a jeweler sets a ring."),
]
HERO_ALT = "Six Swell Marks ball markers on dark leather: Pipeline, Trestles and Mavericks with the Know the Break coins in brass, torch-colored copper and engraved stainless"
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
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} ball marker &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    nav = ""
    if len(fr) > 1:
        dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
        nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
               f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>')
    tag = '<div class="so-tag">Sold out</div>' if so else ""
    link = "See the archive &#8599;" if so else "Shop &#8599;"
    return (f'<div class="product-card{" so" if so else ""}" id="p-{idx}" data-frames="{len(fr)}"><div class="product-gallery">'
            f'<div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body">{tag}<div class="product-brand">{brand}</div>'
            f'<div class="product-name">{item} &middot; {price_}</div>'
            f'<div class="product-spec">{spec}</div>'
            f'<div class="product-desc">{copy}</div>'
            f'<a href="{url}" target="_blank" rel="noopener" class="product-link">{link}</a></div></div>')


SHORT, EMPTY = ", when you can get one", ""


SCALE_ALT = [
 "A gloved hand holding a Matchstick Golf Devil Horns enamel ball marker",
 "A Swell Marks Trestles copper ball marker on a green beside a golf ball",
 "A Hatch Golf hand-painted worm ball marker on turf below a golf ball",
 "A Kraken Golf Rotor carbon steel ball marker in an open palm",
 "The back of an Omen Golf Ryukyu Crest marker, engraved 44/50",
 "A Doubloon Golf Ocean Currents abalone ball marker on a putter head on the green",
]


def scale_row():
    tiles = []
    for (n, slug, name, maker, _c, adds, price, *_), alt in zip(LEVELS, SCALE_ALT):
        mk = H.unescape(maker).split(" · ")[0]
        tiles.append(f'  <a href="#{slug}"><img src="{IMG}/scale-{n}.jpg" alt="{H.escape(alt)}" loading="lazy" />'
                     f'<span class="sn">{n:02d}</span><span class="st">{name}</span>'
                     f'<span class="sp">{H.escape(mk)} &middot; {price.replace(SHORT, EMPTY)}</span></a>')
    return ('\n<section class="products" style="padding-top:40px">\n  <div class="drop-tag grass">The Scale</div>\n'
            '  <h2 class="products-hdr" id="the-scale">Six Levels, Simplest to Most Involved</h2>\n'
            '  <p class="cat-kicker"><strong>One from each level, in hand or on the green</strong>Tap a photo to jump to its level.</p>\n'
            '  <div class="scale-row">\n' + "\n".join(tiles) + '\n  </div>\n</section>\n')


def level(L, n0, seen):
    n, slug, name, maker, (bg, fg, ac), adds, price, kicker, (q, qby), ids = L
    dark = n >= 4
    meter = "".join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(6))
    chips = "".join(f'<span>{a}</span>' for a in seen) + "".join(f'<span class="new">{a}</span>' for a in adds)
    seen.extend(adds)
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    lo = {1: "Flat enamel", 2: "Brass, copper, steel", 3: "Brass, stainless", 4: "Steel, copper, titanium, Timascus", 5: "Brass, aluminum, steel", 6: "Tungsten, titanium, gold, stone"}[n]
    made = {1: "Stamped, filled, painted", 2: "Laser, then by hand", 3: "Milled by partner shops", 4: "Milled by one man", 5: "Milled, numbered, assembled", 6: "Set like fine jewelry"}[n]
    return (f'\n<div class="lvl{" dark" if dark else ""}" id="{slug}" data-level="{n}" data-name="{name}" style="--bg:{bg};--fg:{fg};--ac:{ac}">\n'
            f'  <div class="lvl-head"><div class="lvl-num">{n:02d}</div><div class="lvl-body">\n'
            f'    <div class="lvl-k">Level {n} of 6 &middot; {len(ids)} markers</div>\n'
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
    <span>The Edit &middot; Six makers, simplest to most involved</span><span class="dot"></span>
    <span>{N} markers &middot; prices checked December 9, 2026</span>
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
    txt = txt.replace("10-indie-ball-marker-brands-worth-knowing", "").replace("7-divot-tools-actually-worth-carrying", "")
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
