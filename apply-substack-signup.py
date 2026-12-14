#!/usr/bin/env python3
"""apply-substack-signup.py — more newsletter signups. 14 Dec 2026.

Lenny: "we need to improve newsletter sign ups" -> picked (1) "Subscribe without leaving" and
(2) "More pages + sharper copy".

1. INLINE SUBSCRIBE. Every Substack form on the site (action .../api/v1/free) used to open a new Substack tab.
   A small script now posts the email in the background (fetch, no-cors: Substack's free-signup endpoint takes a
   plain form post) and swaps the form for "You're in. Check your inbox to confirm." If fetch fails outright it
   falls back to the old behaviour (normal submit to a new tab), so nobody is ever left with nothing.
   Substack still sends its own confirmation email.
2. SHARPER COPY, by page type (same box, same style as the end-of-post box from apply-one-footer.py):
     posts        "Get the next one in your inbox."
     brand pages  "Get the next brand we find in your inbox."
     Field Guides "Get the next Field Guide in your inbox."
     About        "Get The Grassy Issue in your inbox."
   small line: "New brands, drops and field notes from Austin. Free, via our Substack."
3. MORE PAGES: the box is added (before the footer) to /field-guide, /about, /brands and every brand page.

Idempotent: replaces its own marked blocks. Dry run by default; --apply writes. Skips research/, held*, drafts/.
RUN AFTER build-brands.py (it is in its CHAIN) and apply-one-footer.py.
"""
import glob, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
APPLY = "--apply" in sys.argv
ACTION = "https://thegrassyissue.substack.com/api/v1/free?nojs=true"
SMALL = "New brands, drops and field notes from Austin. Free, via our Substack."
CSS = ('<style data-tgi="sub-css">.tgi-sub{max-width:1400px;margin:56px auto 0;padding:28px 32px;border-top:.5px solid var(--ink);display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}'
       '.tgi-sub-t{font-family:var(--serif);font-size:22px;line-height:1.25}.tgi-sub-t small{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;opacity:.55;margin-top:6px}'
       '.tgi-sub form{display:flex;flex:0 1 420px;min-width:260px;border:.5px solid var(--ink)}.tgi-sub input{flex:1;min-width:0;padding:12px;border:none;background:transparent;font-family:var(--sans);font-size:14px;color:var(--ink);outline:none}'
       '.tgi-sub button{padding:0 18px;border:none;background:var(--ink);color:var(--paper);font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;cursor:pointer}.tgi-sub button:hover{background:var(--grass)}'
       '@media(max-width:640px){.tgi-sub{padding:24px 20px;margin-top:40px}.tgi-sub-t{font-size:19px}}</style>\n')
DONE_CSS = ('<style data-tgi="sub-done-css">.tgi-sub-done{flex:0 1 420px;min-width:260px;padding:12px 14px;border:.5px solid #2D4A2B;color:#2D4A2B;'
            'font-family:var(--serif);font-size:17px;line-height:1.35}.tgi-sub-done small{display:block;font-family:var(--mono);font-size:9.5px;'
            'letter-spacing:.12em;text-transform:uppercase;opacity:.65;margin-top:4px}</style>\n')
JS = ("<script data-tgi=\"sub-inline\">(function(){document.addEventListener('submit',function(e){var f=e.target;"
      "if(!f||!f.action||f.action.indexOf('substack.com/api/v1/free')<0||f.getAttribute('data-sent'))return;"
      "var i=f.querySelector('input[type=email]');if(!i||!i.value)return;e.preventDefault();f.setAttribute('data-sent','1');"
      "var b=f.querySelector('button');if(b){b.disabled=true;b.textContent='Sending\\u2026';}"
      "var d=new URLSearchParams();d.append('email',i.value.trim());d.append('first_url',location.href);d.append('first_referrer',document.referrer||'');"
      "d.append('current_url',location.href);d.append('current_referrer',document.referrer||'');d.append('source','tgi-site');"
      "fetch(f.action,{method:'POST',mode:'no-cors',body:d}).then(function(){"
      "var m=document.createElement('div');m.className='tgi-sub-done';m.setAttribute('role','status');"
      "m.innerHTML='You\\u2019re in. Check your inbox to confirm.<small>Sent by Substack, from The Grassy Issue</small>';"
      "f.parentNode.replaceChild(m,f);}).catch(function(){f.removeAttribute('data-sent');if(b){b.disabled=false;b.textContent='Subscribe \\u2192';}"
      "f.setAttribute('target','_blank');HTMLFormElement.prototype.submit.call(f);});});})();</script>\n")


def box(title):
    return (f'<!--TGI-SUB--><section class="tgi-sub" aria-label="Newsletter"><div class="tgi-sub-t">{title}<small>{SMALL}</small></div>'
            f'<form action="{ACTION}" method="post" target="_blank" rel="noopener"><input type="email" name="email" placeholder="Your email" required aria-label="Email address" />'
            f'<button type="submit">Subscribe &rarr;</button></form></section><!--/TGI-SUB-->\n')


def title_for(f):
    if f.startswith("brands/") and f != "brands/index.html":
        return "Get the next brand we find in your inbox."
    if f == "brands/index.html":
        return "Get the next brand we find in your inbox."
    if f.startswith("field-guide/"):
        return "Get the next Field Guide in your inbox."
    if f == "about.html":
        return "Get The Grassy Issue in your inbox."
    return "Get the next one in your inbox."


ADD = {"field-guide/index.html", "about.html", "brands/index.html"}
changed = 0
for f in sorted(glob.glob("**/*.html", recursive=True)):
    if f.startswith(("research/", "held", "drafts/")):
        continue
    s = open(f, encoding="utf-8").read()
    n = s
    is_brand = f.startswith("brands/") and "/" not in f[len("brands/"):] and f.endswith(".html")
    want_box = f in ADD or is_brand
    # 3. add the box on pages that never had one (before the footer)
    if want_box and 'class="tgi-sub"' not in n:
        m = re.search(r'<footer\b', n)
        if m:
            n = n[:m.start()] + box(title_for(f)) + n[m.start():]
            if 'data-tgi="sub-css"' not in n and '.tgi-sub{' not in n:
                n = n.replace("</head>", CSS + "</head>", 1)
    # 2. sharper copy in every existing end-of-post / added box
    n = re.sub(r'<div class="tgi-sub-t">.*?</small></div>', f'<div class="tgi-sub-t">{title_for(f)}<small>{SMALL}</small></div>', n, flags=re.S)
    # homepage footer note
    n = n.replace('New posts by email, via our Substack. Or write to', 'New brands, drops and field notes from Austin, free via our Substack. Or write to')
    # 1. inline submit on any page with a Substack form
    if "substack.com/api/v1/free" in n:
        if 'data-tgi="sub-done-css"' not in n:
            n = n.replace("</head>", DONE_CSS + "</head>", 1)
        n = re.sub(r'<script data-tgi="sub-inline">.*?</script>\n?', "", n, flags=re.S)
        n = n.replace("</body>", JS + "</body>", 1) if "</body>" in n else n + JS
    if n != s:
        changed += 1
        if APPLY:
            open(f, "w", encoding="utf-8").write(n)

print(("wrote" if APPLY else "DRY RUN — would change"), changed, "file(s)")
