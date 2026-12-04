"""IndexNow : signale à Bing (et aux autres moteurs IndexNow) les pages modifiées.
Lancé à la fin de analytics.py, donc après la génération de toutes les pages.
- Écrit le fichier de clé à la racine du site.
- Dans GitHub Actions uniquement : envoie les URL des pages HTML modifiées (git status).
- Si tools/indexnow_all.txt existe : envoie toutes les URL du sitemap, puis supprime ce fichier.
Ne bloque jamais le build : toute erreur est seulement affichée."""
import json, os, pathlib, re, subprocess, urllib.request

KEY = "ac636a355955aea7dca55f97b2c2af13"
HOST = "madadesk.agency"
BASE = f"https://{HOST}"
root = pathlib.Path(__file__).resolve().parent.parent

keyfile = root / f"{KEY}.txt"
if not keyfile.exists() or keyfile.read_text().strip() != KEY:
    keyfile.write_text(KEY, encoding="utf-8")


def changed_urls():
    try:
        out = subprocess.run(["git", "status", "--porcelain"], cwd=root, capture_output=True, text=True, timeout=30).stdout
    except Exception as e:
        print("indexnow: git status impossible:", e)
        return []
    urls = []
    for line in out.splitlines():
        path = line[3:].strip().strip('"')
        if not path.endswith(".html") or path.startswith("tools/") or path.startswith("google"):
            continue
        f = root / path
        if not f.exists():
            continue
        if 'name="robots" content="noindex' in f.read_text(encoding="utf-8", errors="ignore"):
            continue
        if path == "index.html":
            urls.append(BASE + "/")
        elif path.endswith("/index.html"):
            urls.append(f"{BASE}/{path[:-len('index.html')]}")
        else:
            urls.append(f"{BASE}/{path}")
    return urls


def sitemap_urls():
    sm = (root / "sitemap.xml").read_text(encoding="utf-8")
    return re.findall(r"<loc>([^<]+)</loc>", sm)


def submit(urls):
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{BASE}/{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            print("indexnow:", r.status, len(urls), "URL envoyée(s)")
            return True
    except Exception as e:
        print("indexnow: envoi échoué:", e)
        return False


if os.environ.get("GITHUB_ACTIONS") == "true":
    marker = root / "tools" / "indexnow_all.txt"
    urls = changed_urls()
    full = marker.exists()
    if full:
        urls = sorted(set(urls) | set(sitemap_urls()))
    if urls:
        if submit(urls[:10000]) and full:
            marker.unlink()
    else:
        print("indexnow: aucune page modifiée")
