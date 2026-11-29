#!/usr/bin/env python3
"""fix-summer-tee-images.py — re-frame every image in The Summer Tee Edit, 28 Nov 2026 (Lenny: "the summer tee need all
images fixed").

What was wrong: frames were a mix of square, 2:3 and 4:5 crops inside a 4:5 gallery, so square flats were cut at the
sides; most packshots sat on stark white (house rule: stone, never white); Water When Dry's two tees sat on black;
and five galleries led with a flat packshot when the brand's own on-model shot was right behind it.

What this does, from untouched copies saved once in research/summer-tee-edit/orig/:
  - every frame becomes 1000x1250 (4:5), quality 86
  - white/near-white sweeps are remapped to stone (232,226,214) and flats are trimmed and centred, not cropped
  - black sweeps (WWD) are remapped to stone the same way
  - on-model shots are cover-cropped, biased slightly up so heads are not cut
  - LEAD swaps so the first frame is on-model where the brand shot one: Malbon Arsham, Bermuda, Bermuda Palms,
    Radmor Garner, Kingfisher Golfmobile
Idempotent (always rebuilds from orig/). Dry run by default.
"""
import os, shutil, sys
import numpy as np
from PIL import Image

D = 'images/summer-tee-edit/'
ORIG = 'research/summer-tee-edit/orig/'
STONE = np.array((232, 226, 214), float)
W, H = 1000, 1250

# output file  <-  source file (from orig/). Unlisted files map to themselves.
SWAP = {
    'malbon-arsham.jpg': 'malbon-arsham-a2.jpg', 'malbon-arsham-a2.jpg': 'malbon-arsham.jpg',
    'malbon-bermuda.jpg': 'malbon-bermuda-a2.jpg', 'malbon-bermuda-a2.jpg': 'malbon-bermuda.jpg',
    'malbon-bermuda-palms.jpg': 'malbon-bermuda-palms-a2.jpg', 'malbon-bermuda-palms-a2.jpg': 'malbon-bermuda-palms.jpg',
    'radmor-garner.jpg': 'radmor-garner-a4.jpg', 'radmor-garner-a4.jpg': 'radmor-garner.jpg',
    'kingfisher-golfmobile.jpg': 'kingfisher-golfmobile-a3.jpg', 'kingfisher-golfmobile-a3.jpg': 'kingfisher-golfmobile.jpg',
}


def corners(a):
    k = max(4, a.shape[0] // 40)
    return np.concatenate([a[:k, :k].reshape(-1, 3), a[:k, -k:].reshape(-1, 3),
                           a[-k:, :k].reshape(-1, 3), a[-k:, -k:].reshape(-1, 3)])


def to_stone(im):
    """Remap a studio sweep to stone. Returns (image, was_flat).
    White sweeps: the house method (blend pixels close to the sweep toward stone), but measured against a blurred
    estimate of the sweep itself, so a gradient backdrop does not leave a pale box around the product.
    Black sweeps (Water When Dry): flood-fill the black from the border and replace it with flat stone."""
    from PIL import ImageDraw, ImageFilter
    rgb = im.convert('RGB'); a = np.array(rgb).astype(float)
    cs = corners(a); bg = np.median(cs, 0)
    if bg.max() < 40:
        near = a.max(2) < 50
        m = Image.fromarray((near * 255).astype(np.uint8), 'L').copy()  # fromarray shares a read-only buffer
        hgt, wid = near.shape
        for p in [(x, 0) for x in range(0, wid, 15)] + [(x, hgt - 1) for x in range(0, wid, 15)] + \
                 [(0, y) for y in range(0, hgt, 15)] + [(wid - 1, y) for y in range(0, hgt, 15)]:
            if m.getpixel(p) == 255:
                ImageDraw.floodfill(m, p, 128)
        bgm = (np.array(m) == 128).astype(np.uint8) * 255
        f = np.array(Image.fromarray(bgm, 'L').filter(ImageFilter.GaussianBlur(2))).astype(float)[..., None] / 255
        return Image.fromarray((a * (1 - f) + STONE * f).clip(0, 255).astype(np.uint8)), True
    if bg.min() <= 212:   # pale grey studio sweeps count too
        return rgb, False
    # Purely tonal remap, no segmentation: every bright, near-neutral pixel is pulled toward stone in proportion to
    # how bright and how neutral it is. A gradient sweep stays a smooth gradient (no box), there is no halo round
    # white tees, and coloured garments are untouched. White garments read as off-white, as in every other post.
    lum = a.mean(2); sat = a.max(2) - a.min(2)
    w = (np.clip((lum - 160) / 65, 0, 1) ** 1.3 * np.clip(1 - sat / 36, 0, 1))[..., None]
    out = a * (1 - w) + np.clip(a * (STONE / max(bg.mean(), 225)), 0, 255) * w
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)), True


def cover(im, fx=.5, fy=.42):
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))


def fit(im):
    """Square or wide flats: extend the sweep itself (edge-replicate top and bottom) to 4:5, then scale. Never paste
    onto a flat canvas, which shows a seam wherever the sweep is a gradient."""
    a = np.array(im)
    h, w = a.shape[:2]
    need = int(round(w * H / W))
    if h < need:
        top = (need - h) // 2
        a = np.pad(a, ((top, need - h - top), (0, 0), (0, 0)), mode='edge')
    return cover(Image.fromarray(a), fy=.5)


NOSTONE = {'gumtree-lose-your-ball.jpg'}   # outdoor photo: the bright sky is not a sweep


def main(apply_):
    os.makedirs(ORIG, exist_ok=True)
    files = sorted(f for f in os.listdir(D) if f.endswith('.jpg') and ' ' not in f)
    for f in files:
        if not os.path.exists(ORIG + f):
            shutil.copy2(D + f, ORIG + f)
    log = []
    for f in files:
        src = SWAP.get(f, f)
        im, flat = (Image.open(ORIG + src).convert('RGB'), False) if src in NOSTONE else to_stone(Image.open(ORIG + src))
        out = fit(im) if flat else cover(im)
        log.append(f"{f:40s} <- {src:34s} {'flat->stone' if flat else 'cover'}")
        if apply_:
            out.save(D + f, quality=86, optimize=True)
    print("\n".join(log))
    print(f"  {len(files)} frames" + ("" if apply_ else " (dry run — pass --apply)"))


if __name__ == '__main__':
    main('--apply' in sys.argv)
