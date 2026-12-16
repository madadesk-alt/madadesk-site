# Génère /en/index.html à partir de la page française (index.html).
# Relancer après chaque modification du français : python3 tools/build_en.py
import re, os, sys
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(BASE, "index.html"), encoding="utf-8").read()
# Langues de travail : le russe s'ajoute au français, à l'anglais, à l'espagnol et à l'italien (10/12/2026)
FR_FIX = [
    ("<li>Français, anglais, espagnol, italien</li>", "<li>Français, anglais, espagnol, italien, russe</li>"),
    ("Français, anglais, espagnol et italien. Vos clients", "Français, anglais, espagnol, italien et russe. Vos clients"),
    ("<dt>Langues de travail : FR, EN, ES, IT</dt><dd>4</dd>", "<dt>Langues de travail : FR, EN, ES, IT, RU</dt><dd>5</dd>"),
]
_s0 = s
for a, b in FR_FIX: s = s.replace(a, b)
# Page d'accueil : on ne parle plus des modes de paiement (encadré sous les formules, question de la FAQ) (11/12/2026)
s = re.sub(r'    <div class="pay">\n.*?\n    </div>\n', '', s, count=1, flags=re.S)
s = re.sub(r'    \{"@type": "Question", "name": "Quels modes de paiement[^\n]*\n', '', s, count=1)
s = re.sub(r'      <div class="faq-item"><h3><button[^\n]*Quels modes de paiement[^\n]*\n[^\n]*\n', '', s, count=1)
# Page d'accueil : plus de mur de logos clients (« Ils nous ont fait confiance ») (16/12/2026)
s = re.sub(r'<!-- =+ S3 \S+ Mur de logos =+ -->\n<div class="logos".*?(?=<!-- =+ S4)', '', s, count=1, flags=re.S)
if s != _s0: open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(s)

# ---------- Structure, <head>, liens ----------
STRUCT = [
    ('        <a href="/support-client/">Support client</a>\n', ''),
    ('        <a href="/blog/">Blog</a>\n', ''),
    ('<h3><a href="/support-client/">Service client, actif 24h/24</a></h3>', '<h3>Service client, actif 24h/24</h3>'),
    (' <a href="/support-client/">Voir le support client</a></p>', '</p>'),
    # La page Assistant virtuel n'existe qu'en français : on retire ses liens de la version anglaise
    ('        <a href="/assistant-virtuel/">Assistant virtuel</a>\n', ''),
    ('''      <div class="service"><h3><a href="/assistant-virtuel/">Assistant virtuel</a></h3><p>Emails, agenda, relances, saisie, recherches : une personne dédiée prend en charge vos tâches du quotidien, avec l'aide de l'IA. <a href="/assistant-virtuel/">Voir ce qu'il peut faire pour vous</a></p></div>
''', ''),
    ('<html lang="fr">', '<html lang="en">'),
    ('<link rel="canonical" href="https://madadesk.agency/">', '<link rel="canonical" href="https://madadesk.agency/en/">'),
    ('<meta property="og:url" content="https://madadesk.agency/">', '<meta property="og:url" content="https://madadesk.agency/en/">'),
    ('content="fr_FR"', 'content="en_US"'),
    ('<a href="/" lang="fr" aria-current="true" data-lang="fr"', '<a href="/" lang="fr" hreflang="fr" data-lang="fr"'),
    ('<a href="/en/" lang="en" hreflang="en" data-lang="en"', '<a href="/en/" lang="en" aria-current="true" data-lang="en"'),
    ('<input type="hidden" name="lang" value="fr">', '<input type="hidden" name="lang" value="en">'),
    ('href="/mentions-legales/"', 'href="/en/legal-notice/"'),
    ('href="/cgv/"', 'href="/en/terms/"'),
    ('href="/confidentialite/"', 'href="/en/privacy/"'),
    ('mailto:contact@madadesk.agency?subject=Demande%20d\'audit%20gratuit', 'mailto:contact@madadesk.agency?subject=Free%20audit%20request'),
    ('role="group" aria-label="Langue"', 'role="group" aria-label="Language"'),
    ('aria-label="Offre en cours"', 'aria-label="Current offer"'),
    ('aria-label="MADADESK, retour en haut"', 'aria-label="MADADESK, back to top"'),
    ('aria-label="Navigation de la page"', 'aria-label="Page navigation"'),
    ('aria-label="En bref"', 'aria-label="At a glance"'),
    ('aria-label="Informations légales"', 'aria-label="Legal information"'),
    ('<span class="visually-hidden">Critère</span>', '<span class="visually-hidden">Criterion</span>'),
]

# ---------- Textes (transcreation, pas traduction mot à mot) ----------
TEXT = [
    # head
    ("MADADESK — L'IA accélère. L'humain vérifie | Automatisation IA gérée pour vous", "MADADESK — AI moves fast. Humans check. | Managed AI automation"),
    ("MADADESK sélectionne, configure et supervise les meilleurs outils IA pour votre service client, vos réseaux, vos factures et votre CRM. Audit gratuit, sans engagement.",
     "MADADESK picks, sets up and runs the right AI tools for your customer service, social media, invoicing and CRM. Free audit, no commitment."),
    ("MADADESK — L'IA accélère. L'humain vérifie.", "MADADESK — AI moves fast. Humans check."),
    ("Les meilleurs outils IA, sélectionnés et gérés pour vous. Un seul interlocuteur. Audit gratuit, sans engagement.",
     "The right AI tools, picked and managed for you. One point of contact. Free audit, no commitment."),
    # S1
    ("Audit gratuit et sans engagement, par simple formulaire. Réponse en moins de 24 h.", "Free audit, no commitment, by simple form. Reply within 24 hours."),
    ("Voir les formules", "See plans"),
    ("Comment ça marche", "How it works"),
    ("Formules", "Plans"),
    ("Demander mon audit gratuit", "Get my free audit"),
    # S2
    ("L'IA accélère. L'humain vérifie.", "AI moves fast. Humans check."),
    ("Les meilleurs outils IA, sélectionnés et gérés pour vous. Un seul interlocuteur, une formule mensuelle, sans engagement minimum.",
     "The right AI tools, picked and managed for you. One point of contact, one monthly plan, no minimum term."),
    ("MADADESK est une micro-agence : une petite équipe de quelques personnes, avec un seul interlocuteur qui connaît votre dossier. On ne vous vend pas un outil de plus à apprendre. On prend vos processus les plus chronophages, on les confie aux meilleures IA disponibles, et on gère tout.",
     "MADADESK is a micro-agency: a small team of a few people, with one contact who knows your account. We don't sell you another tool to learn. We take your most time-consuming processes, hand them to the best AI available, and run everything."),
    ("Voir comment ça marche", "See how it works"),
    ("Depuis 2019", "Since 2019"),
    ("Réponse en moins de 24 h", "Reply within 24 hours"),
    ("Équipe humaine 24h/24, 7j/7", "Human team, 24/7"),
    ("Français, anglais, espagnol, italien, russe", "English, French, Spanish, Italian, Russian"),
    ("Qu'est-ce qui vous prend du temps aujourd'hui ?", "What's eating your time right now?"),
    ("Cochez tout ce qui s'applique.", "Tick everything that applies."),
    ("Répondre aux emails clients", "Answering customer emails"),
    ("Gérer le SAV et les réclamations", "Handling support and complaints"),
    ("Suivre les commandes et les expéditions", "Tracking orders and shipping"),
    ("Envoi et relance des factures impayées", "Sending invoices and chasing late payments"),
    ("Community management", "Community management"),
    ("Surveiller votre réputation en ligne", "Monitoring your online reputation"),
    ("Répondre aux chats : site, WhatsApp, Messenger", "Answering chats: website, WhatsApp, Messenger"),
    ("Découper vos vidéos en formats courts", "Cutting your videos into short clips"),
    ("Écrire newsletters et articles", "Writing newsletters and articles"),
    ("Être cité par ChatGPT et les autres IA", "Getting cited by ChatGPT and other AI"),
    ("Répondre aux avis clients", "Replying to customer reviews"),
    ("Tenir le CRM à jour", "Keeping the CRM up to date"),
    ("Caler les rendez-vous", "Booking appointments"),
    ("Chacune de ces tâches peut tourner sans vous.", "Every one of these can run without you."),
    # S4
    ("Du sérieux, pas des promesses", "Real work, not promises"),
    ("Chaque workflow est configuré pour coller à vos standards. Pas de copier-coller générique : on comprend vos exigences avant de toucher quoi que ce soit.",
     "Every workflow is set up to match your standards. No generic templates: we learn how you work before we touch anything."),
    ("On audite d'abord.", "We audit first."),
    ("On regarde comment vous travaillez vraiment, et on vous dit ce qui vaut la peine d'être automatisé.", "We look at how you actually work and tell you what's worth automating."),
    ("On choisit l'outil pour votre cas.", "We pick the tool for your case."),
    ("Claude, GPT, Make, HubSpot AI et des dizaines d'autres. Si un outil fait mieux, on change. Pas d'ego là-dedans.", "Claude, GPT, Make, HubSpot AI and dozens more. If a better tool comes along, we switch. No ego involved."),
    ("On teste jusqu'à ce que ça marche.", "We test until it works."),
    ("Rien ne passe en production avant d'avoir tourné sur vos vrais cas.", "Nothing goes live until it has run on your real cases."),
    ("Aucune réponse client ne part sans relecture.", "No customer reply goes out unchecked."),
    ("L'IA trie et prépare. Notre équipe vérifie et envoie. C'est ce qui évite les informations inventées par l'IA.", "AI sorts and drafts. Our team checks and sends. That's how we keep made-up AI answers away from your customers."),
    ("Une équipe humaine surveille.", "A human team keeps watch."),
    ("Les IA tournent seules, mais quelqu'un contrôle les résultats et corrige avant que vous ne remarquiez quoi que ce soit.", "The AI runs on its own, but someone checks the output and fixes issues before you notice them."),
    ("Un point chaque semaine au début.", "Weekly updates at the start."),
    ("Pendant les deux premiers mois, vous recevez un bilan écrit chaque semaine.", "For the first two months, you get a written report every week."),
    # S5
    ("Ce que vous y gagnez", "What you get"),
    ("Jamais à l'arrêt", "Always on"),
    ("Vos processus tournent la nuit, le week-end et les jours fériés, sans surcoût. L'IA ne prend pas de congés, et notre équipe répartie sur plusieurs fuseaux suit le rythme.",
     "Your processes keep running at night, on weekends and on holidays, at no extra cost. AI doesn't take time off, and our team across several time zones keeps pace."),
    ("Quelqu'un répond, toujours", "Someone always answers"),
    ("Un vrai interlocuteur, joignable par email ou chat, quel que soit votre fuseau horaire. Notre équipe est répartie sur plusieurs fuseaux pour couvrir le 24h/24, 7j/7.",
     "A real person you can reach by email or chat, whatever your time zone. Our team is spread across time zones to cover 24/7."),
    ("Rien de nouveau à apprendre", "Nothing new to learn"),
    ("On s'intègre dans ce que vous utilisez déjà : email, Slack, Notion, Google Workspace, votre CRM. Les résultats arrivent là où vous les attendez, dans le format que vous voulez.",
     "We plug into what you already use: email, Slack, Notion, Google Workspace, your CRM. Results land where you expect them, in the format you want."),
    ("Vos données restent chez vous", "Your data stays yours"),
    ("Chaque collaboration est encadrée par un contrat de confidentialité signé. Aucune donnée interne ne sort du périmètre convenu. On ne revend rien, on ne partage rien.",
     "Every engagement is covered by a signed NDA. No internal data leaves the agreed scope. We don't sell anything, we don't share anything."),
    ("Gratuit, sans engagement. On vous dit ce que ça peut vous faire gagner.", "Free, no commitment. We tell you what you stand to gain."),
    # S6
    ("Ce que ça peut donner chez vous", "What it could look like for you"),
    ("Trois exemples types, construits à partir des tâches qu'on automatise le plus souvent. Vos chiffres dépendront de votre volume : l'audit vous donne les vôtres.",
     "Three typical examples, based on the tasks we automate most often. Your numbers will depend on your volume: the audit gives you yours."),
    ("Exemple", "Example"),
    ("Une boutique en ligne qui reçoit 400 emails clients par mois", "An online store getting 400 customer emails a month"),
    ("Avant", "Before"),
    ("Le gérant passe environ 2 heures par jour à répondre aux questions sur les livraisons, les retours et les tailles.", "The owner spends about 2 hours a day answering questions about delivery, returns and sizing."),
    ("Comment on s'y prend", "How we handle it"),
    ("L'IA trie les emails par sujet et par urgence. Notre équipe rédige ensuite les réponses avec l'aide de l'IA, à partir du suivi Shopify, et les relit avant envoi. Les litiges sont transmis au gérant.",
     "AI sorts emails by topic and urgency. Our team then drafts replies with AI help, using Shopify tracking data, and checks them before sending. Disputes go to the owner."),
    ("Ce que ça peut changer", "What could change"),
    ("Le gérant ne traite plus que les cas délicats. Chaque réponse est vérifiée par une personne : pas d'information inventée envoyée à un client.",
     "The owner only handles the tricky cases. Every reply is checked by a person, so no made-up information reaches a customer."),
    ("Formule adaptée : Starter, 300 € / mois", "Suggested plan: Starter, €300 / month"),
    ("Une marque présente sur X, Facebook, LinkedIn, Reddit et Trustpilot", "A brand active on X, Facebook, LinkedIn, Reddit and Trustpilot"),
    ("Les messages privés s'accumulent, les commentaires et les avis Trustpilot restent sans réponse, et personne ne voit passer les discussions qui parlent de la marque sur Reddit ou X.",
     "DMs pile up, comments and Trustpilot reviews go unanswered, and nobody spots the threads about the brand on Reddit or X."),
    ("On surveille en continu les mentions, commentaires, messages et avis Trustpilot, on les trie et on repère les sujets sensibles. Puis on vérifie les informations, on rédige les réponses avec l'aide de l'IA et on les publie.",
     "We monitor mentions, comments, messages and Trustpilot reviews around the clock, sort them and flag sensitive topics. Then we check the facts, draft replies with AI help and post them."),
    ("Plus aucun message oublié, une critique repérée avant qu'elle ne s'étende, et un rapport mensuel sur ce qui se dit de la marque.",
     "No message slips through, criticism is caught before it spreads, and you get a monthly report on what people say about the brand."),
    ("Formule adaptée : Enterprise, sur devis", "Suggested plan: Enterprise, custom quote"),
    ("Un coach qui publie 4 vidéos longues par mois", "A coach publishing 4 long videos a month"),
    ("Les vidéos restent sur YouTube. Pas le temps de les découper ni de tenir Instagram et LinkedIn à jour.", "The videos sit on YouTube. No time to cut them up or keep Instagram and LinkedIn going."),
    ("Ce qu'on automatise", "What we automate"),
    ("Découpe en formats courts sous-titrés, légendes adaptées à chaque réseau, publication planifiée, newsletter mensuelle.", "Short captioned clips, platform-specific captions, scheduled posting, a monthly newsletter."),
    ("Une vidéo longue devient plusieurs Reels et Shorts prêts à publier. Le coach valide, il ne monte plus rien.", "One long video becomes several ready-to-post Reels and Shorts. The coach approves; no more editing."),
    ("Formule adaptée : Growth, 500 € / mois", "Suggested plan: Growth, €500 / month"),
    # S7
    ("Ce qu'on fait pour vous", "What we do for you"),
    ("Tout ce qui suit des règles reproductibles sur un écran, l'IA peut le prendre en charge.", "If it follows repeatable rules on a screen, AI can take it on."),
    ("Service client, actif 24h/24", "Customer service, 24/7"),
    ("Tri des emails par l'IA, réponses rédigées par notre équipe avec l'aide de l'IA et relues avant envoi, SAV et réclamations.", "AI email sorting, replies drafted by our team with AI help and checked before sending, support and complaints."),
    ("Automatisation des communications", "Automated communications"),
    ("Modèles de réponses au ton de votre marque, routage vers les bons interlocuteurs, séquences de relance.", "Reply templates in your brand voice, routing to the right people, follow-up sequences."),
    ("Back-office automatisé", "Automated back office"),
    ("Suivi des commandes, synchro WooCommerce, Shopify, Prestashop, expéditions sans saisie, alertes sur les anomalies.", "Order tracking, WooCommerce, Shopify and Prestashop sync, shipping without manual entry, anomaly alerts."),
    ("Facturation et fournisseurs", "Invoicing and suppliers"),
    ("Génération et envoi des factures, relances, suivi fournisseurs, planification des réunions sans aller-retour.", "Invoice creation and sending, payment reminders, supplier follow-up, meeting scheduling without the back-and-forth."),
    ("Community management et e-réputation", "Community management and online reputation"),
    ("Contenus et publication sur Instagram, LinkedIn, Facebook, TikTok, X et Reddit, veille des mentions, réponses aux messages et commentaires relues avant envoi, reporting mensuel.",
     "Content and posting on Instagram, LinkedIn, Facebook, TikTok, X and Reddit, mention monitoring, replies to messages and comments checked before sending, monthly reporting."),
    ("Clipping et vidéo", "Clipping and video"),
    ("Vos longues vidéos découpées en Reels, Shorts et TikToks, sous-titrées et livrées prêtes à publier.", "Your long videos cut into Reels, Shorts and TikToks, captioned and delivered ready to post."),
    ("Chat en direct", "Live chat"),
    ("Messages sur votre site, WhatsApp et Messenger triés par l'IA, réponses rédigées par notre équipe avec son aide et relues avant envoi.", "Website, WhatsApp and Messenger messages sorted by AI, replies drafted by our team with its help and checked before sending."),
    ("Visibilité dans les IA (GEO)", "AI search visibility (GEO)"),
    ("Le référencement pour ChatGPT, Perplexity, Gemini et les autres : contenus structurés et fiables pour que les IA citent votre entreprise quand on les interroge sur votre domaine.",
     "SEO for ChatGPT, Perplexity, Gemini and the rest: clear, reliable, well-structured content so AI cites your business when people ask about your field."),
    ("Marketing et contenu", "Marketing and content"),
    ("Articles SEO, newsletters, séquences email, briefs créatifs et synthèses concurrentielles chaque semaine.", "SEO articles, newsletters, email sequences, creative briefs and weekly competitor summaries."),
    ("Satisfaction client et avis", "Customer satisfaction and reviews"),
    ("Collecte des avis Trustpilot, réponses préparées avec l'IA et relues, suivi du NPS et du CSAT, rapports de sentiment automatiques.", "Trustpilot review collection, AI-drafted replies checked by a person, NPS and CSAT tracking, automatic sentiment reports."),
    ("Et aussi : CRM et pipeline commercial, traduction et contenu multilingue, veille et recherche, agenda et prise de rendez-vous.", "Also: CRM and sales pipeline, translation and multilingual content, research and monitoring, calendar and booking."),
    # S8
    ("Quatre étapes. L'esprit tranquille dès la première semaine.", "Four steps. Peace of mind from week one."),
    ("De l'audit à la mise en route, tout se passe en moins d'une semaine. Pas de réunions interminables.", "From audit to launch in under a week. No endless meetings."),
    ("On analyse vos process", "We review your processes"),
    ("Vous nous décrivez votre activité par formulaire ou par email. On repère ce qui peut être automatisé et ce que ça vous fera gagner, en temps et en argent.", "You describe your business by form or email. We spot what can be automated and what it will save you, in time and money."),
    ("On choisit les bons outils", "We pick the right tools"),
    ("Pas de solution universelle : on sélectionne ce qui correspond exactement à votre contexte.", "No one-size-fits-all: we choose what fits your situation exactly."),
    ("On installe, on connecte, on teste", "We set up, connect and test"),
    ("Vous ne touchez à rien. On intègre dans vos outils et on teste jusqu'à ce que tout marche comme prévu.", "You don't lift a finger. We plug into your tools and test until everything works as planned."),
    ("On surveille en continu", "We keep watch"),
    ("On suit les performances, on ajuste et on intègre les nouveautés IA chaque mois.", "We track performance, fine-tune, and bring in new AI tools every month."),
    ("L'étape 1 est gratuite, et vous n'êtes engagé à rien ensuite.", "Step 1 is free, and you're not committed to anything after it."),
    # S9
    ("Recruter, sous-traiter, ou déléguer à MADADESK ?", "Hire, outsource, or hand it to MADADESK?"),
    ("Trois façons de faire faire le travail. Voici comment elles se comparent, limites comprises.", "Three ways to get the work done. Here's how they compare, limits included."),
    ("Recrutement interne", "In-house hire"),
    ("Agence classique", "Traditional agency"),
    ("Coût réel", "Real cost"),
    ("Salaire, charges, poste de travail, formation", "Salary, payroll taxes, equipment, training"),
    ("Tarif horaire ou journalier, variable", "Hourly or daily rate, varies"),
    ("Devis par projet, souvent élevé", "Per-project quote, often high"),
    ("Forfait mensuel fixe, à partir de 300 €", "Flat monthly price, from €300"),
    ("Mise en route", "Time to start"),
    ("Plusieurs semaines de recrutement", "Weeks of recruiting"),
    ("Rapide, selon disponibilité", "Quick, if they're available"),
    ("Brief, devis, planning : plusieurs semaines", "Brief, quote, schedule: several weeks"),
    ("Moins d'une semaine après l'audit", "Under a week after the audit"),
    ("Engagement", "Commitment"),
    ("Contrat de travail", "Employment contract"),
    ("À la mission", "Per project"),
    ("Contrat au projet ou à l'année", "Project or annual contract"),
    ("Aucun engagement minimum", "No minimum term"),
    ("Nuits, week-ends, absences", "Nights, weekends, time off"),
    ("Non couverts, congés et arrêts à gérer", "Not covered; leave and sick days to manage"),
    ("Dépend d'une seule personne", "Depends on one person"),
    ("Heures de bureau", "Office hours"),
    ("24h/24, 7j/7, équipe sur plusieurs fuseaux", "24/7, team across time zones"),
    ("Ajustements", "Adjustments"),
    ("À organiser en interne", "Up to you to organise"),
    ("Souvent facturés en plus", "Often billed extra"),
    ("Inclus, suivi et réglages en continu", "Included, ongoing monitoring and tuning"),
    ("Contrat de confidentialité signé", "Signed NDA"),
    ("Confidentialité", "Confidentiality"),
    ("Contrat", "Contract"),
    ("Là où c'est moins adapté", "Where it falls short"),
    ("Coûteux pour des tâches répétitives", "Expensive for repetitive tasks"),
    ("Difficile à faire grandir", "Hard to scale"),
    ("Peu adapté aux tâches quotidiennes", "Not built for day-to-day tasks"),
    ("Décisions qui demandent un jugement humain au cas par cas : on les escalade vers vous", "Case-by-case decisions that need human judgment: we escalate those to you"),
    # S11
    ("MADADESK en chiffres", "MADADESK in numbers"),
    ("Année de création", "Founded"),
    ("Outils IA et d'automatisation maîtrisés", "AI and automation tools we know inside out"),
    ("Clients actifs sur 3 continents", "Active clients on 3 continents"),
    ("Langues de travail : FR, EN, ES, IT, RU", "Working languages: EN, FR, ES, IT, RU"),
    # S12
    ("Trois formules. Vous choisissez.", "Three plans. You choose."),
    ("Vous ne payez que ce dont vous avez besoin. Pas d'engagement minimum, pas de frais cachés.", "Pay only for what you need. No minimum term, no hidden fees."),
    ('300 € <small>/ mois</small>', '€300 <small>/ month</small>'),
    ('500 € <small>/ mois</small>', '€500 <small>/ month</small>'),
    ("Pour les indépendants et petites structures qui veulent se lancer sans se compliquer la vie.", "For freelancers and small teams who want to get started without the hassle."),
    ("2 à 3 workflows IA déployés", "2 to 3 AI workflows deployed"),
    ("Supervision et maintenance", "Monitoring and maintenance"),
    ("Rapport mensuel et support", "Monthly report and support"),
    ("La plus choisie", "Most popular"),
    ("Pour les entreprises qui veulent accélérer.", "For businesses ready to speed up."),
    ("CRM, contenu, service client, réseaux", "CRM, content, customer service, social media"),
    ("Tout tourne selon vos règles et votre rythme", "Everything runs on your rules, at your pace"),
    ("4 à 7 workflows IA déployés", "4 to 7 AI workflows deployed"),
    ("Sur devis", "Custom quote"),
    ("Pour les structures qui ont des besoins spécifiques.", "For organisations with specific needs."),
    ("Agents IA dédiés à votre activité", "AI agents dedicated to your business"),
    ("Agents IA dédiés", "Dedicated AI agents"),
    ("Intégrations sur mesure, reporting avancé", "Custom integrations, advanced reporting"),
    ("SLA et account manager", "SLA and account manager"),
    ("Inclus dans toutes les formules", "Included in every plan"),
    ("L'audit de départ", "The initial audit"),
    ("Le choix, la configuration et l'intégration des outils", "Tool selection, setup and integration"),
    ("La supervision par notre équipe", "Monitoring by our team"),
    ("Un bilan écrit chaque semaine les deux premiers mois", "A weekly written report for the first two months"),
    ("Les mises à jour quand un meilleur outil sort", "Upgrades when a better tool comes out"),
    ("Le support par email et chat, 24h/24", "Email and chat support, 24/7"),
    ("Le contrat de confidentialité", "The NDA"),
    ("En option, quand vous grandissez", "Optional, as you grow"),
    ("Account manager attitré", "Dedicated account manager"),
    ("Engagement de niveau de service (SLA)", "Service level agreement (SLA)"),
    ("Mission ponctuelle plutôt qu'abonnement", "One-off project instead of a subscription"),
    # S13
    ("Questions fréquentes", "Frequently asked questions"),
    ("Comment se passe la mise en place concrètement ?", "How does setup actually work?"),
    ("On commence par l'audit, gratuit et sans engagement : vous remplissez le formulaire ou vous nous écrivez, et on vous répond par email. Pas d'appel à caler. Ensuite on configure les workflows, on teste, on ajuste. Les deux premiers mois, on vous envoie un point écrit chaque semaine pour s'assurer que tout tourne. Après ça, ça roule tout seul.",
     "We start with the audit, free and no commitment: fill in the form or email us, and we reply by email. No call to schedule. Then we set up the workflows, test and fine-tune. For the first two months, you get a written update every week to make sure everything runs. After that, it runs on its own."),
    ("Combien de temps avant que ça tourne ?", "How long before it's up and running?"),
    ("De l'audit à la mise en route, moins d'une semaine. Notre équipe a déjà tout ce qu'il faut pour démarrer : pas de délai d'installation, pas d'accès à négocier pendant des semaines.",
     "Under a week from audit to launch. Our team already has everything needed to start: no setup delays, no weeks spent sorting out access."),
    ("Comment je reçois les résultats ?", "How do I get the results?"),
    ("Dans ce que vous utilisez déjà : email, Slack, Notion, votre CRM. Les sorties arrivent là où vous les attendez, dans le format que vous voulez. Pas de nouvelle plateforme, pas de connexion supplémentaire.",
     "In the tools you already use: email, Slack, Notion, your CRM. Output lands where you expect it, in the format you want. No new platform, no extra login."),
    ("Qui fait le travail : une IA ou une personne ?", "Who does the work: AI or a person?"),
    ("Les deux. Les outils IA exécutent les tâches. Notre équipe les choisit, les configure, contrôle les résultats et intervient dès que quelque chose sort de l'ordinaire. Les cas qui demandent votre jugement vous sont remontés.",
     "Both. AI tools carry out the tasks. Our team picks them, sets them up, checks the output and steps in as soon as something is out of the ordinary. Anything that needs your judgment is passed to you."),
    ("Mes données sont-elles en sécurité ?", "Is my data safe?"),
    ("Chaque collaboration est encadrée par un contrat de confidentialité signé. Aucune donnée interne, aucun accès sensible ne sort du périmètre convenu. On ne revend rien, on ne partage rien.",
     "Every engagement is covered by a signed NDA. No internal data or sensitive access leaves the agreed scope. We don't sell anything, we don't share anything."),
    ("Puis-je arrêter quand je veux ?", "Can I stop whenever I want?"),
    ("Oui, il n'y a pas d'engagement minimum.", "Yes. There's no minimum term."),
    ("Dans quelles langues travaillez-vous ?", "Which languages do you work in?"),
    ("Français, anglais, espagnol, italien et russe. Vos clients sont servis dans leur langue, sans erreur de registre.", "English, French, Spanish, Italian and Russian. Your customers are served in their own language, in the right tone."),
    # S14
    ("Vous ne prenez aucun risque", "No risk on your side"),
    ("Notre truc, c'est de construire des systèmes solides. Pas des automatisations qui impressionnent la première semaine et tombent en panne la deuxième.",
     "We build systems that last. Not automations that impress in week one and break in week two."),
    ("Audit gratuit.", "Free audit."),
    ("Vous repartez avec la liste de ce qui peut être automatisé, même si vous n'allez pas plus loin.", "You get a list of what can be automated, even if you go no further."),
    ("Pas d'engagement minimum.", "No minimum term."),
    ("Vous restez parce que ça marche, pas parce qu'un contrat vous retient.", "You stay because it works, not because a contract holds you."),
    ("Pas de frais cachés.", "No hidden fees."),
    ("La formule choisie, c'est ce que vous payez.", "The plan you pick is what you pay."),
    ("Ajustements inclus.", "Adjustments included."),
    ("Tant que ça ne tourne pas comme prévu, on règle.", "Until it runs as planned, we keep tuning."),
    ("<b>Confidentialité signée</b> dès le départ.", "<b>Signed NDA</b> from day one."),
    # S15
    ("Parlez-nous de ce que vous voulez déléguer", "Tell us what you want to hand off"),
    ("Pas de recrutement. Pas de formation. Pas de mise à jour à gérer. Des résultats dès la première semaine.", "No hiring. No training. No updates to manage. Results from the first week."),
    ("Pas d'appel, pas de visio : tout se fait par écrit", "No calls, no video meetings: everything is done in writing"),
    ("Gratuit et sans engagement", "Free and no commitment"),
    ("On vous répond par email en moins de 24 heures", "We reply by email within 24 hours"),
    ("Vous recevez ce qui peut être automatisé chez vous, et ce que ça vous fera gagner", "You find out what can be automated in your business, and what it will save you"),
    ("Vous préférez écrire directement ?", "Prefer to write directly?"),
    ("<label for=\"f-name\">Nom</label>", "<label for=\"f-name\">Name</label>"),
    ("Email professionnel", "Work email"),
    ("Ce qui vous prend le plus de temps", "What takes up most of your time"),
    ("Ne pas remplir", "Leave empty"),
    ("Envoyer ma demande d'audit", "Send my audit request"),
    ("Vos informations servent uniquement à vous répondre.", "We only use your details to reply to you."),
    (">Politique de confidentialité<", ">Privacy policy<"),
    # S16
    (">Mentions légales<", ">Legal notice<"),
    (">CGV<", ">Terms<"),
    ('href="/en/privacy/">Confidentialité<', 'href="/en/privacy/">Privacy<'),
    # JS
    ('" tâches" : " tâche")', '" tasks" : " task")'),
    ("que MADADESK peut prendre en charge. Ajoutées automatiquement à votre demande d'audit.", "MADADESK can take on. Added to your audit request automatically."),
    ('"Ce qui me prend du temps :\\n"', '"What takes up my time:\\n"'),
    ("L'envoi n'a pas abouti. Écrivez-nous directement à contact@madadesk.agency.", "Your message couldn't be sent. Email us directly at contact@madadesk.agency."),
    ("Renseignez votre nom, un email valide et votre besoin pour envoyer la demande.", "Enter your name, a valid email and what you need to send your request."),
]

FAQ_EN = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "How does setup actually work?", "acceptedAnswer": {"@type": "Answer", "text": "We start with a free, no-commitment audit by email. Then we set up the workflows, test and fine-tune. For the first two months, you get a written update every week."}},
    {"@type": "Question", "name": "How do I get the results?", "acceptedAnswer": {"@type": "Answer", "text": "In the tools you already use: email, Slack, Notion, your CRM. No new platform to learn."}},
    {"@type": "Question", "name": "Is my data safe?", "acceptedAnswer": {"@type": "Answer", "text": "Every engagement is covered by a signed NDA. We don't sell anything, we don't share anything."}},
    {"@type": "Question", "name": "Can I stop whenever I want?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. There's no minimum term."}}
  ]
}
</script>'''

missing = []
for a, b in STRUCT:
    if a not in s: missing.append(a)
    s = s.replace(a, b)
s = re.sub(r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "FAQPage".*?</script>', FAQ_EN, s, count=1, flags=re.S)
# Pages métiers : uniquement en français
s = re.sub(r'<h3><a href="/[a-z-]+/">(.*?)</a></h3>', r'<h3>\1</h3>', s)
s = re.sub(r' <a href="/(assistant-virtuel|support-client)/">[^<]*</a></p>', '</p>', s)
s = re.sub(r'    <nav class="footer-services".*?</nav>\n', '', s)
for a, b in sorted(TEXT, key=lambda p: -len(p[0])):
    if a in s:
        s = s.replace(a, b)
    else:
        missing.append(a)
# commentaires du code laissés en français : sans effet pour le visiteur
os.makedirs(os.path.join(BASE, "en"), exist_ok=True)
open(os.path.join(BASE, "en", "index.html"), "w", encoding="utf-8").write(s)
if missing:
    print("NON TROUVÉ :"); [print("  -", m[:90]) for m in missing]
else:
    print("en/index.html généré")
