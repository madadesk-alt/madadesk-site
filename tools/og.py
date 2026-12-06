"""Image de partage (Open Graph) og-image.png, 1200 x 630, aux couleurs du site.
Lancé par analytics.py, après toutes les pages.
- Si og-image.png n'existe pas : la dessine (Pillow + police Work Sans, installées à la volée
  pendant le build GitHub). Le robot du build l'enregistre ensuite dans le dépôt.
  Pour la redessiner : supprimer og-image.png à la racine.
- Remplace l'ancienne adresse og-image.jpg (jamais créée) par og-image.png.
- Ajoute og:image et la carte large Twitter/X aux pages qui n'en ont pas (blog FR et EN).
Ne bloque jamais le build : en cas d'erreur, la page reste sans image."""
import os, pathlib, subprocess, sys, tempfile, urllib.request

root = pathlib.Path(__file__).resolve().parent.parent
URL = "https://madadesk.agency/og-image.png"
OUT = root / "og-image.png"
FONT_URL = "https://cdn.jsdelivr.net/npm/@fontsource/work-sans@5.3.1/files/work-sans-latin-{w}-normal.woff2"


def font_file(weight):
    local = os.environ.get("WORK_SANS_DIR")
    if local:
        return f"{local}/work-sans-latin-{weight}-normal.woff2"
    path = pathlib.Path(tempfile.gettempdir()) / f"work-sans-{weight}.woff2"
    if not path.exists():
        urllib.request.urlretrieve(FONT_URL.format(w=weight), path)
    return str(path)


VAR_TTF = "https://raw.githubusercontent.com/google/fonts/main/ofl/worksans/WorkSans%5Bwght%5D.ttf"


def load(ImageFont, weight, size):
    """Work Sans à la graisse voulue : woff2 (fontsource), sinon TTF variable (Google Fonts)."""
    try:
        return ImageFont.truetype(font_file(weight), size)
    except Exception:
        path = pathlib.Path(tempfile.gettempdir()) / "WorkSans-var.ttf"
        if not path.exists():
            urllib.request.urlretrieve(VAR_TTF, path)
        f = ImageFont.truetype(str(path), size)
        f.set_variation_by_axes([weight])
        return f


def draw():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pillow"], check=True)
        from PIL import Image, ImageDraw, ImageFont
    NAVY, TEAL, WHITE, MIST = (19, 52, 83), (44, 177, 188), (255, 255, 255), (198, 214, 228)
    im = Image.new("RGB", (1200, 630), NAVY)
    d = ImageDraw.Draw(im)
    # Carré turquoise avec le « m » du favicon
    x0, y0, s = 90, 165, 300
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=56, fill=TEAL)
    fm = load(ImageFont, 800, 230)
    bb = d.textbbox((0, 0), "m", font=fm)
    d.text((x0 + (s - (bb[2] - bb[0])) / 2 - bb[0], y0 + (s - (bb[3] - bb[1])) / 2 - bb[1]), "m", font=fm, fill=NAVY)
    # Logo texte et accroche
    fw = load(ImageFont, 800, 112)
    tx = 450
    d.text((tx, 170), "mada", font=fw, fill=WHITE)
    d.text((tx + d.textlength("mada", font=fw), 170), "desk", font=fw, fill=TEAL)
    ft = load(ImageFont, 600, 40)
    d.text((tx, 318), "Support client et assistant virtuel", font=ft, fill=WHITE)
    d.text((tx, 370), "L'IA prépare, une personne relit.", font=ft, fill=MIST)
    d.text((tx, 440), "madadesk.agency", font=load(ImageFont, 600, 32), fill=TEAL)
    im.quantize(colors=16, method=Image.MEDIANCUT, dither=Image.NONE).save(OUT, optimize=True)
    print("og: image dessinée", OUT.stat().st_size, "octets")


if not OUT.exists():
    try:
        draw()
    except Exception as e:
        print("og: image non dessinée :", e)

if OUT.exists():
    TAGS = (f'<meta property="og:image" content="{URL}">\n'
            '<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n'
            '<meta name="twitter:card" content="summary_large_image">\n')
    n = 0
    for p in sorted(root.rglob("*.html")):
        if "tools" in p.parts or p.name.startswith("google"):
            continue
        s = p.read_text(encoding="utf-8")
        t = s.replace("https://madadesk.agency/og-image.jpg", URL)
        if 'property="og:image"' not in t and 'property="og:description"' in t:
            i = t.index('property="og:description"')
            j = t.index(">", i) + 1
            if t[j:j + 1] == "\n":
                j += 1
            t = t[:j] + TAGS + t[j:]
        if t != s:
            p.write_text(t, encoding="utf-8")
            n += 1
    print("og:", n, "page(s) mise(s) à jour")
