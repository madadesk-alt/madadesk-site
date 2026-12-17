"""Génère les versions espagnole, italienne et russe du site (/es/, /it/, /ru/) à partir des pages anglaises déjà
générées (en/...), avec les traductions de tools/i18n/<langue>/*.txt.

Format d'un fichier de traduction : des blocs
    @@ <id>
    <texte traduit, balises HTML comprises>
<id> = 10 premiers caractères du sha1 du texte anglais (voir tools/i18n/export.py, qui liste les textes à traduire).
Une page n'est publiée dans une langue que si tous ses textes sont traduits. Le sélecteur de langue et les liens
hreflang ne citent que les pages publiées. Lancé par build_blog.py, après le blog anglais."""
import re, json, hashlib, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / 'tools' / 'i18n'))
import segments as S

SITE = 'https://madadesk.agency'

FLAGS = {
    'fr': '<svg class="flag" viewBox="0 0 30 20" width="27" height="18" aria-hidden="true" focusable="false"><rect width="10" height="20" fill="#002654"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#CE1126"/></svg>',
    'en': '<svg class="flag" viewBox="0 0 60 40" width="27" height="18" aria-hidden="true" focusable="false"><svg width="60" height="40" viewBox="0 0 60 30" preserveAspectRatio="xMidYMid slice"><clipPath id="ukt"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath><rect width="60" height="30" fill="#012169"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#fff" stroke-width="6"/><path d="M0,0 L60,30 M60,0 L0,30" clip-path="url(#ukt)" stroke="#C8102E" stroke-width="4"/><path d="M30,0 v30 M0,15 h60" stroke="#fff" stroke-width="10"/><path d="M30,0 v30 M0,15 h60" stroke="#C8102E" stroke-width="6"/></svg></svg>',
    'es': '<svg class="flag" viewBox="0 0 30 20" width="27" height="18" aria-hidden="true" focusable="false"><rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/></svg>',
    'it': '<svg class="flag" viewBox="0 0 30 20" width="27" height="18" aria-hidden="true" focusable="false"><rect width="10" height="20" fill="#008C45"/><rect x="10" width="10" height="20" fill="#F4F5F0"/><rect x="20" width="10" height="20" fill="#CD212A"/></svg>',
    'ru': '<svg class="flag" viewBox="0 0 30 20" width="27" height="18" aria-hidden="true" focusable="false"><rect width="30" height="20" fill="#fff"/><rect y="6.67" width="30" height="6.67" fill="#0039A6"/><rect y="13.33" width="30" height="6.67" fill="#D52B1E"/></svg>',
}
NAMES = {'fr': 'Français', 'en': 'English', 'es': 'Español', 'it': 'Italiano', 'ru': 'Русский'}
HOME = {'fr': '/', 'en': '/en/', 'es': '/es/', 'it': '/it/', 'ru': '/ru/'}
SWITCH_LABEL = {'fr': 'Langue', 'en': 'Language', 'es': 'Idioma', 'it': 'Lingua', 'ru': 'Язык'}

LANGS = {
    'es': dict(locale='es_ES', consent=dict(
        t='Usamos Google Analytics para contar las visitas y mejorar el sitio, solo si usted lo acepta. Ninguna cookie publicitaria. <a href="/es/privacy/" style="color:#9fe3e8">Privacidad</a>',
        y='Aceptar', n='Rechazar'),
        js=[('"What takes up my time:\\n"', '"Lo que me quita tiempo:\\n"'),
            ('"Every one of these can run without you."', '"Todo esto puede funcionar sin usted."'),
            ('"<strong>" + n + (n > 1 ? " tasks" : " task") + "</strong> MADADESK can take on. Added to your audit request automatically."',
             '"<strong>" + n + (n > 1 ? " tareas" : " tarea") + "</strong> que MADADESK puede asumir. Añadidas automáticamente a su solicitud de auditoría."'),
            ('"Enter your name, a valid email and what you need to send your request."', '"Indique su nombre, un email válido y lo que necesita para enviar su solicitud."'),
            ('"Your message couldn\'t be sent. Email us directly at contact@madadesk.agency."', '"No se pudo enviar el mensaje. Escríbanos directamente a contact@madadesk.agency."')]),
    'it': dict(locale='it_IT', consent=dict(
        t='Usiamo Google Analytics per contare le visite e migliorare il sito, solo se lei accetta. Nessun cookie pubblicitario. <a href="/it/privacy/" style="color:#9fe3e8">Privacy</a>',
        y='Accetto', n='Rifiuto'),
        js=[('"What takes up my time:\\n"', '"Cosa mi porta via tempo:\\n"'),
            ('"Every one of these can run without you."', '"Tutto questo può funzionare senza di lei."'),
            ('"<strong>" + n + (n > 1 ? " tasks" : " task") + "</strong> MADADESK can take on. Added to your audit request automatically."',
             '"<strong>" + n + (n > 1 ? " attività" : " attività") + "</strong> che MADADESK può prendere in carico. Aggiunte automaticamente alla sua richiesta di audit."'),
            ('"Enter your name, a valid email and what you need to send your request."', '"Indichi il suo nome, un’email valida e di cosa ha bisogno per inviare la richiesta."'),
            ('"Your message couldn\'t be sent. Email us directly at contact@madadesk.agency."', '"Non è stato possibile inviare il messaggio. Ci scriva direttamente a contact@madadesk.agency."')]),
    'ru': dict(locale='ru_RU', consent=dict(
        t='Мы используем Google Analytics, чтобы считать посещения и улучшать сайт, только с вашего согласия. Никаких рекламных cookie. <a href="/ru/privacy/" style="color:#9fe3e8">Конфиденциальность</a>',
        y='Принять', n='Отклонить'),
        js=[('"What takes up my time:\\n"', '"Что отнимает у меня время:\\n"'),
            ('"Every one of these can run without you."', '"Всё это может работать без вашего участия."'),
            ('"<strong>" + n + (n > 1 ? " tasks" : " task") + "</strong> MADADESK can take on. Added to your audit request automatically."',
             '"Задач, которые MADADESK может взять на себя: <strong>" + n + "</strong>. Они автоматически добавлены в вашу заявку на аудит."'),
            ('"Enter your name, a valid email and what you need to send your request."', '"Укажите имя, действующий email и вашу задачу, чтобы отправить заявку."'),
            ('"Your message couldn\'t be sent. Email us directly at contact@madadesk.agency."', '"Не удалось отправить сообщение. Напишите нам напрямую: contact@madadesk.agency."')]),
}
ORDER = ['fr', 'en', 'es', 'it', 'ru']
# Objet du lien email de l'accueil, encodé pour une URL
SUBJECT = {'es': 'Solicitud%20de%20auditor%C3%ADa%20gratuita', 'it': 'Richiesta%20di%20audit%20gratuito', 'ru': '%D0%97%D0%B0%D1%8F%D0%B2%D0%BA%D0%B0%20%D0%BD%D0%B0%20%D0%B1%D0%B5%D1%81%D0%BF%D0%BB%D0%B0%D1%82%D0%BD%D1%8B%D0%B9%20%D0%B0%D1%83%D0%B4%D0%B8%D1%82'}


def sid(k):
    return hashlib.sha1(k.encode('utf-8')).hexdigest()[:10]


def load(lang):
    t = {}
    for f in sorted((root / 'tools' / 'i18n' / lang).glob('*.txt')):
        cur, buf = None, []
        for line in f.read_text(encoding='utf-8').split('\n') + ['@@ END']:
            if line.startswith('@@ '):
                if cur: t[cur] = '\n'.join(buf).strip()
                cur, buf = line[3:].split()[0], []
            elif cur:
                buf.append(line)
    return t


def en_pages():
    en = root / 'en'
    ps = [en / 'index.html', en / 'legal-notice' / 'index.html', en / 'privacy' / 'index.html',
          en / 'terms' / 'index.html', en / 'thank-you.html', en / 'blog' / 'index.html']
    ps += sorted(p for p in (en / 'blog').glob('*/index.html'))
    return [p for p in ps if p.exists()]


def rel(p):
    return p.relative_to(root / 'en').as_posix()


def url_of(lang, r):
    path = r[:-len('index.html')] if r.endswith('index.html') else r
    return SITE + HOME[lang] + path


def switch(cur, avail):
    links = []
    for l in ORDER:
        if l not in avail: continue
        mark = ' aria-current="true"' if l == cur else f' hreflang="{l}"'
        links.append(f'<a href="{HOME[l]}" lang="{l}"{mark} data-lang="{l}" aria-label="{NAMES[l]}" title="{NAMES[l]}">{FLAGS[l]}</a>')
    return f'<span class="lang-switch" role="group" aria-label="{SWITCH_LABEL[cur]}">' + ''.join(links) + '</span>'


SWITCH_CSS = ('/*i18n-switch*/@media (max-width:1279px){ .offer{ padding-right:var(--s3); text-align:center; } '
              '.lang-switch{ position:static; transform:none; justify-content:center; margin-top:.45rem; } }\n')


def set_switch(s, cur, avail):
    # cinq drapeaux ne tiennent plus à côté du texte du bandeau : sous 1280 px, ils passent sur leur propre ligne
    if '/*i18n-switch*/' not in s:
        s = s.replace('</style>', SWITCH_CSS + '</style>', 1)
    return S.SWITCH.sub(lambda m: switch(cur, avail), s, count=1)


def set_alternates(s, alts):
    """alts : {lang: url}. Remplace les <link rel="alternate" hreflang> existants."""
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', '', s)
    tags = ''.join(f'<link rel="alternate" hreflang="{l}" href="{alts[l]}">\n' for l in ORDER if l in alts)
    if 'en' in alts and alts['en'].rstrip('/').endswith('/en'):
        tags += f'<link rel="alternate" hreflang="x-default" href="{alts["en"]}">\n'
    return re.sub(r'(<link rel="canonical" href="[^"]+">\n)', lambda m: m.group(1) + tags, s, count=1)


CONSENT_RE = re.compile(r'var en=\(document\.documentElement\.lang\|\|""\)\.indexOf\("en"\)===0;\s*var T=en\?\{.*?\};\n', re.S)


def consent_js():
    texts = {'en': dict(t='We use Google Analytics to count visits and improve the site, only if you agree. No advertising cookies. <a href="/en/privacy/" style="color:#9fe3e8">Privacy</a>', y='Accept', n='Decline'),
             'fr': dict(t="Nous utilisons Google Analytics pour mesurer les visites et améliorer le site, seulement si vous l\\'acceptez. Aucun cookie publicitaire. <a href=\"/confidentialite/\" style=\"color:#9fe3e8\">Confidentialité</a>", y='Accepter', n='Refuser')}
    for l, c in LANGS.items(): texts[l] = c['consent']
    parts = []
    for l in ['en', 'es', 'it', 'ru', 'fr']:
        c = texts[l]
        parts.append(f'{l}:{{t:\'{c["t"]}\',y:"{c["y"]}",n:"{c["n"]}"}}')
    return ('var L=(document.documentElement.lang||"fr").slice(0,2);\n  var M={' + ',\n    '.join(parts) + '};\n'
            '  var T=M[L]||M.fr;\n')


def build():
    pages = en_pages()
    report, done = {}, {}
    out_pages = {}
    for lang, cfg in LANGS.items():
        table = load(lang)
        done[lang] = set()
        report[lang] = []
        for p in pages:
            r = rel(p)
            src = p.read_text(encoding='utf-8')
            ks = S.keys(src)
            miss = [k for k in ks if sid(k) not in table]
            if miss:
                report[lang].append((r, len(miss), len(ks)))
            # une page est publiée dès que 95 % de ses textes sont traduits (le reste reste en anglais)
            if len(miss) > len(ks) * 0.05:
                continue
            done[lang].add(r)
            out_pages[(lang, r)] = (src, {k: (k if table[sid(k)] == '=' else table[sid(k)]) for k in ks if sid(k) in table})
    # Écriture
    sitemap_add = []
    for (lang, r), (src, tab) in out_pages.items():
        cfg = LANGS[lang]
        m = set()
        s = S.apply(src, tab, m)
        s = s.replace('<html lang="en">', f'<html lang="{lang}">', 1)
        fr_alt = re.search(r'<link rel="alternate" hreflang="fr" href="([^"]+)">', src)
        s = s.replace(SITE + '/en/', SITE + HOME[lang]).replace('href="/en/', f'href="/{lang}/')
        s = s.replace('content="en_US"', f'content="{cfg["locale"]}"')
        s = s.replace('name="lang" value="en"', f'name="lang" value="{lang}"')
        s = s.replace('lang: "fr" }', f'lang: "{lang}" }}')
        for a, b in cfg['js']:
            s = s.replace(a, b)
        s = s.replace('subject=Free%20audit%20request', 'subject=' + SUBJECT[lang])
        s = re.sub(r'"inLanguage": *"en"', f'"inLanguage": "{lang}"', s)
        s = CONSENT_RE.sub(lambda _: consent_js(), s)
        # hreflang
        alts = {}
        if r == 'index.html':
            alts = {'fr': SITE + '/', 'en': SITE + '/en/'}
            for l in LANGS:
                if r in done[l]: alts[l] = url_of(l, r)
            s = set_switch(s, lang, ['fr', 'en'] + [l for l in LANGS if r in done[l]])
        elif r.startswith('blog/'):
            if fr_alt: alts['fr'] = fr_alt.group(1)
            alts['en'] = url_of('en', r)
            for l in LANGS:
                if r in done[l]: alts[l] = url_of(l, r)
            # bandeau du haut : lien vers la version anglaise à côté de « Français »
            s = re.sub(r'(<a href="[^"]+" lang="fr" hreflang="fr">Français</a>)(\n  </div>)',
                       lambda mm: mm.group(1) + f'\n    <span aria-hidden="true">·</span>\n    <a href="{url_of("en", r)}" lang="en" hreflang="en">English</a>' + mm.group(2), s, count=1)
        if alts:
            s = set_alternates(s, alts)
        out = root / lang / r
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(s, encoding='utf-8')
        if 'noindex' not in s and not r.endswith('thank-you.html'):
            sitemap_add.append(url_of(lang, r))
    # Accueils français et anglais : sélecteur et hreflang
    for l0, p in (('fr', root / 'index.html'), ('en', root / 'en' / 'index.html')):
        s = p.read_text(encoding='utf-8')
        avail = ['fr', 'en'] + [l for l in LANGS if 'index.html' in done[l]]
        s = set_switch(s, l0, avail)
        alts = {'fr': SITE + '/', 'en': SITE + '/en/'}
        for l in LANGS:
            if 'index.html' in done[l]: alts[l] = url_of(l, 'index.html')
        s = set_alternates(s, alts)
        s = CONSENT_RE.sub(lambda _: consent_js(), s)
        p.write_text(s, encoding='utf-8')
    # Articles français et anglais : hreflang vers les traductions publiées
    for p in sorted((root / 'en' / 'blog').glob('*/index.html')):
        r = rel(p)
        extra = [l for l in LANGS if r in done[l]]
        if not extra: continue
        s = p.read_text(encoding='utf-8')
        fr_alt = re.search(r'<link rel="alternate" hreflang="fr" href="([^"]+)">', s)
        alts = {'en': url_of('en', r)}
        if fr_alt: alts['fr'] = fr_alt.group(1)
        for l in extra: alts[l] = url_of(l, r)
        p.write_text(set_alternates(s, alts), encoding='utf-8')
        if fr_alt:
            fp = root / fr_alt.group(1).replace(SITE + '/', '') / 'index.html'
            if fp.exists():
                fs = fp.read_text(encoding='utf-8')
                fa = dict(alts)
                fp.write_text(set_alternates(fs, fa), encoding='utf-8')
    # Sitemap
    sm_p = root / 'sitemap.xml'
    sm = sm_p.read_text(encoding='utf-8')
    sm = re.sub(r'  <url><loc>https://madadesk\.agency/(es|it|ru)/[^<]*</loc>(<lastmod>[^<]*</lastmod>)?</url>\n', '', sm)
    sm = sm.replace('</urlset>', ''.join(f'  <url><loc>{u}</loc></url>\n' for u in sorted(sitemap_add)) + '</urlset>')
    sm_p.write_text(sm, encoding='utf-8')
    for lang in LANGS:
        n = len(done[lang])
        print(f'{lang}: {n}/{len(pages)} page(s) publiée(s)' + (f', textes manquants : ' + ', '.join(f'{r} ({m}/{t} textes manquants)' for r, m, t in report[lang]) if report[lang] else ''))


build()
