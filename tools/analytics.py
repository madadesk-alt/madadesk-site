"""Ajoute la mesure d'audience Google (Google tag GTM-K4W96F4Q) et le bandeau de consentement
à toutes les pages HTML du site. Idempotent : une page déjà équipée est laissée telle quelle.
Lancé automatiquement par .github/workflows/build.yml après les générateurs."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
TAG = "GTM-K4W96F4Q"

HEAD = f'''<!--ga-->
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
(function(){{var c=null;try{{c=localStorage.getItem("md_consent");}}catch(e){{}}
gtag("consent","default",{{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:c==="granted"?"granted":"denied"}});}})();
gtag("js",new Date());
</script>
<script async src="https://www.googletagmanager.com/gtm.js?id={TAG}"></script>
<!--/ga-->'''

BANNER = '''<!--consent-->
<div id="md-consent" role="dialog" aria-live="polite" hidden style="position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:560px;margin:0 auto;background:#10283f;color:#fff;border-radius:12px;padding:16px 18px;box-shadow:0 6px 24px rgba(0,0,0,.25);font:15px/1.5 'Work Sans',system-ui,sans-serif">
<p id="md-consent-text" style="margin:0 0 12px"></p>
<div style="display:flex;gap:10px;flex-wrap:wrap">
<button type="button" id="md-consent-yes" style="background:#2cb1bc;color:#0b2233;border:0;border-radius:8px;padding:8px 16px;font:600 15px 'Work Sans',system-ui,sans-serif;cursor:pointer"></button>
<button type="button" id="md-consent-no" style="background:transparent;color:#fff;border:1px solid #8aa3b8;border-radius:8px;padding:8px 16px;font:600 15px 'Work Sans',system-ui,sans-serif;cursor:pointer"></button>
</div></div>
<script>
(function(){
  var L=(document.documentElement.lang||"fr").slice(0,2);
  var M={en:{t:'We use Google Analytics to count visits and improve the site, only if you agree. No advertising cookies. <a href="/en/privacy/" style="color:#9fe3e8">Privacy</a>',y:"Accept",n:"Decline"},
    es:{t:'Usamos Google Analytics para contar las visitas y mejorar el sitio, solo si usted lo acepta. Ninguna cookie publicitaria. <a href="/es/privacy/" style="color:#9fe3e8">Privacidad</a>',y:"Aceptar",n:"Rechazar"},
    it:{t:'Usiamo Google Analytics per contare le visite e migliorare il sito, solo se lei accetta. Nessun cookie pubblicitario. <a href="/it/privacy/" style="color:#9fe3e8">Privacy</a>',y:"Accetto",n:"Rifiuto"},
    ru:{t:'Мы используем Google Analytics, чтобы считать посещения и улучшать сайт, только с вашего согласия. Никаких рекламных cookie. <a href="/ru/privacy/" style="color:#9fe3e8">Конфиденциальность</a>',y:"Принять",n:"Отклонить"},
    fr:{t:'Nous utilisons Google Analytics pour mesurer les visites et améliorer le site, seulement si vous l\\'acceptez. Aucun cookie publicitaire. <a href="/confidentialite/" style="color:#9fe3e8">Confidentialité</a>',y:"Accepter",n:"Refuser"}};
  var T=M[L]||M.fr;
  var c=null;try{c=localStorage.getItem("md_consent");}catch(e){}
  if(c) return;
  var box=document.getElementById("md-consent");
  document.getElementById("md-consent-text").innerHTML=T.t;
  document.getElementById("md-consent-yes").textContent=T.y;
  document.getElementById("md-consent-no").textContent=T.n;
  function done(v){try{localStorage.setItem("md_consent",v);}catch(e){}
    if(v==="granted"){gtag("consent","update",{analytics_storage:"granted"});}
    box.hidden=true;}
  document.getElementById("md-consent-yes").onclick=function(){done("granted");};
  document.getElementById("md-consent-no").onclick=function(){done("denied");};
  box.hidden=false;
})();
</script>
<!--/consent-->'''

def patch(p):
    s = p.read_text(encoding='utf-8')
    if '<!--ga-->' in s or '<head>' not in s:
        return False
    s = re.sub(r'(<meta charset="utf-8">)', r'\1\n' + HEAD.replace('\\', '\\\\'), s, count=1)
    s = s.replace('</body>', BANNER + '\n</body>', 1)
    p.write_text(s, encoding='utf-8')
    return True

if __name__ == '__main__':
    n = 0
    for p in sorted(root.rglob('*.html')):
        if 'tools' in p.parts or p.name.startswith('google'):
            continue
        if patch(p):
            n += 1
    print(n, 'page(s) équipée(s)')
    import og  # noqa: F401  (image de partage og-image.png sur toutes les pages)
    import indexnow  # noqa: F401  (signale les pages modifiées à Bing via IndexNow)
