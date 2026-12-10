"""Vérifie qu'une traduction garde les mêmes balises HTML que l'anglais : python3 tools/i18n/check.py es"""
import sys, re, pathlib, collections
root = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(root / 'tools' / 'i18n'))
import segments as S
src = (root / 'tools' / 'build_i18n.py').read_text(encoding='utf-8').replace('\nbuild()\n', '\n')
b = {'__file__': str(root / 'tools' / 'build_i18n.py'), '__name__': 'x'}; exec(compile(src, 'build_i18n', 'exec'), b)
lang = sys.argv[1]; t = b['load'](lang); en = {}
for p in b['en_pages']():
    for k in S.keys(p.read_text(encoding='utf-8')): en[b['sid'](k)] = k
bad = 0
for i, v in t.items():
    if i not in en: print('id inconnu', i); bad += 1; continue
    if v == '=': continue
    a = collections.Counter(re.findall(r'<[^>]+>', en[i])); c = collections.Counter(re.findall(r'<[^>]+>', v))
    if a != c: print('balises différentes', i, '\n  EN:', en[i][:150], '\n  TR:', v[:150]); bad += 1
    if not v.strip(): print('vide', i); bad += 1
print(lang, len(t), 'traductions,', bad, 'problème(s)')
