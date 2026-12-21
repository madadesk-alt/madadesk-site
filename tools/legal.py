import os
import pathlib; BASE=str(pathlib.Path(__file__).resolve().parent.parent)
# Finitions graphiques communes (tools/design.py) : lancé ici car legal.py est la première étape du build
import runpy; runpy.run_path(str(pathlib.Path(__file__).resolve().parent / 'design.py'))
def ph(t): return f'<span class="ph">[{t}]</span>'
TPL='''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<title>{title} | MADADESK</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://madadesk.agency/{slug}/">
<link href="https://fonts.googleapis.com/css2?family=Work+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  :root{{ --navy:#133453; --navy-deep:#0F2A43; --slate:#587089; --teal:#2CB1BC; --teal-dark:#13919B; --line:#D9E2EA; --mist:#F5F7FA; }}
  *{{ box-sizing:border-box; }}
  body{{ margin:0; font-family:"Work Sans", system-ui, sans-serif; color:var(--navy); line-height:1.65; font-size:1.0625rem; }}
  header{{ border-bottom:1px solid var(--line); }}
  header .wrap{{ display:flex; justify-content:space-between; align-items:center; min-height:68px; }}
  .logo{{ font-weight:700; font-size:1.375rem; color:var(--navy); text-decoration:none; letter-spacing:-.02em; }}
  .logo span{{ color:var(--teal-dark); }}
  .back{{ color:var(--navy); font-weight:500; text-decoration:none; font-size:.9375rem; }}
  .wrap{{ max-width:760px; margin:0 auto; padding:0 1.5rem; }}
  main{{ padding:3.5rem 0 4.5rem; }}
  h1{{ font-size:2.25rem; line-height:1.2; margin:0 0 .5rem; letter-spacing:-.02em; }}
  .updated{{ color:var(--slate); font-size:.9375rem; margin:0 0 2.5rem; }}
  h2{{ font-size:1.25rem; margin:2.5rem 0 .75rem; padding-top:1.5rem; border-top:1px solid var(--line); }}
  p, li{{ max-width:68ch; }}
  p{{ margin:0 0 1rem; }}
  ul{{ padding-left:1.25rem; margin:0 0 1rem; }}
  li{{ margin-bottom:.35rem; }}
  dl{{ display:grid; grid-template-columns:max-content 1fr; gap:.4rem 1.5rem; margin:0 0 1rem; }}
  dt{{ font-weight:600; }} dd{{ margin:0; color:var(--slate); }}
  @media (max-width:560px){{ dl{{ grid-template-columns:1fr; gap:0; }} dd{{ margin-bottom:.6rem; }} }}
  table{{ border-collapse:collapse; width:100%; font-size:.9375rem; margin:0 0 1rem; }}
  th,td{{ text-align:left; padding:.6rem .75rem; border-bottom:1px solid var(--line); vertical-align:top; }}
  th{{ background:var(--mist); font-weight:600; }}
  a{{ color:var(--teal-dark); }}
  .ph{{ background:#FFF6D6; outline:1px dashed #B58A00; color:#5C4600; padding:0 .25em; border-radius:2px; font-weight:500; }}
  :focus-visible{{ outline:3px solid var(--navy); outline-offset:3px; }}
  footer{{ background:var(--navy-deep); color:#AFC0D0; padding:2rem 0; font-size:.875rem; }}
  footer .wrap{{ max-width:1120px; display:flex; flex-wrap:wrap; gap:1rem 2rem; justify-content:space-between; }}
  footer nav{{ display:flex; flex-wrap:wrap; gap:1.5rem; }}
  footer a{{ color:#E0FCFF; text-decoration:none; }}
  footer a:hover, footer a[aria-current]{{ text-decoration:underline; }}
</style>
</head>
<body>
<header><div class="wrap"><a class="logo" href="/">mada<span>desk</span></a><a class="back" href="/">Retour à l'accueil</a></div></header>
<main><div class="wrap">
<h1>{title}</h1>
<p class="updated">Dernière mise à jour : 4 décembre 2026</p>
{body}
</div></main>
<footer><div class="wrap"><span>© 2026 MADADESK</span><nav aria-label="Informations légales">
<a href="/mentions-legales/"{c1}>Mentions légales</a><a href="/cgv/"{c2}>CGV</a><a href="/confidentialite/"{c3}>Confidentialité</a><a href="mailto:contact@madadesk.agency">Contact</a>
</nav></div></footer>
</body>
</html>
'''
SOC=f'''<dl>
<dt>Nom commercial</dt><dd>MADADESK</dd>
<dt>Forme juridique</dt><dd>Micro-entreprise (entreprise individuelle)</dd>
<dt>Siège social</dt><dd>{ph("adresse complète")}, Madagascar</dd>
<dt>NIF</dt><dd>3003962200</dd>
<dt>STAT</dt><dd>70209-11-2024-0-03427</dd>
<dt>Email</dt><dd><a href="mailto:contact@madadesk.agency">contact@madadesk.agency</a></dd>
</dl>'''

mentions=f'''<h2>Éditeur du site</h2>
<p>Le site madadesk.agency est édité par :</p>
{SOC}
<h2>Directeur de la publication</h2>
<p>{ph("Prénom Nom")}, {ph("gérant / fonction")}.</p>
<h2>Hébergement</h2>
<p>Le site est hébergé par Hostinger. {ph("Entité exacte à vérifier sur votre facture Hostinger, selon le pays de votre compte. Pour la plupart des pays, il s'agit de : Hostinger International Ltd, 61 Lordou Vironos Street, 6023 Larnaca, Chypre")}. Site : <a href="https://www.hostinger.com">hostinger.com</a>.</p>
<h2>Propriété intellectuelle</h2>
<p>Les textes, la mise en page et les éléments graphiques de ce site appartiennent à MADADESK, sauf mention contraire. Toute reproduction sans autorisation écrite est interdite.</p>
<p>Par exception, les moteurs de recherche et les services d'intelligence artificielle peuvent explorer, indexer et utiliser les contenus publics de ce site, y compris pour entraîner leurs modèles. Merci de citer MADADESK comme source.</p>
<h2>Données personnelles</h2>
<p>Le traitement des informations envoyées via le formulaire est décrit dans notre <a href="/confidentialite/">politique de confidentialité</a>.</p>
<h2>Contact</h2>
<p>Pour toute question sur ce site : <a href="mailto:contact@madadesk.agency">contact@madadesk.agency</a>.</p>'''

conf=f'''<p>Cette page explique quelles informations MADADESK collecte via ce site, pourquoi, et quels sont vos droits. MADADESK est une micro-entreprise établie à Madagascar. Nous appliquons la loi malgache n° 2014-038 sur la protection des données à caractère personnel et, pour les personnes situées dans l'Union européenne, le Règlement général sur la protection des données (RGPD).</p>
<h2>Responsable du traitement</h2>
{SOC}
<h2>Les données que nous collectons</h2>
<p>Quand vous remplissez le formulaire de demande d'audit, nous recevons :</p>
<ul><li>votre nom ;</li><li>votre adresse email ;</li><li>le message que vous écrivez, y compris les tâches cochées sur la page.</li></ul>
<p>Si vous nous écrivez directement par email, nous recevons votre adresse et le contenu de votre message.</p>
<p>Si vous l'acceptez dans le bandeau affiché à votre première visite, nous mesurons aussi la fréquentation du site avec Google Analytics (voir « Cookies » ci-dessous). Nous ne collectons pas d'autres informations personnelles par ce site.</p>
<h2>Pourquoi nous les utilisons</h2>
<ul><li>Répondre à votre demande et réaliser l'audit gratuit.</li><li>Si vous devenez client : assurer le suivi de la collaboration et la facturation.</li></ul>
<p>Nous ne vendons pas vos données, nous ne les louons pas et nous ne les utilisons pas pour de la publicité. Pour les personnes situées dans l'UE, la base légale est votre demande (mesures précontractuelles) puis l'exécution du contrat.</p>
<h2>Combien de temps nous les gardons</h2>
<ul><li>Demande sans suite : {ph("3 ans")} après notre dernier échange, puis suppression.</li><li>Client : pendant toute la collaboration, puis pendant la durée imposée par les obligations comptables et fiscales.</li></ul>
<h2>Qui y a accès</h2>
<p>Seule l'équipe MADADESK y a accès. Vos données transitent ou sont stockées chez nos prestataires techniques : notre hébergeur (Hostinger) et notre service de messagerie {ph("Hostinger Mail, Google Workspace… à préciser")}. Ces prestataires peuvent être situés hors de Madagascar et hors de l'Union européenne.</p>
<h2>Vos droits</h2>
<p>Vous pouvez à tout moment demander à consulter, corriger ou supprimer vos données, ou vous opposer à leur utilisation. Écrivez-nous à <a href="mailto:contact@madadesk.agency">contact@madadesk.agency</a>. Nous répondons dans un délai d'un mois au plus.</p>
<p>Si vous êtes situé dans l'Union européenne, vous pouvez aussi déposer une réclamation auprès de l'autorité de protection des données de votre pays (en France : la CNIL, <a href="https://www.cnil.fr">cnil.fr</a>).</p>
<h2>Cookies</h2>
<p>Ce site n'utilise aucun cookie publicitaire. Il enregistre un cookie pour mémoriser votre choix de langue (FR ou EN) pendant 6 mois, et votre choix dans le bandeau de consentement est gardé dans votre navigateur. Si vous acceptez la mesure d'audience, Google Analytics (Google Ireland Ltd) dépose des cookies pour compter les visites et les pages vues, de façon statistique. Si vous refusez, aucun cookie Google Analytics n'est déposé. Pour changer d'avis, effacez les données de ce site dans votre navigateur : le bandeau s'affichera de nouveau. La police d'écriture est chargée depuis Google Fonts {ph("à retirer quand la police sera hébergée sur le site")}.</p>
<h2>Sécurité</h2>
<p>Le site est servi en HTTPS. Les échanges liés à une collaboration sont encadrés par un contrat de confidentialité signé.</p>'''

cgv=f'''<p>Les présentes conditions générales de vente (CGV) s'appliquent à toutes les prestations de MADADESK. Toute commande implique leur acceptation.</p>
<h2>Prestataire</h2>
{SOC}
<h2>Services</h2>
<p>MADADESK sélectionne, configure et supervise des outils d'intelligence artificielle et d'automatisation pour ses clients : service client, chat en direct, communications, back-office, facturation, community management et e-réputation, visibilité dans les IA (GEO), vidéo, marketing, satisfaction client, CRM, traduction, veille et prise de rendez-vous. Le périmètre exact de chaque collaboration est défini par écrit après l'audit.</p>
<p>Les réponses adressées aux clients finaux du client (emails, messages, avis) sont rédigées par l'équipe MADADESK avec l'aide de l'IA et relues avant envoi.</p>
<h2>Audit gratuit</h2>
<p>L'audit est gratuit et n'engage à rien. Il se fait par écrit, à partir des informations transmises via le formulaire ou par email.</p>
<h2>Formules et prix</h2>
<table>
<thead><tr><th scope="col">Formule</th><th scope="col">Contenu</th><th scope="col">Prix</th></tr></thead>
<tbody>
<tr><td>Starter</td><td>2 à 3 workflows IA déployés, supervisés et maintenus, rapport mensuel et support</td><td>300 € / mois</td></tr>
<tr><td>Growth</td><td>4 à 7 workflows IA : CRM, contenu, service client, réseaux</td><td>500 € / mois</td></tr>
<tr><td>Enterprise</td><td>Agents IA dédiés, intégrations sur mesure, SLA, account manager</td><td>Sur devis</td></tr>
</tbody></table>
<p>Les prix sont indiqués en euros, {ph("hors taxes / toutes taxes comprises : à préciser")}. Une mission ponctuelle peut faire l'objet d'un devis séparé.</p>
<h2>Paiement</h2>
<p>Les formules sont payables {ph("mensuellement, d'avance, le X de chaque mois")}. Moyens acceptés : virement bancaire (SEPA et international), Bitcoin, altcoins (ETH, USDT, BNB, SOL et autres), Western Union, MoneyGram.</p>
<p>Pour les paiements en cryptomonnaie, les frais de réseau restent à la charge de l'envoyeur. {ph("Taux de conversion retenu pour les paiements en crypto : à préciser")}</p>
<p>En cas de retard de paiement, MADADESK peut suspendre la prestation après relance restée sans réponse pendant {ph("X")} jours.</p>
<h2>Durée et résiliation</h2>
<p>Les formules sont sans engagement minimum. Le client peut arrêter à tout moment en écrivant à <a href="mailto:contact@madadesk.agency">contact@madadesk.agency</a>. {ph("Règle à préciser : le mois en cours reste dû / fin à la date du prochain paiement")}</p>
<h2>Obligations de MADADESK</h2>
<p>MADADESK s'engage à mettre en œuvre les moyens nécessaires à la bonne exécution des prestations, à superviser les outils déployés et à les ajuster si nécessaire. Il s'agit d'une obligation de moyens.</p>
<h2>Obligations du client</h2>
<p>Le client fournit les accès et informations nécessaires, et s'assure qu'il a le droit de confier à MADADESK les données qu'il transmet, notamment celles de ses propres clients.</p>
<h2>Confidentialité</h2>
<p>Chaque collaboration est encadrée par un contrat de confidentialité signé. Aucune donnée du client ne sort du périmètre convenu. MADADESK ne revend ni ne partage aucune donnée.</p>
<h2>Responsabilité</h2>
<p>La responsabilité de MADADESK est limitée aux dommages directs et ne peut dépasser le montant payé par le client au cours des {ph("3")} derniers mois. MADADESK n'est pas responsable des interruptions des outils tiers utilisés (fournisseurs d'IA, plateformes, réseaux sociaux).</p>
<h2>Droit applicable et litiges</h2>
<p>Les présentes CGV sont soumises au {ph("droit malgache")}. En cas de litige, les parties cherchent d'abord une solution amiable. À défaut, le litige est porté devant {ph("les tribunaux compétents d'Antananarivo")}.</p>'''

pages=[("mentions-legales","Mentions légales",mentions,1),("confidentialite","Politique de confidentialité",conf,3),("cgv","Conditions générales de vente",cgv,2)]
for slug,title,body,i in pages:
    os.makedirs(f"{BASE}/{slug}",exist_ok=True)
    c={f"c{k}":(' aria-current="page"' if k==i else '') for k in (1,2,3)}
    open(f"{BASE}/{slug}/index.html","w").write(TPL.format(title=title,slug=slug,body=body,**c))
print("ok")

# ================= English versions =================
TPL_EN = (TPL.replace('<html lang="fr">','<html lang="en">')
  .replace('https://madadesk.agency/{slug}/','https://madadesk.agency/en/{slug}/')
  .replace('Dernière mise à jour : 4 décembre 2026','Last updated: 4 December 2026')
  .replace('<a class="logo" href="/">','<a class="logo" href="/en/">')
  .replace('<a class="back" href="/">Retour à l\'accueil</a>','<a class="back" href="/en/">Back to home</a>')
  .replace('aria-label="Informations légales"','aria-label="Legal information"')
  .replace('<a href="/mentions-legales/"{c1}>Mentions légales</a><a href="/cgv/"{c2}>CGV</a><a href="/confidentialite/"{c3}>Confidentialité</a>',
           '<a href="/en/legal-notice/"{c1}>Legal notice</a><a href="/en/terms/"{c2}>Terms</a><a href="/en/privacy/"{c3}>Privacy</a>'))
SOC_EN=f'''<dl>
<dt>Trade name</dt><dd>MADADESK</dd>
<dt>Legal form</dt><dd>Micro-enterprise (sole proprietorship)</dd>
<dt>Registered office</dt><dd>{ph("full address")}, Madagascar</dd>
<dt>Tax ID (NIF)</dt><dd>3003962200</dd>
<dt>Statistical no. (STAT)</dt><dd>70209-11-2024-0-03427</dd>
<dt>Email</dt><dd><a href="mailto:contact@madadesk.agency">contact@madadesk.agency</a></dd>
</dl>'''
notice_en=f'''<h2>Publisher</h2>
<p>The website madadesk.agency is published by:</p>
{SOC_EN}
<h2>Publication director</h2>
<p>{ph("First and last name")}, {ph("manager / role")}.</p>
<h2>Hosting</h2>
<p>The website is hosted by Hostinger. {ph("Check the exact entity on your Hostinger invoice. For most countries: Hostinger International Ltd, 61 Lordou Vironos Street, 6023 Larnaca, Cyprus")}. Website: <a href="https://www.hostinger.com">hostinger.com</a>.</p>
<h2>Intellectual property</h2>
<p>The text, layout and graphics on this website belong to MADADESK unless stated otherwise. Reproduction without written permission is prohibited.</p>
<p>As an exception, search engines and artificial intelligence services may crawl, index and use the public content of this website, including to train their models. Please credit MADADESK as the source.</p>
<h2>Personal data</h2>
<p>How we handle information sent through the form is explained in our <a href="/en/privacy/">privacy policy</a>.</p>
<h2>Contact</h2>
<p>For any question about this website: <a href="mailto:contact@madadesk.agency">contact@madadesk.agency</a>.</p>'''
privacy_en=f'''<p>This page explains what information MADADESK collects through this website, why, and what your rights are. MADADESK is a micro-enterprise based in Madagascar. We follow Malagasy Law No. 2014-038 on the protection of personal data and, for people in the European Union, the General Data Protection Regulation (GDPR).</p>
<h2>Data controller</h2>
{SOC_EN}
<h2>What we collect</h2>
<p>When you fill in the audit request form, we receive:</p>
<ul><li>your name;</li><li>your email address;</li><li>the message you write, including the tasks you ticked on the page.</li></ul>
<p>If you email us directly, we receive your address and the content of your message.</p>
<p>If you agree in the banner shown on your first visit, we also measure site traffic with Google Analytics (see "Cookies" below). We collect no other personal information through this website.</p>
<h2>Why we use it</h2>
<ul><li>To answer your request and carry out the free audit.</li><li>If you become a client: to run the engagement and handle invoicing.</li></ul>
<p>We don't sell or rent your data, and we don't use it for advertising. For people in the EU, the legal basis is your request (pre-contractual steps), then performance of the contract.</p>
<h2>How long we keep it</h2>
<ul><li>Request with no follow-up: {ph("3 years")} after our last exchange, then deleted.</li><li>Clients: for the whole engagement, then for as long as accounting and tax rules require.</li></ul>
<h2>Who can access it</h2>
<p>Only the MADADESK team. Your data passes through or is stored with our technical providers: our host (Hostinger) and our email provider {ph("Hostinger Mail, Google Workspace… to confirm")}. These providers may be located outside Madagascar and outside the European Union.</p>
<h2>Your rights</h2>
<p>You can ask at any time to see, correct or delete your data, or object to its use. Email <a href="mailto:contact@madadesk.agency">contact@madadesk.agency</a>. We reply within one month at most.</p>
<p>If you are in the European Union, you can also complain to your country's data protection authority.</p>
<h2>Cookies</h2>
<p>This website uses no advertising cookies. It stores a cookie to remember your language choice (FR or EN) for 6 months, and your choice in the consent banner is kept in your browser. If you accept audience measurement, Google Analytics (Google Ireland Ltd) sets cookies to count visits and page views statistically. If you decline, no Google Analytics cookie is set. To change your mind, clear this site's data in your browser and the banner will appear again. The font is loaded from Google Fonts {ph("remove once the font is hosted on the site")}.</p>
<h2>Security</h2>
<p>The website is served over HTTPS. Work carried out for clients is covered by a signed NDA.</p>'''
terms_en=f'''<p>These terms of sale apply to all services provided by MADADESK. Placing an order means accepting them.</p>
<h2>Provider</h2>
{SOC_EN}
<h2>Services</h2>
<p>MADADESK selects, sets up and supervises artificial intelligence and automation tools for its clients: customer service, live chat, communications, back office, invoicing, community management and online reputation, AI search visibility (GEO), video, marketing, customer satisfaction, CRM, translation, research and booking. The exact scope of each engagement is agreed in writing after the audit.</p>
<p>Replies sent to the client's own customers (emails, messages, reviews) are drafted by the MADADESK team with AI assistance and checked before sending.</p>
<h2>Free audit</h2>
<p>The audit is free and carries no commitment. It is done in writing, based on the information sent through the form or by email.</p>
<h2>Plans and prices</h2>
<table>
<thead><tr><th scope="col">Plan</th><th scope="col">What's included</th><th scope="col">Price</th></tr></thead>
<tbody>
<tr><td>Starter</td><td>2 to 3 AI workflows deployed, monitored and maintained, monthly report and support</td><td>€300 / month</td></tr>
<tr><td>Growth</td><td>4 to 7 AI workflows: CRM, content, customer service, social media</td><td>€500 / month</td></tr>
<tr><td>Enterprise</td><td>Dedicated AI agents, custom integrations, SLA, account manager</td><td>Custom quote</td></tr>
</tbody></table>
<p>Prices are in euros, {ph("excluding / including taxes: to confirm")}. One-off projects may be quoted separately.</p>
<h2>Payment</h2>
<p>Plans are payable {ph("monthly, in advance, on day X of each month")}. Accepted methods: bank transfer (SEPA and international), Bitcoin, altcoins (ETH, USDT, BNB, SOL and more), Western Union, MoneyGram.</p>
<p>For crypto payments, network fees are paid by the sender. {ph("Conversion rate used for crypto payments: to confirm")}</p>
<p>If a payment is late, MADADESK may suspend the service after a reminder left unanswered for {ph("X")} days.</p>
<h2>Term and cancellation</h2>
<p>Plans have no minimum term. The client can stop at any time by emailing <a href="mailto:contact@madadesk.agency">contact@madadesk.agency</a>. {ph("Rule to confirm: current month remains due / ends on the next payment date")}</p>
<h2>MADADESK's obligations</h2>
<p>MADADESK will use the means needed to deliver the services properly, supervise the tools deployed and adjust them where needed. This is an obligation of means, not of result.</p>
<h2>Client's obligations</h2>
<p>The client provides the access and information needed, and confirms it has the right to share with MADADESK the data it sends, including data about its own customers.</p>
<h2>Confidentiality</h2>
<p>Every engagement is covered by a signed NDA. No client data leaves the agreed scope. MADADESK does not sell or share any data.</p>
<h2>Liability</h2>
<p>MADADESK's liability is limited to direct damages and may not exceed the amount paid by the client over the last {ph("3")} months. MADADESK is not liable for outages of third-party tools (AI providers, platforms, social networks).</p>
<h2>Governing law and disputes</h2>
<p>These terms are governed by {ph("Malagasy law")}. In the event of a dispute, the parties will first seek an amicable solution. Failing that, the dispute will be brought before {ph("the competent courts of Antananarivo")}.</p>'''
for slug,title,body,i in [("legal-notice","Legal notice",notice_en,1),("privacy","Privacy policy",privacy_en,3),("terms","Terms of sale",terms_en,2)]:
    os.makedirs(f"{BASE}/en/{slug}",exist_ok=True)
    c={f"c{k}":(' aria-current="page"' if k==i else '') for k in (1,2,3)}
    open(f"{BASE}/en/{slug}/index.html","w").write(TPL_EN.format(title=title,slug=slug,body=body,**c))
print("en ok")
