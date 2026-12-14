#!/usr/bin/env python3
"""Refresh the homepage Vibe Board, round 2 (2026-12-13).

SOURCE. Lenny saved 20 pins from his Pinterest board into
~/Desktop/Golf Pics as "TGI inspo 01.jpg" … "TGI inspo 20.jpg". Pinterest
itself can't be fetched (robots), so these files are the source.

WHAT WENT IN — 18 of the 20, replacing the 15 on the board.
WHAT DID NOT:
  08  Rolex clock with the TPC Sawgrass name on it: a watch brand and a
      tournament venue's mark as the whole picture. Same call as round 1's
      Masters wordmark.
  12  Two players walking a sandy hole, but the frame carries Instagram UI on
      three sides ("3/10" counter, profile badge, black bands) and one of the two
      figures is a woman in a tennis skirt (house rule: no women-centred images).
Pin 09 had a "3/4" carousel counter and a mute icon burned in; it is cropped
top and bottom to remove them. Pin 16 had a black band along the bottom and
right edge; cropped off.

Naming keeps the old convention: 8-hex prefix, hyphen, 32-hex hash. With no
pinimg hash available, the hash is the md5 of the source file.
Dry run by default; --apply copies images and rewrites index.html.
"""
import hashlib, os, re, sys
from PIL import Image

SRC = os.path.expanduser("~/Desktop/Golf Pics")
if not os.path.isdir(SRC):  # sandbox mount
    SRC = "/sessions/admiring-pensive-ritchie/mnt/Golf Pics"
DEST = "images/feed"
APPLY = "--apply" in sys.argv

# order matters: on phones only the first 8 show
# (pin no., crop box or None, alt text, overlay caption)
PICKS = [
 (1,  None, "Deep green putting surface with a white flag and bunkers below a wall of pines in low light", "Pin in the shade"),
 (3,  None, "Aerial illustration of tiny golfers and spectators scattered across fairways and white bunkers", "Gallery walk"),
 (13, None, "Golfer in a green outfit mid-swing between tall trees on a misty morning", "Mist swing"),
 (7,  None, "Green folding chairs chained to a post on the lawn in front of a white clubhouse", "Chair spot"),
 (11, None, "Pile of green wooden tees stamped with The Rampant Club in cream lettering", "Tee pile"),
 (15, None, "Narrow fairway path winding through dark rough on an overcast links", "Links path"),
 (19, None, "Sun setting behind a patio umbrella beside a number 1 tee sign", "First tee"),
 (17, None, "Flat illustration of golfers on layered green fairways by the sea with pines and a white bunker", "Drawn hole"),
 (4,  None, "Aerial view of a dark green course with palm trees, a cart and golfers casting long shadows", "From above"),
 (5,  None, "Rows of empty green stadium seats stepping up a grandstand", "Green seats"),
 (6,  None, "Green framed by two tall pine trunks in late afternoon light", "Through the pines"),
 (9,  (0, 95, 735, 900), "Stylized illustration of a lone golfer on a striped green ringed by a dense crowd in orange and pink", "Crowd green"),
 (10, None, "Putting green with a white flag beneath a pile of huge granite boulders and pines", "Boulder green"),
 (14, None, "Yellow flag on a striped green with tall cypress and pine trees under a clear sky", "Yellow flag"),
 (16, (0, 0, 672, 1154), "Painted scene of a green vintage sports car with a golf bag on the roof parked on a palm-lined fairway", "Roof rack"),
 (18, None, "Dark rolling green at dusk with a single yellow flag against a gray sky", "Dusk green"),
 (20, None, "Golfers on a clifftop green above a sandy beach and the ocean", "Sea green"),
 (2,  None, "Shingled clubhouse on the hill above a green ringed by sandy waste bunkers", "Clubhouse hill"),
]
N = len(PICKS)

# gates
assert len({p[0] for p in PICKS}) == N, "duplicate pin"
assert len({p[3] for p in PICKS}) == N, "duplicate caption"
for n, _c, alt, cap in PICKS:
    assert len(cap) <= 18, cap
    assert len(alt) >= 40, alt
    for w in ("worth", "genuinely", "honestly", "straightforward", "colour"):
        assert w not in (alt + cap).lower(), w
assert not {8, 12} & {p[0] for p in PICKS}, "see docstring"

pins = []
for n, crop, alt, cap in PICKS:
    src = os.path.join(SRC, f"TGI inspo {n:02d}.jpg")
    h = hashlib.md5(open(src, "rb").read()).hexdigest()
    name = f"{hashlib.sha1(h.encode()).hexdigest()[:8]}-{h}.jpg"
    if APPLY:
        im = Image.open(src).convert("RGB")
        if crop:
            im = im.crop(crop)
        im.save(os.path.join(DEST, name), quality=88, optimize=True, progressive=True)
    pins.append((f"/{DEST}/{name}", alt, cap))

BLOCK = "".join(f'''    <div class="vibe-pin">
      <img src="{u}" alt="{a}" loading="lazy" />
      <div class="vibe-overlay"><span>{c}</span></div>
    </div>
''' for u, a, c in pins)

s = open("index.html", encoding="utf-8").read()
m = re.search(r'(<section class="vibe-board"[^>]*>.*?<div class="vibe-grid">\n)(.*?)(  </div>\n</section>)', s, re.S)
if not m:
    raise SystemExit("vibe-grid block not found")
old = re.findall(r'src="([^"]+)"', m.group(2))
new = s[:m.start(2)] + BLOCK + s[m.end(2):]
assert new.count('class="vibe-pin"') == N
assert len(re.findall(r'<section class="vibe-board"', new)) == 1
for u, _a, _c in pins:
    assert new.count(f'src="{u}"') == 1, u
if APPLY:
    open("index.html", "w", encoding="utf-8").write(new)
    print(f"vibe board refreshed: {len(old)} pins -> {N}")
else:
    print(f"DRY RUN: would replace {len(old)} pins with {N}")
