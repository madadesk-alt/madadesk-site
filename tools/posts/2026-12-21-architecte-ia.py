POST = dict(
  slug="architecte-ia-pme",
  date="2026-12-21",
  title="Architecte IA : concevoir son système d'IA avant d'acheter des outils",
  seo_title="Architecte IA pour PME : concevoir son système d'IA avant d'acheter des outils | MADADESK",
  desc="Ce que fait un architecte IA, pourquoi la solution la plus simple est souvent la bonne, la différence entre workflow et agent, et comment garder la main sur un système d'IA dans une petite entreprise.",
  intro="Beaucoup d'entreprises commencent l'IA par un abonnement : un assistant ici, un outil d'automatisation là, un chatbot sur le site. Au bout de quelques mois, il devient difficile de savoir ce qui tourne, avec quelles données, et qui vérifie le résultat. Un architecte IA fait l'inverse : il part de ce que vous voulez obtenir, puis choisit les outils.",
  service=("/#formules", "Voir nos formules"),
  body="""
<h2>Ce que fait un architecte IA</h2>
<p>Avant d'installer quoi que ce soit, il décide comment votre système d'IA va fonctionner : quelles tâches confier à l'IA, avec quels outils, comment ces outils se branchent à votre messagerie, à votre CRM ou à votre boutique en ligne, et à quel moment une personne valide. Vous recevez un plan écrit, que vous pouvez relire et discuter avant de dépenser un euro en abonnements.</p>

<h2>Le plus simple d'abord</h2>
<p>Anthropic, l'entreprise qui développe Claude, a publié un guide sur la construction de systèmes à base d'agents. Son conseil de départ : chercher la solution la plus simple possible, et n'ajouter de la complexité que lorsqu'elle améliore vraiment le résultat. Le guide note aussi que, pour beaucoup d'usages, un seul appel à un modèle, bien préparé et accompagné des bonnes informations, suffit.</p>
<p>Un besoin présenté comme un « agent IA » peut donc souvent se traiter avec un enchaînement fixe : un email arrive, l'IA le classe et prépare une réponse, une personne relit et envoie. C'est moins impressionnant à raconter, mais c'est plus prévisible et moins cher.</p>

<h2>Workflow ou agent : la différence qui compte</h2>
<p>Le même guide distingue deux familles. Dans un workflow, les étapes sont écrites à l'avance et l'IA intervient à des endroits précis. Dans un agent, le modèle décide lui-même des étapes à suivre et des outils à utiliser.</p>
<p>Un agent est plus souple, mais il prend plus de temps, coûte plus cher, et ses erreurs peuvent s'enchaîner. Le guide recommande de le tester longuement dans un environnement isolé, avec des garde-fous, avant de lui confier du vrai travail.</p>
<p>Pour une petite entreprise, la bonne question est simple : la tâche suit-elle toujours le même chemin ? Si oui, un workflow fera l'affaire. Si chaque cas demande de chercher, de comparer et de décider, un agent peut se justifier, à condition de bien l'encadrer.</p>

<h2>Les questions à se poser avant de choisir un outil</h2>
<ul>
<li>Quelles tâches vous prennent du temps chaque semaine, et lesquelles suivent des règles stables ?</li>
<li>Où se trouvent les données nécessaires : boîte mail, CRM, tableur, boutique en ligne ?</li>
<li>Qu'est-ce qui ne doit jamais partir sans validation humaine ?</li>
<li>Quand l'IA se trompe, qui s'en rend compte, et qui corrige ?</li>
<li>Quel budget mensuel êtes-vous prêt à y consacrer, abonnements compris ?</li>
</ul>

<h2>Garder la main</h2>
<p>Le guide d'Anthropic prévoit des points d'arrêt où l'agent attend un retour humain, et des limites, par exemple un nombre maximum d'étapes. Chez MADADESK, on applique le même principe : l'IA prépare, et une personne vérifie avant que quoi que ce soit parte chez un client.</p>
<p>Le guide met aussi en garde contre les frameworks qui empilent les couches. Ils accélèrent le démarrage, mais ils cachent ce qui se passe réellement et compliquent la recherche d'erreurs. Un bon plan dit clairement quels outils sont utilisés et pourquoi, pour que vous sachiez ce que vous payez et ce qui tourne en votre nom.</p>

<h2>Comment on travaille chez MADADESK</h2>
<p>On commence par vos tâches. Après l'audit gratuit, on vous remet un plan écrit : les tâches retenues, les outils choisis, les connexions avec vos logiciels et les étapes validées par une personne. Si le plan vous convient, on le met en place, on le teste sur vos vrais cas, puis on le surveille et on l'ajuste.</p>
""",
  faq=[
    ("Une petite entreprise a-t-elle besoin d'un architecte IA ?",
     "Pas toujours. Pour une seule tâche simple, un outil bien configuré suffit. Dès que plusieurs outils doivent travailler ensemble ou toucher vos données clients, un plan évite les doublons et les abonnements inutiles."),
    ("Quelle différence entre un workflow et un agent IA ?",
     "Dans un workflow, les étapes sont fixées à l'avance et l'IA intervient à des endroits précis. Dans un agent, le modèle choisit lui-même ses étapes et ses outils. L'agent est plus souple, mais plus lent, plus cher et plus difficile à contrôler."),
    ("Un agent IA peut-il travailler sans surveillance ?",
     "Techniquement oui, mais les recommandations sérieuses prévoient des points de contrôle humains et des tests poussés avant de lui laisser de l'autonomie. Chez MADADESK, rien ne part chez un client sans relecture."),
  ],
)
