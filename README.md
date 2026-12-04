# madadesk.agency

Site statique de MADADESK, déployé automatiquement sur Hostinger à chaque modification de la branche main.

- Pages métiers : `python3 tools/build_pages.py`
- Version anglaise : `python3 tools/build_en.py`
- Blog : ajouter un article dans `tools/blog.py` ou un fichier par article dans `tools/posts/`, puis `python3 tools/build_blog.py` (met aussi à jour sitemap.xml)
- Icônes (favicon, apple-touch, manifest) : encodées dans `tools/icons.py`, écrites à la racine par `build_blog.py`
- Pages légales (mentions légales, CGV, confidentialité, en français et en anglais) : `python3 tools/legal.py`

Le dossier `tools/` n'est pas accessible depuis le web (tools/.htaccess).
