# Données des pages métiers. Génère tools/pages/<slug>.body.html
# puis lancer : python3 tools/build_pages.py
import pathlib, html
ROOT = pathlib.Path(__file__).resolve().parent

M = [
dict(slug="community-management", nav="Community management",
 title="Community management et e-réputation | MADADESK",
 desc="Publication sur vos réseaux, réponses aux commentaires et aux messages, veille de votre réputation en ligne. Avec l'aide de l'IA et une relecture humaine. Audit gratuit.",
 h1="Vos réseaux tenus à jour. Votre réputation surveillée.",
 sub="Publications, commentaires, messages privés, mentions de votre marque : l'équipe MADADESK s'en occupe, avec l'aide de l'IA et une relecture humaine avant chaque publication.",
 intro="Instagram, Facebook, LinkedIn, TikTok, X, Reddit : vous restez présent partout, sans y passer vos journées.",
 facts=["Toutes les plateformes", "Relecture humaine", "Reporting mensuel"],
 legend="Qu'est-ce qui vous manque sur vos réseaux ?",
 items=["Publier régulièrement", "Créer les visuels et les textes", "Répondre aux commentaires", "Répondre aux messages privés", "Modérer les commentaires indésirables", "Surveiller ce qui se dit de votre marque", "Réagir vite à un avis ou un post négatif", "Suivre les chiffres chaque mois"],
 svc_title="Ce qu'on prend en charge",
 svc_lead="Toute la vie de vos comptes, de la publication à la réponse.",
 svc=[("Calendrier éditorial","On propose les sujets du mois, vous validez, on programme."),("Contenus","Textes, visuels et formats courts adaptés à chaque plateforme."),("Commentaires et messages","Réponses rapides, dans votre ton, relues avant envoi."),("Modération","Spam, insultes et faux comptes traités selon vos règles."),("Veille de réputation","On surveille les mentions de votre marque sur les réseaux, les forums et les sites d'avis."),("Gestion des crises","Un post ou un avis négatif vous est signalé tout de suite, avec une proposition de réponse."),("Reporting mensuel","Audience, engagement, sujets qui marchent, ce qui se dit de la marque.")],
 qui=[("Marques et e-commerce","Une présence régulière et des clients qui ont une réponse."),("Coachs et créateurs","Vos messages et commentaires gérés, pour vous concentrer sur vos contenus."),("PME et commerces","Des réseaux actifs sans recruter de community manager."),("Agences","Un renfort pour gérer plus de comptes clients.")],
 meca_t="L'IA propose. Une personne valide.", meca_l="L'IA aide à écrire vite et à repérer les mentions. Une personne de l'équipe relit tout avant publication.",
 ctl=[("Votre ton","On écrit comme votre marque, avec vos mots et vos limites."),("Validation","Vous validez le calendrier et les contenus sensibles avant publication."),("Alerte rapide","Les situations délicates vous sont remontées tout de suite."),("Vos comptes","Accès limités, retirables à tout moment, contrat de confidentialité signé.")],
 faq=[("Vous créez aussi les visuels ?","Oui, à partir de votre charte graphique et de vos photos. Pour des visuels très spécifiques, on part de vos éléments."),("Sur quelles plateformes ?","Instagram, Facebook, LinkedIn, TikTok, X et Reddit, et d'autres selon vos besoins."),("Est-ce que je valide avant publication ?","Oui. Vous validez le calendrier, et les publications sensibles vous sont soumises avant de partir."),("Comment surveillez-vous ma réputation ?","On suit les mentions de votre marque sur les réseaux, les forums et les sites d'avis, et on vous alerte en cas de sujet négatif.")],
 final="Dites-nous où vous en êtes sur vos réseaux", label="Vos réseaux et ce qui vous manque", prefix="Sur mes réseaux :"),

dict(slug="chat-en-direct", nav="Chat en direct",
 title="Chat en direct : site, WhatsApp, Messenger | MADADESK",
 desc="Les messages de votre site, WhatsApp et Messenger pris en charge rapidement, de jour comme de nuit, avec l'aide de l'IA et une relecture humaine. Audit gratuit.",
 h1="Chaque message reçoit une réponse. Rapidement.",
 sub="Chat de votre site, WhatsApp, Messenger, messages Instagram : l'équipe MADADESK répond à vos visiteurs et à vos clients, avec l'aide de l'IA et une relecture humaine.",
 intro="Un visiteur qui attend trop longtemps part ailleurs. On répond vite, y compris le soir et le week-end.",
 facts=["Équipe humaine 24h/24, 7j/7", "Français, anglais, espagnol, italien", "Dans vos outils actuels"],
 legend="Où vos clients vous écrivent-ils ?",
 items=["Chat sur votre site", "WhatsApp", "Messenger", "Messages Instagram", "Questions avant achat", "Suivi de commande", "Prise de rendez-vous", "Messages le soir et le week-end"],
 svc_title="Ce qu'on prend en charge", svc_lead="Une réponse rapide et juste, quel que soit le canal.",
 svc=[("Chat du site","Réponses aux visiteurs pendant qu'ils sont encore sur votre site."),("WhatsApp et Messenger","Questions, commandes, rendez-vous, suivi."),("Questions avant achat","Conseil produit, disponibilité, délais : on aide le visiteur à se décider."),("Suivi et SAV","Où est ma commande, comment faire un retour, à quel moment je suis livré."),("Prise de rendez-vous","Créneaux proposés et confirmés directement dans la conversation."),("Transfert à votre équipe","Les demandes commerciales importantes vous sont transmises avec le contexte.")],
 qui=[("Boutiques en ligne","Moins de paniers abandonnés, plus de questions résolues."),("Services et prestataires","Des demandes de devis traitées même hors horaires."),("Tourisme et location","Des voyageurs rassurés, avant et pendant leur séjour."),("Formations et coachs","Des prospects qui ont une réponse au moment où ils hésitent.")],
 meca_t="L'IA prépare. Une personne répond.", meca_l="L'IA trie les messages et propose une réponse. Une personne de l'équipe relit et envoie.",
 ctl=[("Pas de réponse inventée","On s'appuie sur vos informations et vos règles, rien d'autre."),("Votre ton","Tutoiement ou vouvoiement, formules, emojis : comme vous."),("Escalade","Les cas sensibles et les grosses opportunités vous sont transmis tout de suite."),("Vos outils","On travaille dans votre outil de chat actuel, avec des accès limités.")],
 faq=[("Faut-il installer un nouvel outil de chat ?","Non. On travaille dans celui que vous utilisez déjà. Si vous n'en avez pas, on vous conseille lors de l'audit."),("Répondez-vous vraiment la nuit ?","L'équipe peut assurer une présence 24h/24, 7j/7. Les horaires exacts sont fixés avec vous lors de l'audit."),("C'est un chatbot ?","Non. L'IA aide à préparer les réponses, mais c'est une personne de l'équipe qui répond."),("Dans quelles langues ?","Français, anglais, espagnol et italien.")],
 final="Dites-nous où vos clients vous écrivent", label="Vos canaux de messages", prefix="Mes canaux de messages :"),

dict(slug="avis-clients", nav="Avis clients",
 title="Avis clients et satisfaction : Google, Trustpilot | MADADESK",
 desc="Collecte d'avis, réponses aux avis Google et Trustpilot, suivi de la satisfaction client. Avec l'aide de l'IA et une relecture humaine. Audit gratuit.",
 h1="Plus d'avis. De meilleures réponses.",
 sub="Collecte d'avis, réponses aux avis Google et Trustpilot, suivi de la satisfaction : l'équipe MADADESK s'en occupe, avec l'aide de l'IA et une relecture humaine.",
 intro="Vos futurs clients lisent vos avis, et la façon dont vous y répondez. On s'assure que chaque avis reçoit une réponse soignée.",
 facts=["Google, Trustpilot et autres", "Relecture humaine", "Rapport régulier"],
 legend="Où en sont vos avis ?",
 items=["Répondre aux avis Google", "Répondre aux avis Trustpilot", "Demander des avis aux clients satisfaits", "Gérer les avis négatifs", "Suivre la note moyenne", "Mesurer la satisfaction (NPS, CSAT)", "Repérer les problèmes qui reviennent"],
 svc_title="Ce qu'on prend en charge", svc_lead="De la demande d'avis à l'analyse de ce que disent vos clients.",
 svc=[("Réponses aux avis","Chaque avis reçoit une réponse adaptée, relue avant publication."),("Avis négatifs","Une réponse posée, et une alerte pour que vous puissiez régler le problème."),("Collecte d'avis","Demandes d'avis envoyées au bon moment à vos clients satisfaits."),("Satisfaction client","Questionnaires courts, suivi du NPS et du CSAT."),("Analyse","Les sujets qui reviennent dans les avis, positifs comme négatifs."),("Rapport","Un point régulier sur votre note, le volume d'avis et les tendances.")],
 qui=[("Commerces et restaurants","Une fiche Google soignée qui attire de nouveaux clients."),("Boutiques en ligne","Des avis Trustpilot qui rassurent avant l'achat."),("Hôtels, locations et tourisme","Des réponses rapides sur toutes les plateformes."),("Services et artisans","Une réputation qui se construit avis après avis.")],
 meca_t="L'IA rédige. Une personne relit.", meca_l="L'IA propose une réponse adaptée à chaque avis. Une personne de l'équipe la relit avant publication.",
 ctl=[("Jamais de faux avis","On aide vos vrais clients à laisser un avis. On n'en fabrique aucun."),("Réponses personnalisées","Pas de réponse copiée-collée : chaque avis est traité pour ce qu'il dit."),("Alerte rapide","Un avis négatif vous est signalé tout de suite."),("Vos comptes","Accès limités et contrat de confidentialité signé.")],
 faq=[("Pouvez-vous supprimer les mauvais avis ?","Non, et on ne le promet pas. On y répond correctement, et on signale aux plateformes les avis qui enfreignent leurs règles."),("Écrivez-vous de faux avis ?","Jamais. On aide uniquement vos vrais clients à laisser leur avis."),("Sur quelles plateformes ?","Google, Trustpilot, et les autres plateformes où vos clients laissent des avis."),("Je valide les réponses ?","Vous pouvez valider les réponses aux avis sensibles. Pour les autres, on suit les règles définies ensemble.")],
 final="Parlez-nous de vos avis clients", label="Vos plateformes d'avis et ce qui vous manque", prefix="Mes avis clients :"),

dict(slug="facturation-relances", nav="Facturation et relances",
 title="Facturation et relance des impayés | MADADESK",
 desc="Création et envoi des factures, relance des impayés, suivi des fournisseurs. Avec l'aide de l'IA et une vérification humaine. Audit gratuit, sans engagement.",
 h1="Vos factures partent. Vos clients paient.",
 sub="Création et envoi des factures, relances des impayés, suivi des fournisseurs : l'équipe MADADESK s'en occupe, avec l'aide de l'IA et une vérification humaine.",
 intro="Relancer un client n'est agréable pour personne. On le fait pour vous, avec tact et régularité.",
 facts=["Dans votre outil de facturation", "Relances polies et régulières", "Vérification humaine"],
 legend="Qu'est-ce qui traîne dans votre facturation ?",
 items=["Créer et envoyer les factures", "Relancer les factures impayées", "Relancer les devis sans réponse", "Suivre les paiements reçus", "Gérer les factures fournisseurs", "Préparer les éléments pour le comptable", "Mettre à jour le tableau de suivi"],
 svc_title="Ce qu'on prend en charge", svc_lead="Le suivi administratif qui fait rentrer l'argent.",
 svc=[("Factures","Création et envoi dans votre outil, selon vos modèles."),("Relance des impayés","Des relances régulières et courtoises, de plus en plus fermes si besoin, selon vos règles."),("Suivi des devis","Les devis sans réponse sont relancés au bon moment."),("Rapprochement","On suit qui a payé, qui est en retard, et on tient le tableau à jour."),("Fournisseurs","Réception, classement et suivi des factures fournisseurs."),("Préparation comptable","Pièces classées et prêtes pour votre expert-comptable.")],
 qui=[("Indépendants et freelances","Vous facturez, on relance."),("PME et prestataires","Une trésorerie plus régulière sans y passer vos fins de mois."),("Agences","Facturation des projets et suivi des acomptes."),("E-commerce B2B","Factures et relances des comptes professionnels.")],
 meca_t="L'IA prépare. Une personne vérifie.", meca_l="L'IA prépare les factures et les relances. Une personne de l'équipe vérifie chaque montant et chaque destinataire avant envoi.",
 ctl=[("Vérification des montants","Chaque facture et chaque relance est contrôlée avant de partir."),("Vos règles","Délais, ton, étapes de relance : c'est vous qui décidez."),("Pas d'accès à vos fonds","On envoie des factures et des relances. On ne touche pas à vos comptes bancaires."),("Confidentialité","Accès limités et contrat de confidentialité signé.")],
 faq=[("Dans quel outil de facturation ?","Dans celui que vous utilisez déjà. Si vous n'en avez pas, on vous conseille lors de l'audit."),("Avez-vous accès à mon compte bancaire ?","Non. On prépare et on envoie les factures et les relances, on suit les paiements à partir des informations que vous partagez."),("Les relances peuvent-elles fâcher mes clients ?","Elles suivent le ton et les étapes que vous validez. Les cas délicats vous sont remontés avant toute relance ferme."),("Faites-vous la comptabilité ?","Non. On prépare et on classe les pièces pour votre expert-comptable.")],
 final="Dites-nous ce qui traîne dans votre facturation", label="Votre facturation et ce qui traîne", prefix="Ma facturation :"),

dict(slug="back-office-e-commerce", nav="Back-office e-commerce",
 title="Back-office e-commerce : commandes, stocks, expéditions | MADADESK",
 desc="Suivi des commandes, synchronisation Shopify, WooCommerce et Prestashop, expéditions, fiches produits. Avec l'aide de l'IA et une vérification humaine. Audit gratuit.",
 h1="Votre boutique tourne. Même quand vous n'êtes pas là.",
 sub="Commandes, stocks, expéditions, fiches produits : l'équipe MADADESK gère le back-office de votre boutique, avec l'aide de l'IA et une vérification humaine.",
 intro="Shopify, WooCommerce, Prestashop : on travaille dans votre boutique et vos outils actuels.",
 facts=["Shopify, WooCommerce, Prestashop", "Alertes sur les anomalies", "Vérification humaine"],
 legend="Qu'est-ce qui vous prend du temps dans votre boutique ?",
 items=["Suivre les commandes", "Gérer les expéditions et les transporteurs", "Mettre à jour les stocks", "Créer et corriger les fiches produits", "Gérer les retours et les remboursements", "Répondre aux clients", "Repérer les commandes bloquées"],
 svc_title="Ce qu'on prend en charge", svc_lead="Les tâches répétitives qui font tourner une boutique en ligne.",
 svc=[("Commandes","Suivi, vérification, traitement des commandes bloquées ou incomplètes."),("Expéditions","Étiquettes, transporteurs, numéros de suivi, colis en retard."),("Stocks","Mise à jour et alertes avant la rupture."),("Fiches produits","Création, traduction, correction, mise en forme."),("Retours et remboursements","Traités selon votre politique, avec suivi client."),("Alertes","Paiement refusé, commande en double, anomalie de stock : on vous prévient.")],
 qui=[("Boutiques Shopify","Un back-office tenu à jour sans y passer vos soirées."),("Boutiques WooCommerce et Prestashop","Les mêmes tâches, dans votre outil."),("Marques en croissance","Un renfort pour les soldes, les fêtes et les lancements."),("Vendeurs multicanaux","Site, marketplaces et réseaux suivis au même endroit.")],
 meca_t="L'IA repère. Une personne agit.", meca_l="L'IA repère les anomalies et prépare le travail. Une personne de l'équipe vérifie et agit dans votre boutique.",
 ctl=[("Rien sans vérification","Chaque modification importante est contrôlée avant d'être appliquée."),("Vos règles","Politique de retour, gestes commerciaux, priorités : c'est vous qui décidez."),("Accès limités","Un compte collaborateur avec les droits nécessaires, rien de plus."),("Confidentialité","Contrat de confidentialité signé.")],
 faq=[("Sur quelles plateformes ?","Shopify, WooCommerce et Prestashop, et d'autres outils selon votre boutique."),("Avez-vous besoin de mes identifiants ?","Non. Vous créez un compte collaborateur avec les droits nécessaires, que vous pouvez retirer à tout moment."),("Gérez-vous aussi le service client ?","Oui, si vous le souhaitez. Voir notre page support client."),("Et pendant les pics d'activité ?","On s'organise avec vous à l'avance pour absorber les périodes chargées.")],
 final="Parlez-nous de votre boutique", label="Votre boutique et ce qui vous prend du temps", prefix="Ma boutique :"),

dict(slug="montage-video", nav="Montage vidéo",
 title="Clipping et montage vidéo courte : Reels, Shorts, TikTok | MADADESK",
 desc="Vos longues vidéos découpées en Reels, Shorts et TikToks, sous-titrées et prêtes à publier. Audit gratuit, sans engagement.",
 h1="Une vidéo longue. Dix vidéos courtes.",
 sub="Vos lives, podcasts, formations et interviews découpés en Reels, Shorts et TikToks, sous-titrés et livrés prêts à publier.",
 intro="Vous filmez une fois, on en tire des clips pour toute la semaine.",
 facts=["Sous-titres inclus", "Formats verticaux", "Livrés prêts à publier"],
 legend="Quelles vidéos avez-vous déjà ?",
 items=["Lives et webinaires", "Podcasts filmés", "Formations et cours", "Interviews et conférences", "Vidéos YouTube", "Sous-titres à ajouter", "Publication des clips"],
 svc_title="Ce qu'on prend en charge", svc_lead="De la vidéo brute au clip publié.",
 svc=[("Repérage des moments forts","On choisit les passages qui accrochent, avec l'aide de l'IA, puis on valide à l'œil."),("Découpage et montage","Formats verticaux pour Reels, Shorts et TikTok."),("Sous-titres","Sous-titres lisibles, relus, dans votre style."),("Titres et descriptions","Accroches et légendes pour chaque clip."),("Publication","Programmation sur vos comptes, si vous le souhaitez."),("Bibliothèque","Tous vos clips rangés et faciles à retrouver.")],
 qui=[("Coachs et formateurs","Vos lives et cours transformés en contenu régulier."),("Podcasteurs et créateurs","Des extraits pour faire découvrir chaque épisode."),("Entreprises","Conférences, interviews et témoignages valorisés."),("Agences","Un renfort pour produire plus de clips pour vos clients.")],
 meca_t="L'IA repère. Une personne monte.", meca_l="L'IA aide à repérer les passages forts et à générer les sous-titres. Une personne de l'équipe choisit, monte et relit.",
 ctl=[("Sous-titres relus","Pas de faute laissée par la transcription automatique."),("Votre style","Polices, couleurs, logo : on suit votre charte."),("Validation","Vous validez les premiers clips, puis on suit le même style."),("Vos fichiers","Partagés dans votre espace habituel : Drive, Dropbox, Notion.")],
 faq=[("Combien de clips par vidéo ?","Cela dépend de la durée et du contenu. On le définit ensemble lors de l'audit."),("Quels formats livrez-vous ?","Des vidéos verticales prêtes pour Reels, Shorts et TikTok, et d'autres formats sur demande."),("Publiez-vous les clips ?","Oui, si vous le souhaitez. Sinon on vous les livre prêts à publier."),("Comment je vous envoie mes vidéos ?","Par un lien de partage : Drive, Dropbox, WeTransfer ou votre outil habituel.")],
 final="Parlez-nous de vos vidéos", label="Vos vidéos et ce que vous voulez en faire", prefix="Mes vidéos :"),

dict(slug="referencement-ia", nav="Visibilité dans les IA",
 title="Visibilité dans les IA (GEO) : ChatGPT, Perplexity, Gemini | MADADESK",
 desc="Faites citer votre entreprise par ChatGPT, Perplexity et Gemini : contenus structurés, fiables et à jour. Audit gratuit, sans engagement.",
 h1="Quand on demande à ChatGPT, il parle de vous.",
 sub="De plus en plus de clients posent leurs questions à ChatGPT, Perplexity ou Gemini. On travaille vos contenus pour que ces IA citent votre entreprise.",
 intro="C'est le référencement pour les IA, aussi appelé GEO : des informations claires, fiables et faciles à reprendre.",
 facts=["ChatGPT, Perplexity, Gemini", "Contenus vérifiés", "Suivi régulier"],
 legend="Où en êtes-vous ?",
 items=["Savoir si les IA citent mon entreprise", "Corriger des informations fausses", "Créer des pages claires sur mes services", "Rédiger une FAQ complète", "Être présent sur les bons annuaires", "Suivre l'évolution dans le temps"],
 svc_title="Ce qu'on prend en charge", svc_lead="Rendre votre entreprise facile à comprendre et à citer.",
 svc=[("Diagnostic","On interroge les principales IA sur votre domaine et on regarde si et comment elles parlent de vous."),("Contenus structurés","Pages de services, FAQ et fiches claires, avec des informations précises."),("Données techniques","Balisage et informations structurées pour aider les moteurs à vous comprendre."),("Présence en ligne","Annuaires, fiches et profils cohérents partout."),("Corrections","Informations obsolètes ou fausses repérées et corrigées à la source."),("Suivi","Un point régulier sur la façon dont les IA citent votre entreprise.")],
 qui=[("PME et commerces","Être recommandé quand un client cherche votre service."),("Prestataires et cabinets","Apparaître dans les réponses sur votre spécialité."),("E-commerce","Des produits mieux décrits et plus souvent cités."),("Marques","Une image juste dans les réponses des IA.")],
 meca_t="Des faits, pas des promesses.", meca_l="Personne ne contrôle les réponses des IA. On met toutes les chances de votre côté avec des informations claires, fiables et à jour.",
 ctl=[("Informations vérifiées","Uniquement des faits exacts sur votre entreprise."),("Pas de manipulation","Pas de faux avis ni de faux contenus : on travaille sur du vrai."),("Mesure","On suit dans le temps la façon dont les IA parlent de vous."),("Complémentaire du SEO","Ce travail aide aussi votre référencement sur Google.")],
 faq=[("Pouvez-vous garantir que ChatGPT me citera ?","Non, personne ne le peut. On améliore les informations disponibles sur vous pour augmenter vos chances d'être cité."),("Quelle différence avec le SEO ?","Le SEO vise le classement dans Google. Le GEO vise les réponses des IA. Les deux se renforcent."),("Combien de temps pour voir un effet ?","Cela dépend de votre secteur et de votre présence actuelle. On fait un premier diagnostic lors de l'audit."),("Quelles IA suivez-vous ?","Principalement ChatGPT, Perplexity et Gemini.")],
 final="Voyons comment les IA parlent de vous", label="Votre activité et votre site", prefix="Ma visibilité dans les IA :"),

dict(slug="marketing-contenu", nav="Marketing et contenu",
 title="Marketing et contenu : articles, newsletters, emails | MADADESK",
 desc="Articles SEO, newsletters, séquences email, synthèses de veille. Rédigés avec l'aide de l'IA et relus par une personne. Audit gratuit, sans engagement.",
 h1="Du contenu régulier. Sans y passer vos week-ends.",
 sub="Articles de blog, newsletters, séquences email, veille concurrentielle : l'équipe MADADESK les rédige avec l'aide de l'IA, et une personne relit tout.",
 intro="Un rythme de publication tenu, des textes justes, dans votre ton.",
 facts=["Relecture humaine", "Votre ton", "Calendrier tenu"],
 legend="Quels contenus vous manquent ?",
 items=["Articles de blog optimisés pour Google", "Newsletter régulière", "Séquences email automatiques", "Pages de vente et fiches produits", "Veille sur vos concurrents", "Traduction de vos contenus"],
 svc_title="Ce qu'on prend en charge", svc_lead="Les contenus qui font venir et revenir vos clients.",
 svc=[("Articles SEO","Recherche des sujets, rédaction, optimisation et mise en ligne."),("Newsletters","Rédaction et envoi à votre liste, au rythme choisi."),("Séquences email","Bienvenue, relance de panier, suivi après achat."),("Textes de vente","Pages de service, fiches produits, présentations."),("Veille concurrentielle","Une synthèse régulière de ce que font vos concurrents."),("Traduction","Vos contenus adaptés en anglais, espagnol et italien.")],
 qui=[("PME et prestataires","Un blog et une newsletter enfin réguliers."),("E-commerce","Des fiches et des emails qui font vendre."),("Coachs et formateurs","Du contenu qui nourrit votre audience."),("Agences","Un renfort de rédaction pour vos clients.")],
 meca_t="L'IA rédige vite. Une personne relit.", meca_l="L'IA aide à préparer un premier jet. Une personne de l'équipe vérifie les faits, le ton et la qualité.",
 ctl=[("Faits vérifiés","Pas d'information inventée dans vos contenus."),("Votre ton","On apprend votre façon d'écrire et on s'y tient."),("Validation","Vous validez le calendrier et les contenus importants."),("Vos outils","WordPress, Shopify, Mailchimp, Brevo et les autres.")],
 faq=[("Les textes sont-ils écrits par une IA ?","L'IA aide à préparer un premier jet. Une personne de l'équipe réécrit, vérifie et adapte chaque texte."),("Publiez-vous directement sur mon site ?","Oui, si vous le souhaitez, dans votre outil actuel."),("Dans quelles langues ?","Français, anglais, espagnol et italien."),("Combien d'articles par mois ?","Cela dépend de vos objectifs et de la formule. On le définit lors de l'audit.")],
 final="Parlez-nous de vos besoins en contenu", label="Les contenus qui vous manquent", prefix="Mes besoins en contenu :"),

dict(slug="automatisation", nav="Automatisation",
 title="Automatisation de vos tâches et de vos communications | MADADESK",
 desc="Réponses types, routage des demandes, séquences de relance, synchronisation de vos outils. Mis en place et suivis pour vous. Audit gratuit, sans engagement.",
 h1="Ce qui se répète peut tourner tout seul.",
 sub="Réponses types, routage des demandes, relances automatiques, synchronisation de vos outils : on met en place les automatisations et on les surveille pour vous.",
 intro="On choisit les bons outils, on les configure, et une personne vérifie que tout fonctionne.",
 facts=["Dans vos outils actuels", "Surveillance humaine", "Un seul interlocuteur"],
 legend="Qu'est-ce que vous refaites à la main chaque semaine ?",
 items=["Copier des données d'un outil à l'autre", "Envoyer les mêmes réponses", "Transférer les demandes à la bonne personne", "Relancer les clients et les prospects", "Créer des rapports", "Mettre à jour le CRM", "Prévenir l'équipe d'un événement"],
 svc_title="Ce qu'on prend en charge", svc_lead="Les automatisations qui font gagner des heures chaque semaine.",
 svc=[("Réponses types","Modèles au ton de votre marque, prêts à l'emploi."),("Routage","Chaque demande arrive chez la bonne personne, automatiquement."),("Relances automatiques","Séquences d'emails pour prospects, clients et devis."),("Synchronisation","Vos outils se parlent : formulaire, CRM, tableur, boutique, agenda."),("Rapports","Tableaux et synthèses générés et envoyés automatiquement."),("Surveillance","Une personne vérifie que les automatisations tournent et corrige en cas de problème.")],
 qui=[("PME","Moins de saisie, moins d'erreurs, plus de temps."),("E-commerce","Commandes, clients et stocks synchronisés."),("Équipes commerciales","Prospects suivis et relancés sans oubli."),("Indépendants","Vos tâches répétitives qui tournent seules.")],
 meca_t="Les outils travaillent. Une personne surveille.", meca_l="Une automatisation qui casse sans que personne ne le voie coûte cher. On les surveille et on corrige.",
 ctl=[("Le bon outil","On choisit et on configure les outils adaptés à votre cas."),("Tests avant lancement","Chaque automatisation est testée avant d'être activée."),("Surveillance","Une personne vérifie régulièrement que tout fonctionne."),("Vos données","Accès limités et contrat de confidentialité signé.")],
 faq=[("Quels outils utilisez-vous ?","Ceux qui conviennent à votre cas, en priorité ceux que vous utilisez déjà. On vous les présente lors de l'audit."),("Dois-je payer des abonnements en plus ?","Parfois, un outil nécessite un abonnement. On vous le dit clairement avant de commencer."),("Que se passe-t-il si une automatisation casse ?","On le détecte et on corrige. Vous êtes prévenu si cela a eu un effet sur vos clients."),("Puis-je garder la main ?","Oui. Tout reste dans vos comptes, et on vous explique ce qui a été mis en place.")],
 final="Dites-nous ce que vous refaites chaque semaine", label="Les tâches que vous refaites à la main", prefix="Ce que je refais à la main :"),
]

def nbsp(t): return html.escape(t, quote=False).replace(" ?", " ?").replace(" :", " :")

def body(m):
    e = nbsp
    items = "\n".join(f'          <li><label><input type="checkbox" value="i{i}"> {e(t)}</label></li>' for i, t in enumerate(m["items"]))
    svc = "\n".join(f'      <div class="service"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in m["svc"])
    qui = "\n".join(f'      <div class="benefit"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in m["qui"])
    ctl = "\n".join(f'      <li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in m["ctl"])
    faqs = m["faq"] + [("Puis-je arrêter quand je veux ?", "Oui. Il n'y a pas d'engagement minimum.")]
    faq = "\n".join(f'      <div class="faq-item"><h3><button class="faq-q" id="q{i}" aria-expanded="false" aria-controls="a{i}">{e(q)}<span class="icon" aria-hidden="true"></span></button></h3><div class="faq-a" id="a{i}" hidden><p>{e(a)}</p></div></div>' for i, (q, a) in enumerate(faqs, 1))
    facts = "\n".join(f"        <li>{e(f)}</li>" for f in m["facts"])
    tpl = (ROOT / "pages" / "_metier.tpl.html").read_text(encoding="utf-8")
    rep = dict(NAV=e(m["nav"]), H1=e(m["h1"]), SUB=e(m["sub"]), INTRO=e(m["intro"]), FACTS=facts, LEGEND=e(m["legend"]), ITEMS=items,
               SVCT=e(m["svc_title"]), SVCL=e(m["svc_lead"]), SVC=svc, QUI=qui, MECAT=e(m["meca_t"]), MECAL=e(m["meca_l"]), CTL=ctl,
               FAQ=faq, FINAL=e(m["final"]), LABEL=e(m["label"]), SLUG=m["slug"], MAILSUBJ=m["nav"].replace(" ", "%20"))
    for k, v in rep.items(): tpl = tpl.replace("{{" + k + "}}", v)
    return tpl

if __name__ == "__main__":
    for m in M:
        (ROOT / "pages" / f'{m["slug"]}.body.html').write_text(body(m), encoding="utf-8")
        print(m["slug"])
