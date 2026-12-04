import re, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
home = (root/'index.html').read_text(encoding='utf-8')
css = re.search(r'<style>.*?</style>', home, re.S).group(0)
js = re.search(r'<script>\n\(function\(\)\{.*?</script>', home, re.S).group(0)
# adapt shared script: checklist prefill wording + drop language switch block
js = js.replace('"Ce qui me prend du temps :\\n"', 'window.CHECK_PREFIX')
js = js.replace('"Chacune de ces tâches peut tourner sans vous."', 'window.CHECK_EMPTY')
js = re.sub(r'  /\* Sélecteur de langue.*?\n  \}\);\n\n', '', js, flags=re.S)

PAGES = {
 'assistant-virtuel': dict(
   title="Assistant virtuel pour dirigeants, PME et indépendants | MADADESK",
   desc="Emails, agenda, relances, saisie, recherches, réseaux sociaux : un assistant MADADESK s'en occupe, avec l'aide de l'IA et une relecture humaine. Audit gratuit, sans engagement.",
   prefix="Ce que j'aimerais déléguer :\\n", empty="Chacune de ces tâches peut être prise en charge sans vous.",
 ),
 'support-client': dict(
   title="Support client externalisé : emails, chats, réseaux et avis | MADADESK",
   desc="Emails, chats, WhatsApp, réseaux sociaux et avis : l'équipe MADADESK répond à vos clients 24h/24, avec l'aide de l'IA et une relecture humaine avant chaque envoi. Audit gratuit.",
   prefix="Ce qui déborde aujourd'hui :\\n", empty="Chacune de ces tâches peut être prise en charge sans vous.",
 ),
}
import sys; sys.path.insert(0, str(root/'tools'))
from metiers import M
# Titres allongés pour Bing (« titre trop court ») ; prioritaires sur metiers.py
TITRES = {
 'community-management': "Community management, modération et e-réputation | MADADESK",
 'facturation-relances': "Facturation et relance des impayés pour PME et indépendants | MADADESK",
}
for m in M:
    PAGES[m['slug']] = dict(title=TITRES.get(m['slug'], m['title']), desc=m['desc'], prefix=m['prefix'].replace('"','\\"')+'\\n', empty="Chacune de ces tâches peut être prise en charge sans vous.")
NAV = [('assistant-virtuel','Assistant virtuel'),('support-client','Support client')] + [(m['slug'], m['nav']) for m in M]
def footer(cur):
    links = ''.join(f'\n      <a href="/{s}/">{n}</a>' for s,n in NAV if s!=cur)
    links += '\n      <a href="/blog/">Blog</a>'
    return f'''<footer class="footer">
  <div class="wrap" style="flex-direction:column;align-items:flex-start">
    <nav aria-label="Nos services"><a href="/">Accueil</a>{links}
    </nav>
    <div style="display:flex;flex-wrap:wrap;gap:var(--s2) var(--s4);justify-content:space-between;width:100%">
    <span>© <span id="year">2026</span> MADADESK</span>
    <nav aria-label="Informations légales">
      <a href="/mentions-legales/">Mentions légales</a>
      <a href="/cgv/">CGV</a>
      <a href="/confidentialite/">Confidentialité</a>
      <a href="mailto:contact@madadesk.agency">Contact</a>
    </nav>
    </div>
  </div>
</footer>'''
for slug, p in PAGES.items():
    body = (root/'tools/pages'/f'{slug}.body.html').read_text(encoding='utf-8') if (root/'tools/pages'/f'{slug}.body.html').exists() else (root/'tools/pages'/'assistant.body.html').read_text(encoding='utf-8')
    body = body.replace('<!--FOOTER-->', footer(slug))
    # Lien Blog dans le menu du haut (liens internes vers les articles)
    body = body.replace('        <a href="#faq">FAQ</a>\n      </nav>', '        <a href="#faq">FAQ</a>\n        <a href="/blog/">Blog</a>\n      </nav>', 1)
    faq = re.findall(r'<button class="faq-q"[^>]*>(.*?)<span.*?<div class="faq-a"[^>]*><p>(.*?)</p>', body, re.S)
    ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q.strip(),"acceptedAnswer":{"@type":"Answer","text":a.strip()}} for q,a in faq]}
    url = f"https://madadesk.agency/{slug}/"
    head = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:image" content="https://madadesk.agency/og-image.jpg">
<meta property="og:locale" content="fr_FR">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Work+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
{css}
</head>
<body>
'''
    pre = f'<script>window.CHECK_PREFIX="{p["prefix"]}";window.CHECK_EMPTY="{p["empty"]}";</script>\n'
    out = root/slug/'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(head + body + pre + js + '\n</body>\n</html>\n', encoding='utf-8')
    print(out, out.stat().st_size, len(faq), 'FAQ')
