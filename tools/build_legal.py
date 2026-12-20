#!/usr/bin/env python3
"""Render the legal pages from tools/legal_content.py using the live header/footer from home.html.
Also rewrites the footer-legal line on every page so the links appear site-wide.
Run: python3 tools/build_legal.py && python3 tools/patch_head.py && python3 tools/build_blog.py
"""
import glob, html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from legal_content import PAGES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
home = open(os.path.join(ROOT, "home.html"), encoding="utf-8").read()
head = re.search(r"<!DOCTYPE html>.*?<body>", home, re.S).group(0)
header = re.search(r"<header class=\"site-header\">.*?</header>", home, re.S).group(0)
footer = re.search(r"<footer class=\"site-footer\">.*?</footer>", home, re.S).group(0)

FOOTER_LEGAL = ('<p class="footer-legal">&copy; 2026 Seven Rivers Psychiatry PLLC. All rights reserved. &middot; '
                '<a href="notice-of-privacy-practices.html">Notice of Privacy Practices</a> &middot; '
                '<a href="privacy.html">Privacy</a> &middot; <a href="terms.html">Terms</a> &middot; '
                '<a href="fees.html#gfe">Good Faith Estimate notice</a> &middot; '
                'This website does not provide medical advice and does not create a doctor-patient relationship.</p>')

def em(t):
    return re.sub(r"\*(.+?)\*", r'<span class="display-em">\1</span>', t)

def body_html(sections):
    out = []
    for heading, items in sections:
        out.append(f"        <h2>{heading}</h2>")
        for it in items:
            if isinstance(it, tuple) and it[0] == "ul":
                out.append("        <ul>" + "".join(f"\n          <li>{x}</li>" for x in it[1]) + "\n        </ul>")
            else:
                out.append(f"        <p>{it}</p>")
    return "\n".join(out)

def render(p):
    h = head
    h = re.sub(r"<title>.*?</title>", f"<title>{p['title']} | Seven Rivers Psychiatry</title>", h, 1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(p["lede"], quote=True)}">', h, 1)
    h = re.sub(r"\n  <!-- srp-head -->.*?<!-- /srp-head -->", "", h, flags=re.S)
    h = re.sub(r"\n  <script type=\"application/ld\+json\">.*?</script>", "", h, flags=re.S)
    hdr = header.replace(' aria-current="page"', "")
    page = f"""{h}
  <div class="crisis-strip" role="note">In crisis? Call or text <a href="tel:988">988</a>, or call <a href="tel:911">911</a>.</div>
  {hdr}

  <main>
    <section class="hero">
      <div class="wrap">
        <p class="eyebrow">{p['eyebrow']}</p>
        <h1>{em(p['h1'])}</h1>
        <p class="lede">{p['lede']}</p>
      </div>
    </section>

    <section class="section" style="padding-top: var(--space-3);">
      <div class="wrap">
        <div class="prose">
{body_html(p['sections'])}
        </div>
      </div>
    </section>
  </main>

  {footer}
  <script src="js/main.js"></script>
</body>
</html>
"""
    page = page.replace(re.search(r'<p class="footer-legal">.*?</p>', page, re.S).group(0), FOOTER_LEGAL)
    with open(os.path.join(ROOT, p["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(page)
    print("built", p["slug"] + ".html")

def patch_footers():
    files = glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "blog", "*.html")) + glob.glob(os.path.join(ROOT, "tools", "*_template.html"))
    for f in files:
        s = open(f, encoding="utf-8").read()
        m = re.search(r'<p class="footer-legal">.*?</p>', s, re.S)
        if not m:
            continue
        rel = "../" if (os.sep + "blog" + os.sep in f or "post_template" in f or "index_template" in f) else ""
        new = FOOTER_LEGAL.replace('href="notice-of', f'href="{rel}notice-of').replace('href="privacy', f'href="{rel}privacy').replace('href="terms', f'href="{rel}terms').replace('href="fees', f'href="{rel}fees')
        if m.group(0) != new:
            open(f, "w", encoding="utf-8").write(s.replace(m.group(0), new))
            print("footer", os.path.relpath(f, ROOT))

if __name__ == "__main__":
    for p in PAGES:
        render(p)
    patch_footers()
