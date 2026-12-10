"""Liste les textes anglais encore à traduire pour une langue : python3 tools/i18n/export.py es [filtre]
Sortie : un bloc « @@ id » par texte, suivi du texte anglais (à remplacer par sa traduction)."""
import sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(root / 'tools')); sys.path.insert(0, str(root / 'tools' / 'i18n'))
import segments as S
import importlib.util
spec = importlib.util.spec_from_file_location('b', root / 'tools' / 'build_i18n.py')
src = (root / 'tools' / 'build_i18n.py').read_text(encoding='utf-8').replace('\nbuild()\n', '\n')
b = {'__file__': str(root / 'tools' / 'build_i18n.py'), '__name__': 'x'}; exec(compile(src, 'build_i18n', 'exec'), b)
lang = sys.argv[1]; flt = sys.argv[2] if len(sys.argv) > 2 else ''
have = b['load'](lang); seen = set()
for p in b['en_pages']():
    r = b['rel'](p)
    if flt and flt not in r: continue
    for k in S.keys(p.read_text(encoding='utf-8')):
        i = b['sid'](k)
        if i in have or i in seen: continue
        seen.add(i); print(f'@@ {i}  [{r}]\n{k}\n')
