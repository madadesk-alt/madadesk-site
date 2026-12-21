"""Génère /blog/ et /blog/<slug>/ à partir de tools/blog.py, puis met à jour sitemap.xml."""
import re, json, html, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
import runpy; runpy.run_path(str(root / 'tools' / 'en_extra.py'))  # traductions anglaises récentes (accueil)
sys.path.insert(0, str(root / 'tools'))
from blog import POSTS
import icons; icons.write(root)  # favicon et icônes
# Menu du haut de l'accueil : sans « Assistant virtuel » ni « Support client » (10/12/2026)
_home = root / 'index.html'
_h = _home.read_text(encoding='utf-8')
_h2 = _h.replace('        <a href="/assistant-virtuel/">Assistant virtuel</a>\n        <a href="/support-client/">Support client</a>\n        <a href="#comment">', '        <a href="#comment">', 1)
if _h2 != _h: _home.write_text(_h2, encoding='utf-8')
import importlib.util
# Articles supplémentaires : un fichier par article dans tools/posts/ (variable POST)
for _f in sorted((root / 'tools' / 'posts').glob('*.py')):
    _spec = importlib.util.spec_from_file_location(_f.stem.replace('-', '_'), _f)
    _m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
    POSTS = POSTS + [_m.POST]

# Menu de l'accueil : Blog entre Formules et FAQ
_blog = '        <a href="/blog/">Blog</a>\n'
_form = '        <a href="#formules">Formules</a>\n'
_idx = (root / 'index.html').read_text(encoding='utf-8')
if _blog in _idx and _form + _blog not in _idx:
    _idx = _idx.replace(_blog, '', 1).replace(_form, _form + _blog, 1)
    (root / 'index.html').write_text(_idx, encoding='utf-8')

home = (root / 'index.html').read_text(encoding='utf-8')
css = re.search(r'<style>.*?</style>', home, re.S).group(0)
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

MONTHS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
def fdate(d):
    y, m, dd = d.split('-')
    return f"{int(dd)} {MONTHS[int(m)-1]} {y}"

HEAD = '''<!DOCTYPE html>
<html lang="fr">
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
<meta property="og:type" content="{ogtype}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:locale" content="fr_FR">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Work+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
{ld}
{css}
</head>
<body>
<div class="topbar">
  <div class="offer" role="region" aria-label="Offre en cours">
    Audit gratuit et sans engagement, par simple formulaire. Réponse en moins de 24 h.
    <a href="/#formules">Voir les formules</a>
  </div>
  <header class="header">
    <div class="wrap">
      <a class="logo" href="/" aria-label="MADADESK, accueil">mada<span>desk</span></a>
      <nav class="nav" aria-label="Navigation">
        <a href="/#formules">Formules</a>
        <a href="/blog/"{blog_current}>Blog</a>
        <a href="/#faq">FAQ</a>
      </nav>
      <a class="btn btn-primary" href="/#rdv">Demander mon audit gratuit</a>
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
    <nav aria-label="Nos services"><a href="/">Accueil</a><a href="/assistant-virtuel/">Assistant virtuel</a><a href="/support-client/">Support client</a><a href="/blog/">Blog</a></nav>
    <div style="display:flex;flex-wrap:wrap;gap:var(--s2) var(--s4);justify-content:space-between;width:100%">
    <span>© 2026 MADADESK</span>
    <nav aria-label="Informations légales">
      <a href="/mentions-legales/">Mentions légales</a>
      <a href="/cgv/">CGV</a>
      <a href="/confidentialite/">Confidentialité</a>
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

posts = sorted(POSTS, key=lambda p: p['date'], reverse=True)
for p in posts:
    url = f"https://madadesk.agency/blog/{p['slug']}/"
    ld = [
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p['title'], "description": p['desc'],
         "datePublished": p['date'], "dateModified": p['date'], "inLanguage": "fr",
         "author": {"@type": "Organization", "name": "MADADESK", "url": "https://madadesk.agency/"},
         "publisher": {"@type": "Organization", "name": "MADADESK", "url": "https://madadesk.agency/"},
         "mainEntityOfPage": url},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://madadesk.agency/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://madadesk.agency/blog/"},
            {"@type": "ListItem", "position": 3, "name": p['title'], "item": url}]},
    ]
    faq_html = '\n'.join(f'<h3>{html.escape(q)}</h3>\n<p>{html.escape(a)}</p>' for q, a in p['faq'])
    s_url, s_label = p['service']
    body = f'''<article class="article">
<p class="muted"><a href="/">Accueil</a> / <a href="/blog/">Blog</a></p>
<h1>{html.escape(p['title'])}</h1>
<p class="post-meta">Publié le {fdate(p['date'])} par l'équipe MADADESK</p>
<p class="lead">{html.escape(p['intro'])}</p>
{p['body'].strip()}
<div class="post-cta">
<p><strong>Vous voulez savoir ce que vous pourriez déléguer&nbsp;?</strong> Décrivez vos tâches dans l'audit gratuit : on vous répond par écrit en moins de 24 h, sans appel ni engagement.</p>
<a class="btn btn-primary" href="/#rdv">Demander mon audit gratuit</a>
<p style="margin:1em 0 0"><a href="{s_url}">{s_label}</a></p>
</div>
<h2>Questions fréquentes</h2>
{faq_html}
<p style="margin-top:2.5em"><a href="/blog/">← Tous les articles</a></p>
</article>
'''
    out = root / 'blog' / p['slug'] / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(HEAD.format(title=html.escape(p['seo_title']), desc=html.escape(p['desc']), url=url, ogtype='article',
                               ld=ldscript(ld), css=css, blog_current='') + body + FOOT, encoding='utf-8')
    print(out)

# Page /blog/
items = '\n'.join(f'''<li><a href="/blog/{p['slug']}/"><span class="post-meta">{fdate(p['date'])}</span>
<h2>{html.escape(p['title'])}</h2></a>
<p>{html.escape(p['desc'])}</p></li>''' for p in posts)
url = "https://madadesk.agency/blog/"
ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "Le blog MADADESK", "url": url, "inLanguage": "fr",
       "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "url": f"{url}{p['slug']}/", "datePublished": p['date']} for p in posts]}]
body = f'''<section class="article" style="padding-bottom:0">
<p class="muted"><a href="/">Accueil</a> / Blog</p>
<h1>Le blog MADADESK</h1>
<p class="lead">Des conseils concrets pour déléguer votre support client et vos tâches du quotidien, sans perdre la main.</p>
</section>
<ul class="post-list">
{items}
</ul>
'''
out = root / 'blog' / 'index.html'
out.write_text(HEAD.format(title="Blog : support client, assistant virtuel et délégation | MADADESK",
                           desc="Conseils pratiques pour externaliser votre support client, travailler avec un assistant virtuel et gagner du temps, par l'équipe MADADESK.",
                           url=url, ogtype='website', ld=ldscript(ld), css=css, blog_current=' aria-current="page"') + body + FOOT, encoding='utf-8')
print(out)

# Sitemap : on remplace les entrées /blog/ existantes
sm = (root / 'sitemap.xml').read_text(encoding='utf-8')
sm = re.sub(r'  <url><loc>https://madadesk.agency/blog/[^<]*</loc>(<lastmod>[^<]*</lastmod>)?</url>\n', '', sm)
entries = f'  <url><loc>{url}</loc><lastmod>{posts[0]["date"]}</lastmod></url>\n' + ''.join(
    f'  <url><loc>{url}{p["slug"]}/</loc><lastmod>{p["date"]}</lastmod></url>\n' for p in posts)
sm = sm.replace('</urlset>', entries + '</urlset>')
(root / 'sitemap.xml').write_text(sm, encoding='utf-8')
print('sitemap ok')

# Blog anglais (/en/blog/), généré après le blog français
import build_blog_en  # noqa: F401

# Versions espagnole, italienne et russe (/es/, /it/, /ru/), générées depuis les pages anglaises
import build_i18n  # noqa: F401
