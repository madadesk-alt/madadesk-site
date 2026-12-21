"""Ajoute la couche de finitions graphiques (tools/design_v2.css) à la fin du <style> de index.html.
Lancé en premier par le workflow : les pages de service, le blog et les versions traduites reprennent
ce <style>, donc toutes les pages en profitent. Les couleurs ne sont pas modifiées. Idempotent."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
idx = root / 'index.html'
s = idx.read_text(encoding='utf-8')
css = (root / 'tools' / 'design_v2.css').read_text(encoding='utf-8')
START, END = '/* design-v2:start */', '/* design-v2:end */'
s = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', '', s, flags=re.S)
s = s.replace('<link rel="preload" href="/fonts/work-sans-var.woff2" as="font" type="font/woff2" crossorigin>\n', '')
# Service « Architecte IA » ajouté à la liste des services de l'accueil (21/12/2026)
ARCHI = ('      <div class="service"><h3>Architecte IA</h3><p>On conçoit l\'ensemble de votre système IA : quels outils et quels agents utiliser, '
         'comment ils se connectent à vos logiciels et à vos données, qui valide quoi. Vous recevez un plan clair, puis on le met en place si vous le souhaitez.</p></div>\n')
if 'Architecte IA</h3>' not in s:
    s = re.sub(r'(      <div class="service"><h3><a href="/avis-clients/">Satisfaction client et avis</a></h3>.*?</div>\n)', lambda m: m.group(1) + ARCHI, s, count=1, flags=re.S)
i = s.index('</style>')
s = s[:i] + START + '\n' + css.strip() + '\n' + END + '\n' + s[i:]
idx.write_text(s, encoding='utf-8')
print('design v2 ok')
