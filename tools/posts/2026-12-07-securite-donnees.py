POST = dict(
  slug="externaliser-securite-donnees",
  date="2026-12-07",
  title="Externaliser sans exposer vos données : accès, mots de passe, RGPD",
  seo_title="Externaliser en sécurité : accès, mots de passe et RGPD | MADADESK",
  desc="Ce qu'il faut mettre en place avant de confier vos emails ou votre back-office à un prestataire : accès limités, mots de passe, RGPD, contrat de confidentialité, et ce qu'on fait le jour où on arrête.",
  intro="Confier vos emails ou votre back-office à quelqu'un d'extérieur, c'est lui ouvrir des comptes qui contiennent vos fichiers clients et vos factures. Beaucoup de dirigeants posent la question de la sécurité avant celle du prix, et ils ont raison. Voici ce qu'il faut régler avant le premier jour, quel que soit le prestataire.",
  service=("/assistant-virtuel/", "Voir notre offre d'assistant virtuel"),
  body="""
<h2>Commencez par la liste des accès</h2>
<p>Reprenez les tâches que vous voulez déléguer et notez, pour chacune, l'outil qu'il faut ouvrir. Répondre aux clients demande la boîte du service client. Ça ne demande pas votre boîte personnelle, ni l'accès à la banque.</p>
<p>Cette liste fixe le périmètre. Tout ce qui n'y figure pas reste fermé. Si une nouvelle tâche arrive plus tard, vous ajoutez l'accès correspondant à ce moment-là.</p>

<h2>Un compte par personne, jamais le vôtre</h2>
<p>La plupart des outils permettent de créer un compte collaborateur avec des droits réduits : Google Workspace, Microsoft 365, Shopify, les logiciels de facturation et de réservation. Créez-en un au nom de la personne qui travaille pour vous, avec les seuls droits dont elle a besoin.</p>
<p>Si vous partagez votre propre identifiant, vous ne savez plus qui a fait quoi, et pour couper l'accès vous devez changer votre mot de passe partout où vous l'utilisez. Avec un compte dédié, l'historique montre qui a fait chaque action, et vous fermez ce compte sans toucher au vôtre.</p>

<h2>Les mots de passe ne passent pas par email</h2>
<p>Un mot de passe envoyé par email ou par WhatsApp reste dans l'historique des deux côtés. Si un outil ne propose pas de compte collaborateur, partagez l'accès avec un gestionnaire de mots de passe qui permet le partage, comme Bitwarden ou 1Password. La personne se connecte sans lire le mot de passe, et vous retirez le partage en un clic.</p>
<p>Gardez la double authentification sur vos comptes. Sur un compte collaborateur, elle se règle sur le téléphone de la personne qui l'utilise. Sur un accès partagé, prévoyez avec votre prestataire qui reçoit le code et comment.</p>

<h2>Ce que le RGPD vous demande</h2>
<p>Si votre prestataire manipule des données personnelles pour votre compte (noms, emails, adresses de vos clients), le RGPD le considère comme votre sous-traitant. L'article 28 impose alors un contrat écrit qui précise ce qu'il a le droit de faire avec ces données, pour combien de temps, et ce qu'il en fait à la fin de la mission.</p>
<p>Si l'équipe travaille hors de l'Union européenne, il s'agit aussi d'un transfert de données. Madagascar ne fait pas partie des pays que la Commission européenne reconnaît comme offrant une protection adéquate. Le transfert s'encadre donc en général avec les clauses contractuelles types publiées par la Commission. Posez la question à tout prestataire, nous compris, et gardez le document avec votre registre des traitements.</p>
<p>Si un doute subsiste sur votre cas, le site de la CNIL détaille ces obligations, et un juriste peut vérifier votre contrat.</p>

<h2>Le contrat de confidentialité</h2>
<p>Le RGPD couvre les données personnelles. Vos tarifs, vos marges, vos fournisseurs et vos projets n'en font pas partie. Un contrat de confidentialité, signé avant le premier accès, couvre ces informations-là. Lisez ce qu'il prévoit à la fin de la mission, et sa durée : la confidentialité doit continuer après l'arrêt de la collaboration.</p>

<h2>Le jour où vous arrêtez</h2>
<p>Préparez la sortie dès le départ, c'est le moment où les accès oubliés restent ouverts. Le jour de l'arrêt :</p>
<ul>
<li>désactivez les comptes collaborateurs ;</li>
<li>retirez les partages du gestionnaire de mots de passe ;</li>
<li>changez les mots de passe que vous n'avez pas pu partager autrement ;</li>
<li>récupérez les documents de travail : réponses types, procédures, fichiers de suivi ;</li>
<li>demandez la confirmation écrite que les copies de vos données ont été supprimées.</li>
</ul>
<p>Si vous avez tenu la liste d'accès du début à jour, vous savez exactement quoi fermer.</p>

<h2>Les questions à poser à un prestataire</h2>
<ul>
<li>De quels accès avez-vous besoin, outil par outil ?</li>
<li>Qui, chez vous, verra mes données ?</li>
<li>Signez-vous un contrat de confidentialité avant de commencer ?</li>
<li>Comment encadrez-vous le transfert de données si vous travaillez hors de l'UE ?</li>
<li>Que faites-vous de mes données à la fin de la mission ?</li>
</ul>
<p>Demandez les réponses par écrit.</p>

<h2>Chez MADADESK</h2>
<p>Nous travaillons avec des accès limités à ce que les tâches demandent, et vous pouvez en retirer un à tout moment. Chaque collaboration commence par un contrat de confidentialité signé. La liste des accès se fait pendant le cadrage, avant le premier jour de travail.</p>
""",
  faq=[
    ("Faut-il donner son mot de passe à un assistant externalisé ?",
     "Non. Créez-lui un compte collaborateur avec des droits limités. Si l'outil ne le permet pas, partagez l'accès avec un gestionnaire de mots de passe plutôt que par email."),
    ("Le RGPD interdit-il de travailler avec une équipe hors de l'UE ?",
     "Non, mais le transfert doit être encadré, en général par les clauses contractuelles types de la Commission européenne, et un contrat de sous-traitance doit fixer ce que le prestataire fait de vos données."),
    ("Un contrat de confidentialité suffit-il ?",
     "Il protège vos informations commerciales. Pour les données personnelles de vos clients, il faut aussi le contrat de sous-traitance prévu par l'article 28 du RGPD."),
    ("Que faire à la fin de la mission ?",
     "Désactivez les comptes, retirez les partages, changez les mots de passe partagés, récupérez vos documents de travail et demandez la confirmation écrite de suppression des données."),
  ],
)
