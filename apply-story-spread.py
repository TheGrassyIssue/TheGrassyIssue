#!/usr/bin/env python3
"""apply-story-spread.py — 19 Dec 2026. Gives recent Brand to Know pages the magazine "story spread" Lenny approved on the
Golf Wang BTK ("think like a magazine designer… much better", then "give this treatment to other recent posts that need
refreshing"). For each page in CONFIG it:
  * lifts The Story paragraphs out of the TGI Take box (Take keeps its own paragraphs and sidebar),
  * re-sets them as their own section after the Take: drop-cap lede + a green call-out + a tall photo beside the text,
    an optional wide photo with an overlapping caption card, then the remaining paragraphs beside an optional small photo,
  * uses 2-3 of the brand's OWN photos not used anywhere else on the site (checked by hash), cropped from research/.
Text is not rewritten: every paragraph is the page's existing, approved Story copy; only the call-out and captions are new,
and they restate facts already on the page. Idempotent: a page that already has <!--TGI-SPREAD--> is skipped.
Run AFTER a page's builder (builders regenerate the old layout), then the usual chain from apply-author onward.
Dry run by default; --apply writes.
"""
import pathlib
import re
import sys

from PIL import Image, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent

CSS = ("<style>/*TGI-SPREAD*/"
 ".sp-spread{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:48px;max-width:1040px;margin:30px auto 0;align-items:start}"
 ".sp-lede{font-size:18px;line-height:1.75;margin:0 0 26px}.sp-lede::first-letter{float:left;font-family:var(--serif);font-size:74px;line-height:.82;color:#2D4A2B;margin:6px 12px 0 0}"
 ".sp-aside{border-top:.5px solid var(--ink);border-bottom:.5px solid var(--ink);padding:16px 0;font-family:var(--serif);font-size:21px;line-height:1.4;color:#2D4A2B;margin:0 0 24px}"
 ".sp-aside span{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink);opacity:.55;margin-bottom:8px}"
 ".sp-body{font-size:16.5px;line-height:1.75;margin:0 0 16px}"
 ".sp-spread.notall{grid-template-columns:1fr;max-width:760px}.sp-tall{margin:0}.sp-tall img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}"
 ".sp-wide{position:relative;max-width:1100px;margin:52px auto 44px}.sp-wide img{width:100%;aspect-ratio:16/7;object-fit:cover;display:block}"
 ".sp-card{position:absolute;left:28px;bottom:-26px;max-width:340px;background:#F4F1EA;border:.5px solid var(--ink);padding:16px 18px;font-family:var(--serif);font-size:17px;line-height:1.45}"
 ".sp-card span{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#2D4A2B;margin-bottom:6px}"
 ".sp-two{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:48px;max-width:1040px;margin:58px auto 0;align-items:start}"
 ".sp-two.solo{grid-template-columns:1fr;max-width:760px;margin-top:36px}.sp-small{margin:0}.sp-small img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}"
 "@media(max-width:820px){.sp-spread{grid-template-columns:1fr;gap:28px}.sp-tall,.sp-small{max-width:440px;margin:0 auto}.sp-wide img{aspect-ratio:4/3}"
 ".sp-card{position:static;max-width:none;border-top:none}.sp-two{grid-template-columns:1fr;gap:24px;margin-top:30px}}"
 "</style>\n")

# slug: dict(tall=(src, fx, fy, alt, caption), wide=(src, fx, fy, alt, card_label, card_text) | None,
#            small=(src, fx, fy, alt, caption) | None, head, kicker=(strong, text), aside=(label, text))
CONFIG = {
 "brand-to-know-52-sundays": dict(
   head="Fifty-Two Chances a Year", kicker=("Built for Sundays", "A group of friends, a standing tee time and a shop that grew out of it."),
   aside=("The math", "52 weeks in a year, so 52 Sundays, and if they&rsquo;re doing it right, a round on every one."),
   tall=("research/52-sundays/img/P22-4.jpg", .5, .5, "A blue 52 Sundays globe ball marker sitting in the grass", "The $10 ball marker"),
   wide=None,
   small=None),
 "brand-to-know-bold-golf": dict(
   head="Four Friends and a Sunday Bag", kicker=("Dublin, 2024", "Two brothers and two friends, a leather bag and a runway."),
   aside=("The bag", "A Sunday bag &ldquo;rebuilt in Italian leather,&rdquo; based on the bags golfers have carried since the early 1900s."),
   tall=("research/bold-golf/ed/bold-story-sunset-group.jpg", .5, .45, "A group of friends in BOLD GOLF knits and jackets standing on a links course at sunset", "The crew at sundown, from BOLD&rsquo;s own photos"),
   wide=None,
   small=("research/bold-golf/ed/casinocreative-24.jpg", .5, .5, "A blue BOLD GOLF jacket laid on a green casino table among cards and chips", "The jacket, from BOLD&rsquo;s casino shoot")),
 "brand-to-know-swannies": dict(
   head="From Golf Sandal to 2,500 Golf Clubs", kicker=("Twin Cities, 2014", "A Kickstarter flip-flop that turned into a polo company."),
   aside=("The pivot", "The sandal didn&rsquo;t sell. The T-shirts made to promote it did."),
   tall=("research/swannies/raw/calder-polo-2.jpg", .5, .3, "A smiling golfer in a light blue Swannies cap and teal printed polo on a course", "The Calder polo, on course"),
   wide=None,
   small=("research/swannies/raw/midas-polo-3.jpg", .5, .5, "A smiling golfer in sunglasses, a teal Swannies cap and a light blue printed Midas polo", "The Midas polo")),
 "brand-to-know-nation-golf-co": dict(
   head="The Smoking Tom&rsquo;s Scramble", kicker=("Indian Wells to San Clemente", "A grandfather&rsquo;s tournament, a grandson&rsquo;s brand."),
   aside=("The grip", "Engle developed the Perfecto&rsquo;s rubber himself and named it for his grandfather&rsquo;s favorite cigar shape."),
   tall=None, wide=None, small=None),  # every unused Nation photo crops off heads; text-only spread
 "brand-to-know-course-maps": dict(
   head="Maps of the Courses You Actually Play", kicker=("Brooklyn, since 2020", "A gift for his dad that became a business."),
   aside=("The idea", "Not Augusta or Pebble: the muni, the small club and the hidden gem you play every week."),
   tall=None,  # home1 is the hero photo; no other unused real photo
   wide=None, small=None),
 "brand-to-know-greyson-clothiers": dict(
   head="From the Polo Floor to the Pack", kicker=("Since 2015", "A Duke golfer, a job at Ralph Lauren and a brand named for his daughter."),
   aside=("The name", "Schaefer named the brand after his first daughter, Greyson."),
   tall=("research/greyson/raw/k23-10", .5, .5, "Close-up of a light blue Greyson knit cardigan with its neck label and a button", "The knit, up close"),
   wide=None,
   small=("research/greyson/raw/k11-15", .5, .5, "Close-up of the collar and buttons of a grey Greyson knit polo", "A knit polo collar")),
 "brand-to-know-briefing-golf": dict(
   lift=[0, 1, 3],
   head="From Gun Case to Golf Bag", kicker=("Tokyo, since 1998", "A Japanese label, an American military factory and a tote based on a gun case."),
   aside=("The pause", "After September 11, 2001, its American factory went entirely to military work. BRIEFING came back in 2003."),
   tall=("research/briefing/life/cut1_0001_e89a121d-493a-4348-a513-8bafc6e668d1.jpg", .5, .3, "A man in a grey coat with a black BRIEFING backpack outside a brick building", "From BRIEFING&rsquo;s own photos"),
   wide=("research/briefing/life/14.jpg", .5, .2, "A BRIEFING store front with bags and clothes on display", "The shops", "Stores in Japan, Taiwan and South Korea, and none in the U.S."),
   small=("research/briefing/life/182A0544.jpg", .45, .5, "A man with a black BRIEFING backpack walking on a grassy coastal hill", "Off the course, from BRIEFING&rsquo;s own photos")),
 "brand-to-know-radmor": dict(
   lift=[0, 1, 3],
   head="Half of Each Name", kicker=("Seattle", "Two college teammates, a denim maker and golf clothes without virgin polyester."),
   aside=("The fiber", "Peruvian Pima cotton and Tencel instead of what Conrad calls an oil-based plastic."),
   tall=("research/radmor/raw/hero-wide", .35, .5, "A man in a cream Radmor knit polo and navy trousers sitting in a wooden chair on a terrace with mountains behind", "From Radmor&rsquo;s own photos"),
   wide=("research/radmor/raw/w-Tindall_2_Shopify_Wide.jpg", .5, .2, "A golfer in a dark Radmor jacket and cap on a tree-lined fairway", "Radmor", "Started by two University of Washington golf teammates."),
   small=None),
 "brand-to-know-penfold-golf": dict(
   lift=[1, 2, 3],
   head="Birmingham, 1927, and Back Again", kicker=("Since 1927", "A ball maker, a war, a long quiet spell and a cheeky email."),
   aside=("The comeback", "Gavin Perrett restarted the brand from his attic in January 2020."),
   tall=None, wide=None, small=None),  # every Penfold lifestyle photo is already on this page or Brought Back
 "brand-to-know-forresters-outerwear": dict(
   head="Rainwear From Portland, Again", kicker=("Portland, Oregon", "A golfer who hated rain delays, a long nap, and a comeback."),
   aside=("The founder", "Fiske Forrester &ldquo;refused to let poor weather ruin a round.&rdquo;"),
   tall=("research/forresters/raw/f10-2", .5, .4, "A man in a navy Forrester&rsquo;s jacket and cream trousers standing on wooden steps in tall dune grass", "From Forrester&rsquo;s own photos"),
   wide=None,
   small=None),  # f22-2 is the same towel shoot as pf22-1
}


def cover(im, fx, fy, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def make_img(src, fx, fy, w, h, out):
    im = Image.open(ROOT / src)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, (232, 226, 214, 255)); bg.alpha_composite(im); im = bg
    im = im.convert("RGB")
    c = cover(im, fx, fy, w, h)
    if max(w / im.width, h / im.height) > 1.05:
        c = c.filter(ImageFilter.UnsharpMask(2, 50, 2))
    c.save(out, quality=86, optimize=True)


def apply_page(slug, cfg, write):
    p = ROOT / f"drops/{slug}.html"
    s = p.read_text(encoding="utf-8")
    redo = "<!--TGI-SPREAD-->" in s
    if redo and not FORCE:
        return f"{slug}: already done (use --force to rebuild the spread)"
    if redo:  # rebuild in place from the spread's own paragraphs
        i = s.index("\n<!--TGI-SPREAD-->"); j = s.index("<!--/TGI-SPREAD-->\n") + len("<!--/TGI-SPREAD-->\n")
        old_sec = s[i:j]
        paras_redo = re.findall(r'<p class="sp-(?:lede|body)">(.*?)</p>', old_sec, re.S)
        s = s[:i] + s[j:]
    m = re.search(r'<link rel="preload" as="image" href="(/images/[^"]+)/hero\.jpg"', s)
    img = m.group(1) if m else None
    assert img, slug
    a = s.index('<section class="products" data-btk="take">')
    b = s.index('</section>', a) + len('</section>')
    take = s[a:b]
    if redo:
        paras, new_take = paras_redo, take
    elif cfg.get("lift"):  # story lives inside the Take: lift these plain <p> paragraphs (by index) out of it
        body_end = take.index("<aside") if "<aside" in take else len(take)
        ps = list(re.finditer(r'\s*<p>(.*?)</p>', take[:body_end], re.S))
        pick = [ps[i] for i in cfg["lift"]]
        paras = [m.group(1) for m in pick]
        new_take = take
        for m in reversed(pick):
            new_take = new_take[:m.start()] + new_take[m.end():]
    else:
        h = re.search(r'\s*<h2 class="products-hdr btk-story-hdr">[^<]*</h2>', take)
        assert h, slug
        end = take.index('</div>', h.end())  # end of the writeup-body
        story = take[h.start():end]
        paras = re.findall(r'<p>(.*?)</p>', story, re.S)
        new_take = take[:h.start()] + "\n  " + take[end:]
    assert len(paras) >= 2, (slug, len(paras))

    d = ROOT / img.lstrip("/")
    files = []
    t = cfg.get("tall")
    if t:
        files.append(("sp-tall.jpg", t[0], t[1], t[2], 1000, 1250))
    if cfg.get("wide"):
        w = cfg["wide"]; files.append(("sp-wide.jpg", w[0], w[1], w[2], 2000, 875))
    if cfg.get("small"):
        sm = cfg["small"]; files.append(("sp-small.jpg", sm[0], sm[1], sm[2], 1000, 1250))

    tall = "" if not t else f'<figure class="sp-tall"><img src="{img}/sp-tall.jpg" alt="{t[3]}" loading="lazy" /><figcaption class="ig-cap">{t[4]}</figcaption></figure>'
    left = (f'<p class="sp-lede">{paras[0]}</p>\n      <p class="sp-aside"><span>{cfg["aside"][0]}</span>{cfg["aside"][1]}</p>\n'
            f'      <p class="sp-body">{paras[1]}</p>')
    rest = paras[2:]
    wide = ""
    if cfg.get("wide"):
        w = cfg["wide"]
        wide = (f'\n  <figure class="sp-wide"><img src="{img}/sp-wide.jpg" alt="{w[3]}" loading="lazy" />'
                f'<div class="sp-card"><span>{w[4]}</span>{w[5]}</div></figure>')
    bottom = ""
    if rest:
        txt = "\n    ".join(f'<p class="sp-body">{x}</p>' for x in rest)
        if cfg.get("small"):
            sm = cfg["small"]
            bottom = (f'\n  <div class="sp-two">\n    <div>{txt}</div>\n    <figure class="sp-small"><img src="{img}/sp-small.jpg" alt="{sm[3]}" loading="lazy" />'
                      f'<figcaption class="ig-cap">{sm[4]}</figcaption></figure>\n  </div>')
        else:
            bottom = f'\n  <div class="sp-two solo">\n    {txt}\n  </div>'
    sec = (f'\n<!--TGI-SPREAD-->\n<section class="products" style="padding-top:52px">\n  <div class="drop-tag grass">The Story</div>\n'
           f'  <h2 class="products-hdr" id="the-story">{cfg["head"]}</h2>\n'
           f'  <p class="cat-kicker"><strong>{cfg["kicker"][0]}</strong>{cfg["kicker"][1]}</p>\n'
           f'  <div class="sp-spread{"" if t else " notall"}">\n    <div>\n      {left}\n    </div>\n    {tall}\n  </div>{wide}{bottom}\n</section>\n<!--/TGI-SPREAD-->\n')
    out = s[:a] + new_take + sec + s[b:]
    if "/*TGI-SPREAD*/" not in out:
        out = out.replace("</head>", CSS + "</head>", 1)
    else:  # keep the CSS current
        out = re.sub(r'<style>/\*TGI-SPREAD\*/.*?</style>\n', lambda _: CSS, out, count=1, flags=re.S)
    bad = [w_ for w_ in ("worth", "genuinely", "honestly", "straightforward", "selling out")
           if re.search(rf"\b{w_}\b", re.sub(r"<[^>]+>", " ", sec), re.I)]
    assert not bad, (slug, bad)
    if write:
        for name in ("sp-tall.jpg", "sp-wide.jpg", "sp-small.jpg"):
            if name not in [f[0] for f in files] and (d / name).exists():
                (d / name).unlink()
        for name, src, fx, fy, W, H in files:
            make_img(src, fx, fy, W, H, d / name)
        p.write_text(out, encoding="utf-8")
    return f"{slug}: {len(paras)} paras, {len(files)} photos{' (written)' if write else ''}"


FORCE = "--force" in sys.argv


def main():
    write = "--apply" in sys.argv
    only = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--only=")]
    for slug, cfg in CONFIG.items():
        if only and slug not in only:
            continue
        print(" ", apply_page(slug, cfg, write))
    if not write:
        print("  dry run — pass --apply")


if __name__ == "__main__":
    main()
