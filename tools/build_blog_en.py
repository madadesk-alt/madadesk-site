"""Generates the English blog (/en/blog/ and /en/blog/<slug>/) from tools/posts_en/*.py.
Each file defines POST = dict(slug, fr_slug, date, title, seo_title, desc, intro, service, body, faq).
Also adds Blog to the English home menu, hreflang links between French and English articles,
and the /en/blog/ entries in sitemap.xml. Run by build_blog.py (after the French blog)."""
import re, json, html, pathlib, importlib.util
root = pathlib.Path(__file__).resolve().parent.parent

POSTS = []
for _f in sorted((root / 'tools' / 'posts_en').glob('*.py')):
    _spec = importlib.util.spec_from_file_location('en_' + _f.stem.replace('-', '_'), _f)
    _m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
    POSTS.append(_m.POST)
posts = sorted(POSTS, key=lambda p: p['date'], reverse=True)

# English home menu: Blog between Plans and FAQ
_en = root / 'en' / 'index.html'
_idx = _en.read_text(encoding='utf-8')
_plans = '        <a href="#formules">Plans</a>\n'
_blog = '        <a href="/en/blog/">Blog</a>\n'
if _plans in _idx and _plans + _blog not in _idx:
    _idx = _idx.replace(_blog, '').replace(_plans, _plans + _blog, 1)
    _en.write_text(_idx, encoding='utf-8')

css = re.search(r'<style>.*?</style>', _idx, re.S).group(0)
css = css.replace('</style>', '''
/* Blog */
.article{max-width:70ch;margin:0 auto;padding:var(--s5,3rem) 0}
.article h1{margin:.4em 0 .3em}
.article .lead{font-size:1.15rem}
.article h2{margin:2em 0 .5em}
.article p,.article li{line-height:1.7}
.article ul,.article ol{padding-left:1.3em}
.article li{margin-bottom:.5em}
.post-meta{color:#5b6b7a;font-size:.95rem}
.post-cta{margin:2.5em 0;padding:1.5em;border-radius:12px;background:#f2f6f9}
.post-cta p{margin:0 0 1em}
.post-list{list-style:none;padding:0;max-width:70ch;margin:0 auto}
.post-list li{padding:1.5em 0;border-bottom:1px solid #e3e8ee}
.post-list h2{margin:.2em 0 .4em;font-size:1.35rem;max-width:none}
.post-list a{text-decoration:none}
.post-list a:hover h2{text-decoration:underline}
</style>''')

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
def fdate(d):
    y, m, dd = d.split('-')
    return f"{MONTHS[int(m)-1]} {int(dd)}, {y}"

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="fr" href="{fr_url}">
<meta property="og:type" content="{ogtype}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:locale" content="en_US">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Work+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
{ld}
{css}
</head>
<body>
<div class="topbar">
  <div class="offer" role="region" aria-label="Current offer">
    Free audit, no commitment, by simple form. Reply within 24 hours.
    <a href="/en/#formules">See plans</a>
    <span aria-hidden="true">·</span>
    <a href="{fr_url}" lang="fr" hreflang="fr">Français</a>
  </div>
  <header class="header">
    <div class="wrap">
      <a class="logo" href="/en/" aria-label="MADADESK, home">mada<span>desk</span></a>
      <nav class="nav" aria-label="Navigation">
        <a href="/en/#comment">How it works</a>
        <a href="/en/#formules">Plans</a>
        <a href="/en/blog/"{blog_current}>Blog</a>
        <a href="/en/#faq">FAQ</a>
      </nav>
      <a class="btn btn-primary" href="/en/#rdv">Get my free audit</a>
    </div>
  </header>
</div>
<main>
<div class="wrap">
'''

FOOT = '''</div>
</main>
<footer class="footer">
  <div class="wrap" style="flex-direction:column;align-items:flex-start">
    <nav aria-label="Site"><a href="/en/">Home</a><a href="/en/#formules">Plans</a><a href="/en/blog/">Blog</a></nav>
    <div style="display:flex;flex-wrap:wrap;gap:var(--s2) var(--s4);justify-content:space-between;width:100%">
    <span>© 2026 MADADESK</span>
    <nav aria-label="Legal information">
      <a href="/en/legal-notice/">Legal notice</a>
      <a href="/en/terms/">Terms</a>
      <a href="/en/privacy/">Privacy</a>
      <a href="mailto:contact@madadesk.agency">Contact</a>
    </nav>
    </div>
  </div>
</footer>
</body>
</html>
'''

def ldscript(objs):
    return '\n'.join('<script type="application/ld+json">\n' + json.dumps(o, ensure_ascii=False, indent=1) + '\n</script>' for o in objs)

BASE = "https://madadesk.agency"
for p in posts:
    url = f"{BASE}/en/blog/{p['slug']}/"
    fr_url = f"{BASE}/blog/{p['fr_slug']}/"
    ld = [
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p['title'], "description": p['desc'],
         "datePublished": p['date'], "dateModified": p['date'], "inLanguage": "en",
         "author": {"@type": "Organization", "name": "MADADESK", "url": BASE + "/en/"},
         "publisher": {"@type": "Organization", "name": "MADADESK", "url": BASE + "/en/"},
         "mainEntityOfPage": url},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/en/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/en/blog/"},
            {"@type": "ListItem", "position": 3, "name": p['title'], "item": url}]},
    ]
    faq_html = '\n'.join(f'<h3>{html.escape(q)}</h3>\n<p>{html.escape(a)}</p>' for q, a in p['faq'])
    s_url, s_label = p['service']
    body = f'''<article class="article">
<p class="muted"><a href="/en/">Home</a> / <a href="/en/blog/">Blog</a></p>
<h1>{html.escape(p['title'])}</h1>
<p class="post-meta">Published {fdate(p['date'])} by the MADADESK team · <a href="{fr_url}" lang="fr" hreflang="fr">Lire en français</a></p>
<p class="lead">{html.escape(p['intro'])}</p>
{p['body'].strip()}
<div class="post-cta">
<p><strong>Wondering what you could hand off?</strong> Describe your tasks in the free audit: we reply in writing within 24 hours, no call and no commitment.</p>
<a class="btn btn-primary" href="/en/#rdv">Get my free audit</a>
<p style="margin:1em 0 0"><a href="{s_url}">{s_label}</a></p>
</div>
<h2>Frequently asked questions</h2>
{faq_html}
<p style="margin-top:2.5em"><a href="/en/blog/">← All articles</a></p>
</article>
'''
    out = root / 'en' / 'blog' / p['slug'] / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(HEAD.format(title=html.escape(p['seo_title']), desc=html.escape(p['desc']), url=url, fr_url=fr_url,
                               ogtype='article', ld=ldscript(ld), css=css, blog_current='') + body + FOOT, encoding='utf-8')
    # hreflang on the French article
    fr_file = root / 'blog' / p['fr_slug'] / 'index.html'
    if fr_file.exists():
        t = fr_file.read_text(encoding='utf-8')
        alt = f'<link rel="alternate" hreflang="fr" href="{fr_url}">\n<link rel="alternate" hreflang="en" href="{url}">\n'
        if 'hreflang="en"' not in t:
            t = re.sub(r'(<link rel="canonical"[^>]*>\n)', lambda m: m.group(1) + alt, t, count=1)
            fr_file.write_text(t, encoding='utf-8')
    print(out)

# /en/blog/ index
items = '\n'.join(f'''<li><a href="/en/blog/{p['slug']}/"><span class="post-meta">{fdate(p['date'])}</span>
<h2>{html.escape(p['title'])}</h2></a>
<p>{html.escape(p['desc'])}</p></li>''' for p in posts)
url = BASE + "/en/blog/"
ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "The MADADESK blog", "url": url, "inLanguage": "en",
       "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "url": f"{url}{p['slug']}/", "datePublished": p['date']} for p in posts]}]
body = f'''<section class="article" style="padding-bottom:0">
<p class="muted"><a href="/en/">Home</a> / Blog</p>
<h1>The MADADESK blog</h1>
<p class="lead">Practical advice on handing off your customer service and day-to-day tasks, without losing control.</p>
</section>
<ul class="post-list">
{items}
</ul>
'''
out = root / 'en' / 'blog' / 'index.html'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(HEAD.format(title="Blog: customer service, virtual assistants and delegation | MADADESK",
                           desc="Practical advice on outsourcing customer service, working with a virtual assistant and saving time, from the MADADESK team.",
                           url=url, fr_url=BASE + "/blog/", ogtype='website', ld=ldscript(ld), css=css,
                           blog_current=' aria-current="page"') + body + FOOT, encoding='utf-8')
fr_idx = root / 'blog' / 'index.html'
if fr_idx.exists():
    t = fr_idx.read_text(encoding='utf-8')
    if 'hreflang="en"' not in t:
        alt = f'<link rel="alternate" hreflang="fr" href="{BASE}/blog/">\n<link rel="alternate" hreflang="en" href="{url}">\n'
        t = re.sub(r'(<link rel="canonical"[^>]*>\n)', lambda m: m.group(1) + alt, t, count=1)
        fr_idx.write_text(t, encoding='utf-8')
print(out)

# Sitemap: replace the /en/blog/ entries
sm = (root / 'sitemap.xml').read_text(encoding='utf-8')
sm = re.sub(r'  <url><loc>https://madadesk.agency/en/blog/[^<]*</loc>(<lastmod>[^<]*</lastmod>)?</url>\n', '', sm)
entries = f'  <url><loc>{url}</loc><lastmod>{posts[0]["date"]}</lastmod></url>\n' + ''.join(
    f'  <url><loc>{url}{p["slug"]}/</loc><lastmod>{p["date"]}</lastmod></url>\n' for p in posts)
sm = sm.replace('</urlset>', entries + '</urlset>')
(root / 'sitemap.xml').write_text(sm, encoding='utf-8')
print('sitemap en ok')
