# madadesk.agency

Site statique de MADADESK, déployé automatiquement sur Hostinger à chaque modification de la branche main.

- Pages métiers : `python3 tools/build_pages.py`
- Version anglaise : `python3 tools/build_en.py`
- Blog : ajouter un article dans `tools/blog.py`, puis `python3 tools/build_blog.py` (met aussi à jour sitemap.xml)

Le dossier `tools/` n'est pas accessible depuis le web (tools/.htaccess).
