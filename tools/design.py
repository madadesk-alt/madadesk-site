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
i = s.index('</style>')
s = s[:i] + START + '\n' + css.strip() + '\n' + END + '\n' + s[i:]
idx.write_text(s, encoding='utf-8')
print('design v2 ok')
