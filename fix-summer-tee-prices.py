#!/usr/bin/env python3
"""fix-summer-tee-prices.py — re-price The Summer Tee Edit against the brands' own stores, 28 Nov 2026.

The post was undated and its prices were from early summer. Checked 28 Nov 2026 (product .js / product pages):
  Kingfisher Getting Worse   $35 -> $40   (S/M left)
  Kingfisher Golfmobile      $30 -> $40   sold out
  Students Still Learning    $54 -> $60   full price ($54 was a markdown)
  Malbon Bermuda (aegean)    $58          sold out (final sale)
  Malbon Bermuda Palms green $68          gone (URL redirects to the archive sale)
  Malbon x Arsham            $68          sold out; real product URL found
  Quiet Golf pocket tee      $55          gone (no tees on the site)
  Manors Logo T-Shirt        $61 -> $59
  Radmor Maxwell             already marked sold out; the only Maxwell tee now is a different
                             ("Nevermind", $65) piece, so it is NOT relinked
  Unchanged at full price: Grass Obsession $52, Gumtree x2 $60, PUMA x Gumtree $55,
  Water When Dry x2 $58 (on clearance, few sizes), Eastside $45 / $55, Radmor Garner $62.
Black Friday sale prices are deliberately not used: they end Dec 1.
Range moves from $30-$68 to $40-$68. Idempotent; dry run by default.
"""
import pathlib, re, sys
P = pathlib.Path(__file__).resolve().parent / "drops/the-summer-tee-edit.html"
SOLD = 'Sold out &middot; Shop the brand &#8599;'

def card_span(h, name):
    i = h.index(f'product-name">{name}')
    return i, h.index('</a>', i)

def set_price(h, old, new):
    return h.replace(f'product-name">{old}<', f'product-name">{new}<') if f'product-name">{old}<' in h else h

def mark_sold(h, name, url=None):
    i, j = card_span(h, name)
    seg = h[i:j]
    seg = re.sub(r'class="product-link">[^<]*$', f'class="product-link">{SOLD}', seg)
    if url:
        seg = re.sub(r'href="[^"?]*\?', f'href="{url}?', seg, count=1)
    return h[:i] + seg + h[j:]

def main(apply_):
    h = P.read_text(encoding="utf-8"); o = h
    for old, new in [("Getting Worse Tee · $35", "Getting Worse Tee · $40"),
                     ("Golfmobile Tee · $30", "Golfmobile Tee · $40"),
                     ("Still Learning Mesh Tee · $54", "Still Learning Mesh Tee · $60"),
                     ("Logo T-Shirt · $61", "Logo T-Shirt · $59")]:
        h = set_price(h, old, new)
    h = mark_sold(h, "Golfmobile Tee")
    h = mark_sold(h, "Bermuda Tee · ")
    h = mark_sold(h, "Bermuda Palms Tee")
    h = mark_sold(h, "Fire At Will Tee", "https://malbon.com/products/arsham-fire-at-will-tee-black")
    h = h.replace("$30 to $68", "$40 to $68").replace("$30–$68", "$40–$68").replace("$30 – $68", "$40 – $68")
    h = h.replace("The range runs from the $30 Kingfisher Golfmobile — white with navy illustrations, limited to 100 units — to",
                  "The range runs from Kingfisher&rsquo;s $40 tees, screen-printed in Dallas in runs of 100, to")
    note = '<p class="cat-kicker tgi-price-check">Prices and stock checked on the brands&rsquo; own stores on November 28, 2026. Several summer pieces have sold out since we first published; we list full prices, not Black Friday markdowns.</p>\n'
    if 'tgi-price-check' not in h:
        k = h.index('<h2 class="products-hdr">The Edit')
        k = h.index('</h2>', k) + len('</h2>\n')
        h = h[:k] + "  " + note + h[k:]
    left = re.findall(r'\$30\b', h)
    if left:
        sys.exit(f"stale $30 left: {len(left)}")
    print(f"  changed: {h != o}; sold-out cards: {h.count(SOLD)}")
    if apply_ and h != o:
        P.write_text(h, encoding="utf-8"); print("  wrote", P.name)
    elif not apply_:
        print("  dry run — pass --apply")

if __name__ == "__main__":
    main("--apply" in sys.argv)
