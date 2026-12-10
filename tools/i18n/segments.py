"""Découpe une page HTML en segments de texte à traduire, et les remplace.
Un segment = le contenu d'un bloc « feuille » (p, li, h1-h6, td, th, dt, dd, button, a isolé, title, label, option...),
balises en ligne comprises, ou un nœud de texte isolé ; plus certains attributs et les textes des JSON-LD."""
import re, json, html
from html.parser import HTMLParser

BLOCK = {'p','li','h1','h2','h3','h4','h5','h6','td','th','dt','dd','button','title','label','option','summary',
         'figcaption','blockquote','div','section','article','header','footer','nav','main','ul','ol','dl','table',
         'tr','tbody','thead','form','fieldset','legend','aside','span','a','strong','em','small','textarea','select'}
# balises qui restent DANS un segment
INLINE = {'a','strong','em','b','i','span','br','code','small','abbr','sup','sub','u','mark','time','kbd'}
SKIP = {'script','style','svg','noscript','template'}
ATTRS = {'title','alt','aria-label','placeholder'}
META_NAMES = {'description','og:title','og:description','twitter:title','twitter:description','og:image:alt'}
LETTER = re.compile(r'[A-Za-zÀ-ÿА-я]')

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

class _P(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src
        self.lines = [0]
        for m in re.finditer('\n', src): self.lines.append(m.end())
        self.stack = []   # [tag, inner_start, has_block_child, is_inline]
        self.skip = 0
        self.spans = []   # (start, end) des segments texte (HTML interne)
        self.attrs = []   # (start, end) des valeurs d'attributs
        self.texts = []   # (start, end) de nœuds texte libres
    def off(self):
        l, c = self.getpos(); return self.lines[l-1] + c
    def handle_starttag(self, tag, attrs):
        start = self.off(); raw = self.get_starttag_text(); end = start + len(raw)
        if self.skip or tag in SKIP:
            if tag in SKIP and not raw.endswith('/>'): self.skip += 1
            return
        # attributs
        d = dict(attrs)
        for m in re.finditer(r'\s([a-zA-Z:-]+)="([^"]*)"', raw):
            k = m.group(1)
            if k in ATTRS or (k == 'content' and tag == 'meta' and (d.get('name') in META_NAMES or d.get('property') in META_NAMES)) \
               or (k == 'value' and tag == 'input' and d.get('type') in ('submit','button')):
                if LETTER.search(m.group(2)): self.attrs.append((start + m.start(2), start + m.end(2)))
        if tag in ('br','img','input','meta','link','hr','source','wbr'): return
        inline = tag in INLINE
        if self.stack and not inline: self.stack[-1][2] = True
        if self.stack and inline and self.stack[-1][3] is False: pass
        self.stack.append([tag, end, False, inline, []])
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
    def handle_endtag(self, tag):
        if tag in SKIP:
            if self.skip: self.skip -= 1
            return
        if self.skip: return
        start = self.off()
        # dépile jusqu'à la balise
        while self.stack:
            t, inner, hasblock, inline, kids = self.stack.pop()
            if t == tag:
                if not inline:
                    seg = self.src[inner:start]
                    if not hasblock:
                        if LETTER.search(re.sub(r'<[^>]+>', '', seg)): self.spans.append((inner, start))
                    else:
                        self.texts.extend(kids)
                else:
                    # balise en ligne : ses textes libres remontent au parent
                    if self.stack: self.stack[-1][4].extend(kids); 
                    else: self.texts.extend(kids)
                return
            else:
                # balise non fermée : ses textes remontent
                if self.stack: self.stack[-1][4].extend(kids)
    def handle_data(self, data):
        if self.skip or not LETTER.search(data): return
        s = self.off()
        if self.stack: self.stack[-1][4].append((s, s + len(data)))
        else: self.texts.append((s, s + len(data)))

def _inline_groups(src, p):
    """Dans un bloc qui contient d'autres blocs, regroupe les textes libres contigus."""
    return p.texts

def find(src):
    """Renvoie la liste des (start, end, kind) à traduire ; kind = html | attr | text | json."""
    p = _P(src); p.feed(src); p.close()
    out = [(a, b, 'html') for a, b in p.spans] + [(a, b, 'attr') for a, b in p.attrs] + [(a, b, 'text') for a, b in p.texts]
    # JSON-LD
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', src, re.S):
        base = m.start(1)
        for sm in re.finditer(r'"(name|text|headline|description|alternateName)":\s*"((?:[^"\\]|\\.)*)"', m.group(1)):
            out.append((base + sm.start(2), base + sm.end(2), 'json'))
    # retire les segments contenus dans un autre
    out.sort(key=lambda x: (x[0], -x[1]))
    res, last = [], -1
    for a, b, k in out:
        if a >= last: res.append((a, b, k)); last = b
    return res

def key(src, a, b, kind):
    s = src[a:b]
    if kind == 'json': s = json.loads('"' + s + '"')
    lead = len(s) - len(s.lstrip()); trail = len(s) - len(s.rstrip())
    return norm(s), s[:lead], s[len(s)-trail:] if trail else ''

SWITCH = re.compile(r'<span class="lang-switch".*?</span>', re.S)

FR_ALT = re.compile(r'<link rel="alternate" hreflang="fr" href="([^"]+)">')

def prep(src):
    """Le sélecteur de langue est refait à part : on le vide pour qu'il ne change pas les textes à traduire.
    Les liens vers la version française de la page deviennent « §FR§ », pour que le même texte serve à tous les articles."""
    src = SWITCH.sub('<span class="lang-switch"></span>', src)
    m = FR_ALT.search(src)
    if m: src = src.replace(f'href="{m.group(1)}" lang="fr"', 'href="§FR§" lang="fr"')
    return src

def apply(src, table, missing):
    m = FR_ALT.search(src)
    res = _apply(prep(src), table, missing)
    return res.replace('§FR§', m.group(1)) if m else res

def _apply(src, table, missing):
    segs = find(src)
    out, pos = [], 0
    for a, b, kind in segs:
        k, lead, trail = key(src, a, b, kind)
        if not k or not LETTER.search(re.sub(r'<[^>]+>', '', k)): continue
        t = table.get(k)
        if t is None:
            missing.add(k); continue
        if kind == 'json': rep = json.dumps(t, ensure_ascii=False)[1:-1]
        elif kind == 'attr': rep = t.replace('"', '&quot;')
        else: rep = lead + t + trail
        out.append(src[pos:a]); out.append(rep); pos = b
    out.append(src[pos:])
    return ''.join(out)

def keys(src):
    src = prep(src)
    ks = []
    for a, b, kind in find(src):
        k = key(src, a, b, kind)[0]
        if k and LETTER.search(re.sub(r'<[^>]+>', '', k)) and k not in ks: ks.append(k)
    return ks
