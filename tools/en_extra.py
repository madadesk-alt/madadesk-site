"""Traductions anglaises ajoutées après build_en.py (lancé par build_blog.py, avant les versions ES/IT/RU).
Sert aux ajouts récents de l'accueil qui ne sont pas dans la table de build_en.py."""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
PAIRS = [
    ("On conçoit l'ensemble de votre système IA : quels outils et quels agents utiliser, comment ils se connectent à vos logiciels et à vos données, qui valide quoi. Vous recevez un plan clair, puis on le met en place si vous le souhaitez.",
     "We design your whole AI setup: which tools and agents to use, how they connect to your software and data, and who approves what. You get a clear plan, and we can put it in place if you want."),
    ("<h3>Architecte IA</h3>", "<h3>AI architect</h3>"),
]
p = root / 'en' / 'index.html'
if p.exists():
    s = p.read_text(encoding='utf-8')
    for fr, en in PAIRS:
        s = s.replace(fr, en).replace(fr.replace("'", "&#x27;"), en)
    p.write_text(s, encoding='utf-8')
