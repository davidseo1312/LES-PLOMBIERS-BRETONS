# -*- coding: utf-8 -*-
"""Articles d'urgence ciblés sur une ville.

Une ville par département, la commune la plus peuplée : Saint-Brieuc (22),
Brest (29), Rennes (35) et Lorient (56). Quatre articles par ville — deux en
plomberie, deux en dégorgement — soit seize articles.

Règle anti-cannibalisation : chacun des seize articles traite une situation
qui n'est traitée NULLE PART ailleurs sur le site, ni dans les 58 articles
départementaux, ni dans un autre article de ville. Deux articles ne visent
donc jamais la même requête : « robinet qui ne se ferme plus Brest » et
« mitigeur de douche bloqué Lorient » sont deux recherches différentes, faites
par deux visiteurs différents.

Champs propres à ces articles, en plus de ceux décrits dans articles.py :
    ville        — la ville ciblée (balisage City, bandeau, pied du bloc)
    villes       — ici les QUARTIERS de la ville, avec ce qui y change
"""

ARTICLES_VILLES = [

# ===================================================== 22 — SAINT-BRIEUC
{
 "slug": "tuyau-eclate-fuite-importante-saint-brieuc",
 "court": "Tuyau éclaté (Saint-Brieuc)",
 "dept": "22", "act": "plomberie", "date": "2026-12-28", "ville": "Saint-Brieuc",
 "titre": "Tuyau éclaté à Saint-Brieuc : les gestes immédiats — Les Plombiers Bretons",
 "h1": "Tuyau qui a éclaté à Saint-Brieuc&nbsp;: arrêter l'eau en deux minutes, puis limiter les dégâts",
 "meta": "Tuyau éclaté, fuite d'eau importante à Saint-Brieuc : où couper l'eau, que faire avant l'arrivée du plombier. Urgence 24h/24 au 02 20 06 00 75.",
 "mots_cles": ("tuyau éclaté que faire, fuite d'eau importante, canalisation percée, "
               "flexible qui a lâché, eau qui jaillit d'un tuyau, tuyau éclaté Saint-Brieuc"),
 "chapo": ("Un raccord qui cède, un flexible qui lâche, un tuyau de cuivre qui se fend&nbsp;: "
           "l'eau jaillit et chaque minute compte. À Saint-Brieuc comme ailleurs, ce qui fait "
           "la différence entre une serpillière et un dégât des eaux, c'est la vitesse à "
           "laquelle on coupe l'arrivée d'eau. Voici dans quel ordre agir."),
 "urgent": [
   "Coupez l'eau&nbsp;: robinet d'arrêt sous l'évier ou derrière les WC si la fuite est "
   "sur un appareil, sinon la vanne générale, juste après le compteur.",
   "Si l'eau approche d'une prise, d'une multiprise ou du tableau, coupez le courant "
   "au disjoncteur général avant de marcher dans l'eau.",
   "Ouvrez un robinet bas, baignoire ou évier, pour vider la pression qui reste dans "
   "les tuyaux&nbsp;: la fuite s'arrête plus vite.",
   "Épongez et mettez de côté ce qui craint l'eau&nbsp;: meubles bas, cartons, "
   "appareils posés au sol.",
   "Photographiez la fuite et les dégâts avant de réparer, puis appelez-nous&nbsp;: "
   "les photos serviront à votre assurance.",
 ],
 "danger": ("Ne tentez pas de serrer ou de démonter un raccord sous pression. Un écrou "
            "fatigué peut finir de casser dans la main et transformer un jet en "
            "inondation. On coupe l'eau d'abord, on touche ensuite."),
 "sections": [
  ("Où se trouve la vanne générale dans une maison briochine",
   ["Dans une maison individuelle, le compteur est le plus souvent dans un regard en "
    "limite de propriété, côté rue, parfois au garage ou dans la cave. La vanne "
    "générale se trouve juste après lui, côté maison. Elle se tourne d'un quart de "
    "tour pour un modèle à levier, de plusieurs tours pour un robinet à volant.",
    "En appartement, cherchez dans la cuisine, sous l'évier, ou dans la gaine "
    "technique sur le palier. Dans les immeubles anciens du centre de Saint-Brieuc, "
    "il arrive qu'aucune vanne individuelle n'existe&nbsp;: il faut alors prévenir le "
    "syndic ou le gardien, qui coupe en pied de colonne.",
    "Un conseil qui sert un jour&nbsp;: repérez cette vanne aujourd'hui, à froid, et "
    "vérifiez qu'elle tourne. Une vanne qui n'a pas bougé depuis vingt ans résiste "
    "souvent au moment où on en a besoin."],
   None),
  ("Pourquoi un tuyau éclate",
   ["Un tuyau ne cède presque jamais sans raison. Les causes que nous rencontrons le "
    "plus souvent sont, dans l'ordre&nbsp;:"],
   ["Un flexible d'alimentation (WC, lavabo, évier) arrivé en fin de vie&nbsp;: sa "
    "tresse rouille, se gonfle, puis se rompt",
    "Un raccord à compression mal serré ou fatigué, qui finit par glisser",
    "Une canalisation en cuivre piquée par la corrosion, fréquente avec l'eau douce "
    "et légèrement agressive de Bretagne",
    "Un coup de bélier, ce claquement quand on ferme un robinet brusquement, qui "
    "fatigue les soudures année après année",
    "Le gel, sur un tuyau qui passe dans un garage, un vide sanitaire ou contre un "
    "mur extérieur"]),
  ("Réparation provisoire ou réparation définitive",
   ["Sur place, notre priorité est de vous rendre l'eau au plus vite. Quand la fuite "
    "est sur un flexible ou un raccord, le remplacement se fait dans la foulée et la "
    "réparation est définitive. Quand c'est un tronçon de canalisation qui est piqué, "
    "nous le remplaçons, puis nous regardons l'état du reste du réseau&nbsp;: un tuyau "
    "qui a percé à un endroit est souvent fragile un mètre plus loin.",
    "Si la canalisation est encastrée ou sous une dalle, nous isolons la branche "
    "touchée pour remettre l'eau dans le reste du logement, puis nous localisons la "
    "fuite avant d'ouvrir. Vous connaissez le prix avant que nous commencions."],
   None),
 ],
 "villes_titre": "Ce que nous rencontrons, quartier par quartier",
 "villes_intro": ("À Saint-Brieuc, le type de bâti dit souvent où chercher la vanne et "
                  "quel tuyau a lâché. Voici ce que nous voyons le plus, d'un quartier "
                  "à l'autre."),
 "villes": [
   ("Centre-ville", "Immeubles anciens en pierre, réseaux modifiés au fil des "
    "rénovations. Vannes individuelles parfois absentes&nbsp;: le gardien ou le syndic "
    "est le premier appel à passer avec le nôtre."),
   ("Cesson", "Surtout des maisons. Compteur en regard côté rue, vanne générale "
    "juste derrière. Les fuites viennent souvent d'un flexible sous un évier ou "
    "d'un robinet extérieur."),
   ("Robien", "Mélange de pavillons et de collectifs. En immeuble, la coupure se "
    "fait souvent au palier, dans la gaine technique&nbsp;: gardez la clé à portée."),
   ("Croix-Saint-Lambert", "Grands ensembles et logements sociaux. Le bailleur a "
    "généralement un numéro d'astreinte&nbsp;: appelez-le en parallèle, il coupe la "
    "colonne si la fuite est en partie commune."),
   ("Le Légué", "Maisons anciennes du port, en bas de la vallée du Gouët. Réseaux "
    "parfois en plomb ou en acier, plus fragiles&nbsp;: une fuite y annonce souvent "
    "d'autres tronçons à reprendre."),
 ],
 "faq": [
  ("Combien de temps pour qu'un plombier arrive à Saint-Brieuc&nbsp;?",
   "Saint-Brieuc est notre secteur le plus rapide dans les Côtes-d'Armor. Le délai "
   "vous est annoncé au téléphone, avant tout déplacement, et il dépend surtout de "
   "l'heure et de la circulation."),
  ("Mon assurance prend-elle en charge un tuyau éclaté&nbsp;?",
   "Les dégâts causés par l'eau sont en général couverts par la garantie dégât des "
   "eaux de l'assurance habitation. La réparation de la canalisation elle-même l'est "
   "plus rarement. Déclarez le sinistre dans les cinq jours ouvrés et gardez notre "
   "facture et vos photos."),
  ("Puis-je remettre l'eau en attendant&nbsp;?",
   "Seulement si la fuite est sur un appareil isolé par son propre robinet d'arrêt. "
   "Sinon, laissez la vanne générale fermée jusqu'à notre passage."),
  ("Faut-il changer tous les flexibles de la maison&nbsp;?",
   "Si l'un a lâché par usure, les autres ont souvent le même âge. Les remplacer "
   "coûte peu et prend peu de temps&nbsp;: nous vous le proposons, sans obligation."),
 ],
},

{
 "slug": "eau-marron-rouillee-robinet-saint-brieuc",
 "court": "Eau marron au robinet (Saint-Brieuc)",
 "dept": "22", "act": "plomberie", "date": "2026-12-28", "ville": "Saint-Brieuc",
 "titre": "Eau marron ou rouillée au robinet à Saint-Brieuc : causes — Les Plombiers Bretons",
 "h1": "Eau marron ou rouillée au robinet à Saint-Brieuc&nbsp;: d'où elle vient et quand s'inquiéter",
 "meta": "Eau marron, jaune ou rouillée au robinet à Saint-Brieuc : réseau public, chauffe-eau ou tuyaux de la maison ? Le test en 3 minutes. 02 20 06 00 75.",
 "mots_cles": ("eau marron robinet, eau rouillée, eau jaune au robinet, eau trouble, "
               "canalisation rouillée, eau chaude marron, eau marron Saint-Brieuc"),
 "chapo": ("Vous ouvrez le robinet et l'eau sort jaune, orange ou franchement marron. "
           "Ce n'est pas toujours grave, mais ce n'est jamais normal. Le tout est de "
           "savoir si le problème vient du réseau de la ville, de votre chauffe-eau ou "
           "de vos propres tuyaux&nbsp;: un test simple, à faire tout de suite, le dit."),
 "urgent": [
   "Ne buvez pas cette eau et ne vous en servez pas pour cuisiner tant qu'elle n'est "
   "pas redevenue claire.",
   "Ouvrez l'eau froide seule, au robinet le plus proche du compteur, et laissez "
   "couler deux à trois minutes.",
   "Faites le même essai avec l'eau chaude seule, puis à un autre robinet de la "
   "maison.",
   "Demandez à un voisin si son eau est colorée elle aussi.",
   "Ne lancez pas de machine de linge blanc&nbsp;: la rouille tache durablement.",
 ],
 "danger": ("Une eau colorée n'est pas forcément dangereuse, mais vous ne pouvez pas le "
            "savoir à l'œil. Tant que la cause n'est pas connue, l'eau ne se boit pas, "
            "et surtout pas par un nourrisson ou une personne fragile."),
 "sections": [
  ("Le test des trois robinets",
   ["L'ordre dans lequel l'eau se colore dit presque toujours d'où vient le problème. "
    "Notez simplement ce que vous voyez&nbsp;:"],
   ["Eau froide colorée partout, et chez les voisins aussi&nbsp;: le réseau public est "
    "en cause, souvent après des travaux ou une manœuvre de vanne dans la rue",
    "Eau froide colorée partout chez vous seulement&nbsp;: la canalisation entre le "
    "compteur et la maison, ou le compteur lui-même",
    "Eau chaude seule colorée&nbsp;: le chauffe-eau, dont la cuve commence à rouiller",
    "Un seul robinet touché&nbsp;: le tronçon qui l'alimente, souvent un vieux tuyau en "
    "acier galvanisé"]),
  ("Quand c'est le réseau de la ville",
   ["Après des travaux de voirie ou une intervention sur une conduite, les dépôts "
    "accumulés dans les canalisations publiques se décrochent et colorent l'eau "
    "pendant quelques heures. Ce n'est pas à vous de payer, ni à nous d'intervenir&nbsp;: "
    "signalez-le au service des eaux de l'agglomération, dont le numéro figure sur "
    "votre facture d'eau, et laissez couler l'eau froide jusqu'à ce qu'elle "
    "s'éclaircisse."],
   None),
  ("Quand ce sont vos tuyaux ou votre chauffe-eau",
   ["L'eau de Bretagne est douce et légèrement agressive pour les métaux. Dans les "
    "maisons qui ont gardé des tuyaux en acier galvanisé, elle les ronge de "
    "l'intérieur&nbsp;: la rouille se détache par plaques, et la couleur revient à "
    "chaque fois que l'eau a stagné, le matin ou au retour de vacances.",
    "Pour un chauffe-eau, une eau chaude marron signale une cuve attaquée, souvent "
    "parce que l'anode de protection est usée. Si la cuve n'est pas encore percée, "
    "une vidange et une anode neuve suffisent parfois. Si elle l'est, le remplacement "
    "est la seule issue&nbsp;: nous vous le dirons franchement, devis à l'appui.",
    "Pour une canalisation rouillée, nous remplaçons le tronçon en cause par du "
    "cuivre ou du multicouche, et nous vérifions le reste du réseau&nbsp;: dans une "
    "maison ancienne, le galvanisé est rarement limité à un seul mètre."],
   None),
 ],
 "villes_titre": "Où nous rencontrons le plus d'eau rouillée à Saint-Brieuc",
 "villes_intro": ("La cause d'une eau colorée dépend beaucoup de l'âge des tuyaux. "
                  "Voici ce que nous constatons selon les quartiers."),
 "villes": [
   ("Centre-ville", "Immeubles anciens dont les colonnes ont parfois gardé de "
    "l'acier galvanisé. Si tout l'immeuble est touché, c'est au syndic de faire "
    "vérifier la colonne."),
   ("Le Légué", "Maisons anciennes, réseaux souvent mixtes plomb, acier et cuivre. "
    "Une eau colorée y signale fréquemment un tronçon d'origine à remplacer."),
   ("Cesson", "Pavillons des années 1960 à 1980 en grand nombre. Le chauffe-eau est "
    "le premier suspect quand seule l'eau chaude est colorée."),
   ("Robien", "Collectifs et maisons. Une coloration générale après des travaux "
    "dans la rue vient presque toujours du réseau public."),
   ("Croix-Saint-Lambert", "Logements collectifs gérés par des bailleurs&nbsp;: "
    "signalez d'abord au bailleur, qui fait intervenir sur les parties communes."),
 ],
 "faq": [
  ("L'eau marron est-elle dangereuse à boire&nbsp;?",
   "La rouille n'est pas toxique en petite quantité, mais une eau colorée peut aussi "
   "contenir des dépôts ou des bactéries. Tant que la cause n'est pas identifiée, "
   "ne la buvez pas."),
  ("Combien de temps faut-il laisser couler l'eau&nbsp;?",
   "Deux à trois minutes à l'eau froide suffisent en général après une coupure. Si "
   "l'eau reste colorée au-delà de dix minutes, ou revient chaque matin, le problème "
   "est dans vos tuyaux."),
  ("Mon chauffe-eau doit-il être changé&nbsp;?",
   "Pas forcément. Si la cuve n'est pas percée, une vidange et une anode neuve "
   "peuvent suffire. Nous contrôlons avant de proposer un remplacement."),
  ("Qui paie si le problème vient du réseau public&nbsp;?",
   "Le réseau public est à la charge du service des eaux. Vous n'avez rien à payer "
   "pour un problème situé avant votre compteur."),
 ],
},

{
 "slug": "sanibroyeur-bouche-en-panne-saint-brieuc",
 "court": "Broyeur WC bouché (Saint-Brieuc)",
 "dept": "22", "act": "degorgement", "date": "2026-12-28", "ville": "Saint-Brieuc",
 "titre": "Sanibroyeur bouché ou en panne à Saint-Brieuc — Les Plombiers Bretons",
 "h1": "Broyeur WC bouché ou en panne à Saint-Brieuc&nbsp;: ce qu'on peut vérifier soi-même, et ce qu'on ne fait pas",
 "meta": "Sanibroyeur bouché, broyeur WC qui tourne sans s'arrêter ou qui ne vide plus à Saint-Brieuc : les vérifications sans risque. Urgence 02 20 06 00 75.",
 "mots_cles": ("sanibroyeur bouché, broyeur WC en panne, broyeur qui ne s'arrête plus, "
               "broyeur qui ne vide plus, WC broyeur refoule, dépannage sanibroyeur Saint-Brieuc"),
 "chapo": ("Un WC broyeur qui ne vide plus, qui tourne sans s'arrêter ou qui fait un "
           "bruit de moteur bloqué, c'est souvent le seul WC d'un sous-sol aménagé ou "
           "d'un studio. Avant de démonter quoi que ce soit, voici les vérifications "
           "sans danger, et les signes qui demandent un technicien."),
 "urgent": [
   "Arrêtez de tirer la chasse&nbsp;: chaque remplissage remonte le niveau dans la "
   "cuve du broyeur.",
   "Débranchez le broyeur de sa prise avant toute vérification.",
   "N'utilisez plus le lavabo ni la douche raccordés au même broyeur&nbsp;: ils s'y "
   "vident aussi.",
   "Si de l'eau sort du capot ou au pied de l'appareil, épongez et posez une bassine.",
   "Notez la marque et le modèle, inscrits sur le capot&nbsp;: cela nous aide à venir "
   "avec les bonnes pièces.",
 ],
 "danger": ("N'ouvrez jamais le capot d'un broyeur branché, et n'y mettez pas la main "
            "même débranché&nbsp;: les couteaux sont tranchants et la cuve contient des "
            "eaux usées. Pas de déboucheur chimique non plus, qui attaque les joints et "
            "la membrane du pressostat."),
 "sections": [
  ("Trois pannes, trois symptômes",
   ["Un broyeur, qu'il soit de marque Sanibroyeur ou d'une autre, fonctionne avec un "
    "moteur, des couteaux et un pressostat qui détecte le niveau d'eau. Le symptôme "
    "dit lequel ne fait plus son travail&nbsp;:"],
   ["Il tourne sans s'arrêter&nbsp;: le clapet anti-retour en sortie fuit, ou le "
    "pressostat est entartré et ne voit plus que la cuve est vide",
    "Il ronronne sans vider&nbsp;: un objet bloque les couteaux, ou la canalisation "
    "d'évacuation est bouchée plus loin",
    "Il ne démarre plus du tout&nbsp;: problème électrique, moteur grillé, ou "
    "pressostat qui ne détecte plus l'arrivée d'eau",
    "Il démarre tout seul de temps en temps&nbsp;: une petite fuite de chasse d'eau "
    "le remplit goutte à goutte"]),
  ("Ce qui bouche un broyeur",
   ["Un broyeur n'est pas fait pour broyer n'importe quoi. Les lingettes, même "
    "vendues comme jetables, s'enroulent autour des couteaux. Le coton, les "
    "serviettes hygiéniques, les cheveux et le calcaire font le reste. Dans les "
    "évacuations longues ou qui remontent, ce qui passe les couteaux peut aussi "
    "s'accumuler dans le tuyau de refoulement.",
    "C'est pourquoi nous vérifions toujours les deux&nbsp;: l'appareil lui-même, et "
    "le tuyau qui part vers la colonne. Déboucher l'un sans l'autre garantit un "
    "second appel."],
   None),
  ("Réparer ou remplacer",
   ["Un détartrage, un clapet ou un pressostat neuf règlent la majorité des pannes, "
    "pour une fraction du prix d'un appareil neuf. Quand le moteur est grillé sur un "
    "broyeur ancien, le remplacement complet devient raisonnable&nbsp;: nous vous "
    "donnons les deux prix et vous choisissez."],
   None),
 ],
 "villes_titre": "Les broyeurs que nous dépannons à Saint-Brieuc",
 "villes_intro": ("On trouve des broyeurs là où l'évacuation par gravité est "
                  "impossible&nbsp;: sous-sols, extensions, petits logements. "
                  "Voici où nous les rencontrons le plus."),
 "villes": [
   ("Centre-ville", "Studios et appartements redécoupés dans des immeubles anciens, "
    "où le WC a été ajouté loin de la colonne. Le broyeur est souvent le seul WC du "
    "logement&nbsp;: c'est une vraie urgence."),
   ("Cesson", "Sous-sols de pavillons aménagés en chambre ou en salle d'eau. Le "
    "refoulement est long et remonte au rez-de-chaussée&nbsp;: le clapet travaille dur."),
   ("Robien", "Maisons agrandies, salles d'eau créées après coup. Nous y voyons "
    "beaucoup de broyeurs qui reçoivent aussi douche et lavabo."),
   ("Le Légué", "Maisons de pente, avec des pièces sous le niveau de la rue. Le "
    "broyeur y remplace souvent une évacuation impossible à créer."),
   ("Croix-Saint-Lambert", "En logement collectif, un broyeur est rare&nbsp;: s'il y "
    "en a un, prévenez aussi le bailleur, qui en a souvent la charge."),
 ],
 "faq": [
  ("Puis-je utiliser un broyeur avec des lingettes&nbsp;?",
   "Non. C'est la première cause de panne. Seuls le papier toilette et les eaux "
   "usées doivent y passer."),
  ("Combien de temps dure un broyeur&nbsp;?",
   "Une dizaine d'années en usage normal, davantage avec un détartrage régulier. "
   "L'eau douce de la région l'entartre moins que dans d'autres départements."),
  ("Est-ce que vous intervenez sur toutes les marques&nbsp;?",
   "Oui. Notez simplement la marque et le modèle au téléphone, pour que nous "
   "venions avec les pièces courantes."),
  ("Faut-il remplacer un broyeur par un WC classique&nbsp;?",
   "Quand une évacuation par gravité est possible, c'est la solution la plus "
   "fiable. Nous vous dirons sur place si la pente et la distance le permettent."),
 ],
},

{
 "slug": "baignoire-bouchee-saint-brieuc",
 "court": "Baignoire bouchée (Saint-Brieuc)",
 "dept": "22", "act": "degorgement", "date": "2026-12-28", "ville": "Saint-Brieuc",
 "titre": "Baignoire bouchée à Saint-Brieuc : que faire — Les Plombiers Bretons",
 "h1": "Baignoire bouchée à Saint-Brieuc&nbsp;: la vider, trouver le bouchon, et ne pas abîmer la bonde",
 "meta": "Baignoire bouchée ou qui se vide très lentement à Saint-Brieuc : bonde, trop-plein, siphon, ce qu'on peut faire seul. Débouchage au 02 20 06 00 75.",
 "mots_cles": ("baignoire bouchée, baignoire qui se vide mal, bonde de baignoire bouchée, "
               "trop-plein baignoire, déboucher baignoire, baignoire bouchée Saint-Brieuc"),
 "chapo": ("L'eau du bain ne descend plus, ou met une demi-heure à partir. Une "
           "baignoire bouchée n'est pas une inondation, mais elle bloque une salle de "
           "bain entière, et elle s'aggrave si on la laisse. Voici comment la vider "
           "proprement, ce qu'on peut tenter soi-même, et quand appeler."),
 "urgent": [
   "Ne faites plus couler d'eau dans la baignoire, ni dans le lavabo s'il se vide "
   "dans le même tuyau.",
   "Videz l'eau qui stagne avec un récipient vers les WC, pour pouvoir accéder à la "
   "bonde.",
   "Retirez le bouchon ou le clapet de la bonde, et enlevez à la main ce qui est "
   "visible&nbsp;: cheveux, savon.",
   "Bouchez le trop-plein avec un chiffon humide avant d'essayer la ventouse, sinon "
   "elle pousse de l'air au lieu de pousser le bouchon.",
   "Si deux essais à la ventouse ne changent rien, arrêtez et appelez-nous.",
 ],
 "danger": ("N'utilisez pas de déboucheur chimique dans une baignoire&nbsp;: l'eau qui "
            "stagne le dilue, il n'atteint pas le bouchon, et il attaque l'émail ou "
            "l'acrylique. Si vous en avez déjà versé, dites-le-nous au téléphone."),
 "sections": [
  ("Où se trouve le bouchon",
   ["Dans une baignoire, le bouchon se forme presque toujours à l'un de ces trois "
    "endroits, et chacun se traite différemment&nbsp;:"],
   ["Dans la bonde ou le mécanisme à câble du vidage, où les cheveux s'enroulent "
    "autour du clapet",
    "Dans le siphon, sous la baignoire, souvent derrière un tablier carrelé difficile "
    "d'accès",
    "Plus loin, dans le tuyau qui rejoint la colonne, quand le bouchon est fait de "
    "savon et de calcaire accumulés depuis des années"]),
  ("Le cas particulier des baignoires à tablier fermé",
   ["Beaucoup de salles de bain ont une baignoire habillée d'un tablier carrelé, sans "
    "trappe de visite. Le siphon est alors inaccessible sans casser. Nous passons "
    "dans ce cas un furet par la bonde ou par le trop-plein, qui atteint le siphon et "
    "le tuyau au-delà sans toucher au carrelage.",
    "Si le siphon lui-même est cassé ou fuit, il faudra ouvrir. Nous vous le dirons "
    "avant, et nous vous conseillerons de faire poser une trappe de visite&nbsp;: elle "
    "coûte peu et évite de recasser la prochaine fois."],
   None),
  ("Éviter que ça recommence",
   ["Une grille ou un filtre à cheveux sur la bonde règle l'essentiel. Un nettoyage "
    "du clapet tous les deux ou trois mois fait le reste. Si la baignoire se bouche "
    "plusieurs fois par an malgré cela, c'est que la pente du tuyau est insuffisante "
    "ou qu'il est en partie obstrué plus loin&nbsp;: un curage règle le problème "
    "durablement."],
   None),
 ],
 "villes_titre": "Les baignoires bouchées, quartier par quartier",
 "villes_intro": ("L'âge de la salle de bain dit souvent où chercher le bouchon. "
                  "Voici ce que nous constatons à Saint-Brieuc."),
 "villes": [
   ("Centre-ville", "Salles de bain d'immeubles anciens, longues évacuations "
    "horizontales vers la colonne&nbsp;: les dépôts s'accumulent loin de la bonde."),
   ("Cesson", "Pavillons avec baignoire d'origine et tablier carrelé. Le furet par "
    "le trop-plein évite presque toujours de casser."),
   ("Robien", "Appartements et maisons des années 1970. Les vieux vidages à câble "
    "s'y grippent et retiennent les cheveux."),
   ("Croix-Saint-Lambert", "Logements collectifs&nbsp;: si plusieurs logements ont "
    "le même problème, la colonne est en cause et c'est au bailleur d'agir."),
   ("Le Légué", "Maisons anciennes du port, salles de bain aménagées après coup, "
    "tuyaux parfois sans pente suffisante&nbsp;: un curage y règle les bouchons à "
    "répétition."),
 ],
 "faq": [
  ("Le bicarbonate et le vinaigre, ça marche&nbsp;?",
   "Sur un début de bouchon de savon, parfois. Sur des cheveux compactés, non. Et "
   "dans une baignoire pleine d'eau, le mélange est trop dilué pour agir."),
  ("Faut-il casser le tablier de la baignoire&nbsp;?",
   "Rarement. Le furet passe par la bonde ou le trop-plein. On n'ouvre que si le "
   "siphon lui-même est cassé."),
  ("Pourquoi le lavabo se vide-t-il aussi dans la baignoire&nbsp;?",
   "Ils partagent souvent le même tuyau. Si le lavabo remonte dans la baignoire, le "
   "bouchon est après leur point de jonction."),
  ("Combien de temps dure un débouchage de baignoire&nbsp;?",
   "Moins d'une heure dans la majorité des cas, test d'écoulement compris."),
 ],
},

# =============================================================== 29 — BREST
{
 "slug": "robinet-qui-ne-se-ferme-plus-brest",
 "court": "Robinet qui ne se ferme plus (Brest)",
 "dept": "29", "act": "plomberie", "date": "2026-12-28", "ville": "Brest",
 "titre": "Robinet qui ne se ferme plus à Brest : que faire — Les Plombiers Bretons",
 "h1": "Robinet qui ne se ferme plus à Brest&nbsp;: arrêter l'eau, puis réparer sans tout changer",
 "meta": "Robinet ou mitigeur qui ne se ferme plus, qui coule en continu ou dont la poignée tourne dans le vide à Brest : couper l'eau et réparer. 02 20 06 00 75.",
 "mots_cles": ("robinet qui ne se ferme plus, robinet qui coule en continu, mitigeur "
               "bloqué ouvert, poignée de robinet qui tourne dans le vide, cartouche "
               "mitigeur, robinet qui fuit Brest"),
 "chapo": ("La poignée tourne dans le vide, le levier du mitigeur ne bloque plus, ou "
           "l'eau continue de couler quoi qu'on fasse. Un robinet qui ne se ferme plus "
           "n'inonde pas tant que l'évacuation suit, mais il ne faut pas le laisser "
           "couler toute la nuit. Voici comment l'arrêter tout de suite."),
 "urgent": [
   "Coupez le robinet d'arrêt de l'appareil&nbsp;: sous l'évier ou sous le lavabo, "
   "deux petites vannes, une pour l'eau chaude et une pour l'eau froide.",
   "S'il n'y en a pas, ou qu'il est grippé, coupez la vanne générale après le "
   "compteur.",
   "Vérifiez que la bonde n'est pas fermée&nbsp;: un évier qui se remplit déborde "
   "vite.",
   "Ne forcez pas sur la poignée&nbsp;: une cartouche cassée ne se referme pas en "
   "serrant plus fort.",
   "Notez la marque du robinet si elle est visible, et appelez-nous.",
 ],
 "danger": ("Ne démontez pas un robinet sans avoir coupé l'eau en amont. Sans coupure, "
            "la cartouche ou la tête de robinet est poussée par la pression du réseau "
            "et l'eau jaillit à plein débit dans la pièce."),
 "sections": [
  ("Ce qui casse dans un robinet",
   ["Un robinet qui ne se ferme plus a presque toujours une pièce interne usée ou "
    "cassée. Il n'est pas forcément à changer&nbsp;: tout dépend de laquelle."],
   ["Sur un mitigeur à levier unique, la cartouche céramique, qui s'use ou se fend",
    "Sur un robinet à deux poignées, la tête de robinet ou son joint, qui ne fait "
    "plus étanchéité",
    "Une poignée qui tourne dans le vide&nbsp;: la crémaillère est usée, la poignée "
    "n'entraîne plus la tête",
    "Sur un mitigeur thermostatique de douche, la cartouche thermostatique ou les "
    "clapets"]),
  ("Réparer plutôt que remplacer",
   ["Sur un robinet de qualité correcte, changer la cartouche ou la tête coûte bien "
    "moins cher qu'un robinet neuf, et la réparation est durable. Nous venons avec les "
    "cartouches des modèles les plus courants. Quand la pièce n'existe plus, ou que le "
    "corps du robinet est lui-même entartré et rayé, le remplacement devient la "
    "solution raisonnable&nbsp;: vous connaissez les deux prix avant de choisir."],
   None),
  ("Le robinet d'arrêt, la pièce qu'on oublie",
   ["Lors de ce genre d'appel, nous constatons souvent que les robinets d'arrêt sous "
    "l'évier ou le lavabo sont absents, grippés ou fuyards. Ce sont eux qui "
    "permettent de couper un seul appareil sans priver toute la maison d'eau. Nous "
    "vous proposons de les remplacer en même temps&nbsp;: c'est une intervention de "
    "quelques minutes, et elle vous servira la prochaine fois."],
   None),
 ],
 "villes_titre": "Ce que nous rencontrons, quartier par quartier",
 "villes_intro": ("À Brest, l'âge des immeubles et des maisons dit souvent quel type "
                  "de robinet nous attend. Voici nos repères."),
 "villes": [
   ("Centre-ville", "Immeubles de la Reconstruction, autour de la rue de Siam. "
    "Robinetteries souvent remplacées, mais robinets d'arrêt d'origine, parfois "
    "grippés&nbsp;: la coupure se fait alors au palier ou au compteur."),
   ("Recouvrance", "Sur la rive droite, quelques maisons anciennes et beaucoup de "
    "petits immeubles. Robinets à deux poignées encore fréquents&nbsp;: une tête de "
    "robinet suffit souvent."),
   ("Saint-Marc", "Pavillons et petits collectifs. Mitigeurs récents, dont la "
    "cartouche céramique est la pièce qui lâche."),
   ("Lambézellec", "Maisons des années 1950 à 1980, rénovées par étapes. On y "
    "trouve de tout, et parfois aucun robinet d'arrêt sous les appareils."),
   ("Bellevue", "Grands ensembles des années 1960 et 1970. En logement social, "
    "prévenez aussi le bailleur, qui prend souvent la robinetterie en charge."),
 ],
 "faq": [
  ("Un robinet qui coule en continu fait-il grimper la facture&nbsp;?",
   "Oui. Un filet d'eau continu représente plusieurs centaines de litres par jour. "
   "Coupez le robinet d'arrêt en attendant la réparation."),
  ("Peut-on changer soi-même une cartouche de mitigeur&nbsp;?",
   "Oui si vous coupez l'eau et trouvez la cartouche exacte. Le plus difficile est "
   "souvent d'identifier le bon modèle&nbsp;: nous venons avec les plus courants."),
  ("En location, qui paie la réparation&nbsp;?",
   "Le remplacement des joints et l'entretien courant relèvent du locataire. Le "
   "remplacement d'un robinet usé par l'âge relève du propriétaire."),
  ("Combien de temps dure l'intervention&nbsp;?",
   "Une demi-heure à une heure pour une cartouche ou une tête de robinet, essais "
   "compris."),
 ],
},

{
 "slug": "eau-chaude-odeur-oeuf-pourri-brest",
 "court": "Eau chaude qui sent l'œuf pourri (Brest)",
 "dept": "29", "act": "plomberie", "date": "2026-12-28", "ville": "Brest",
 "titre": "Eau chaude qui sent l'œuf pourri à Brest : causes — Les Plombiers Bretons",
 "h1": "Eau chaude qui sent l'œuf pourri à Brest&nbsp;: le chauffe-eau en cause, et comment le régler",
 "meta": "Eau chaude qui sent l'œuf pourri ou le soufre à Brest : anode du chauffe-eau, température trop basse, bactéries. Ce qu'il faut faire. 02 20 06 00 75.",
 "mots_cles": ("eau chaude qui sent l'œuf pourri, odeur de soufre eau chaude, eau chaude "
               "qui pue, chauffe-eau mauvaise odeur, anode magnésium chauffe-eau, "
               "eau chaude qui sent mauvais Brest"),
 "chapo": ("L'eau froide est normale, mais l'eau chaude sent l'œuf pourri ou le soufre "
           "dès qu'on ouvre le robinet. Ce n'est pas le réseau de la ville&nbsp;: c'est "
           "votre chauffe-eau. La cause est presque toujours la même, et elle se règle "
           "sans forcément changer l'appareil."),
 "urgent": [
   "Vérifiez que l'odeur ne vient que de l'eau chaude, à deux robinets différents.",
   "Si l'eau froide sent aussi, ou si l'odeur rappelle le gaz, la situation est "
   "différente&nbsp;: aérez et appelez le service des eaux ou l'urgence gaz.",
   "Notez la température réglée sur le chauffe-eau si le thermostat est accessible "
   "sans démonter de capot.",
   "Évitez de boire l'eau chaude et de cuisiner avec, ce qui est de toute façon "
   "déconseillé.",
   "Appelez-nous en précisant l'âge et la marque du chauffe-eau.",
 ],
 "danger": ("Ne démontez jamais le capot électrique d'un chauffe-eau pour régler le "
            "thermostat sans avoir coupé son disjoncteur&nbsp;: les bornes sont sous "
            "tension. Et ne baissez pas la température pour réduire l'odeur, c'est "
            "l'inverse qu'il faut faire."),
 "sections": [
  ("D'où vient cette odeur",
   ["L'odeur d'œuf pourri est celle de l'hydrogène sulfuré. Dans un chauffe-eau, il "
    "est produit par des bactéries qui se développent dans l'eau tiède et réagissent "
    "avec l'anode de magnésium, la pièce qui protège la cuve de la corrosion. Trois "
    "conditions favorisent ce phénomène&nbsp;:"],
   ["Une température de consigne trop basse, sous 55&nbsp;°C, souvent réglée pour "
    "faire des économies",
    "Un ballon peu utilisé, dont l'eau stagne&nbsp;: résidence secondaire, logement "
    "vide quelques semaines",
    "Une anode de magnésium très active, fréquente avec une eau douce comme celle de "
    "la région brestoise"]),
  ("Ce que nous faisons",
   ["Nous commençons par vérifier la température réelle de l'eau et le bon "
    "fonctionnement du thermostat. Nous vidangeons ensuite le ballon pour évacuer "
    "l'eau chargée et les dépôts, puis nous contrôlons l'anode. Selon son état, nous "
    "la remplaçons, parfois par une anode d'un autre type, mieux adaptée à l'eau "
    "locale.",
    "La remise en chauffe à une température d'au moins 55&nbsp;°C fait le reste&nbsp;: "
    "elle limite le développement des bactéries, dont celles responsables de la "
    "légionellose. Si un enfant ou une personne âgée vit au domicile, nous vous "
    "conseillons un mitigeur thermostatique au point de puisage pour éviter les "
    "brûlures."],
   None),
  ("Quand le remplacement s'impose",
   ["Si la cuve est rouillée à l'intérieur, si elle fuit ou si l'appareil a dépassé "
    "une quinzaine d'années, la vidange ne fait que repousser le problème. Nous vous "
    "le disons et vous chiffrons un remplacement, sans engagement."],
   None),
 ],
 "villes_titre": "Où nous rencontrons cette odeur à Brest",
 "villes_intro": ("Le problème touche surtout les ballons peu sollicités ou réglés "
                  "bas. Voici où nous le voyons le plus souvent."),
 "villes": [
   ("Centre-ville", "Petits appartements, ballons de faible volume souvent réglés "
    "bas. L'odeur y apparaît après une absence de quelques semaines."),
   ("Saint-Martin", "Logements étudiants et colocations, occupation irrégulière "
    "selon les périodes de l'année&nbsp;: l'eau stagne pendant les vacances."),
   ("Recouvrance", "Maisons et appartements anciens, ballons parfois installés "
    "depuis longtemps. Nous y contrôlons systématiquement l'état de la cuve."),
   ("Saint-Pierre", "Pavillons familiaux, ballons de grande capacité. L'odeur "
    "survient quand la consigne a été baissée pour économiser."),
   ("Lambézellec", "Maisons rénovées par étapes, chauffe-eau d'âges très "
    "variables. Un ballon ancien qui sent est souvent en fin de vie."),
 ],
 "faq": [
  ("L'eau chaude qui sent l'œuf pourri est-elle dangereuse&nbsp;?",
   "L'odeur elle-même gêne plus qu'elle ne nuit, mais elle signale des bactéries "
   "dans le ballon. Ne buvez pas l'eau chaude, et faites régler le problème."),
  ("Suffit-il de monter la température&nbsp;?",
   "Cela aide, mais l'eau déjà chargée et les dépôts restent dans la cuve. Une "
   "vidange est nécessaire pour que l'odeur disparaisse vraiment."),
  ("Pourquoi l'eau froide ne sent-elle rien&nbsp;?",
   "Parce que l'odeur se forme dans le ballon, au contact de l'anode et de l'eau "
   "tiède. L'eau froide ne passe pas par là."),
  ("Mon chauffe-eau thermodynamique est-il concerné&nbsp;?",
   "Il peut l'être s'il possède une anode de magnésium et chauffe à basse "
   "température. Un cycle de chauffe plus chaud est souvent prévu dans ses réglages."),
 ],
},

{
 "slug": "lavabo-bouche-brest",
 "court": "Lavabo bouché (Brest)",
 "dept": "29", "act": "degorgement", "date": "2026-12-28", "ville": "Brest",
 "titre": "Lavabo bouché à Brest : que faire — Les Plombiers Bretons",
 "h1": "Lavabo bouché à Brest&nbsp;: le vider, nettoyer le siphon, et savoir quand appeler",
 "meta": "Lavabo bouché ou qui se vide mal à Brest : tirette de bonde, siphon, cheveux et dentifrice. Les gestes simples et le débouchage au 02 20 06 00 75.",
 "mots_cles": ("lavabo bouché, lavabo qui se vide mal, vasque bouchée, siphon lavabo "
               "bouché, bonde clic-clac bouchée, lavabo bouché Brest"),
 "chapo": ("L'eau stagne dans la vasque après chaque brossage de dents, ou ne descend "
           "plus du tout. Un lavabo bouché est souvent le bouchon le plus simple de la "
           "maison, à condition de chercher au bon endroit. Voici les trois points à "
           "vérifier, dans l'ordre."),
 "urgent": [
   "Arrêtez d'utiliser le lavabo, et videz l'eau qui stagne avec un verre.",
   "Retirez le bouchon de la bonde&nbsp;: clic-clac à dévisser ou clapet à tirette à "
   "soulever.",
   "Enlevez à la main ou avec un crochet les cheveux et les dépôts collés sous le "
   "bouchon.",
   "Si l'eau ne descend toujours pas, posez une bassine sous le siphon avant de "
   "l'ouvrir.",
   "Si le siphon est propre et que l'eau ne passe pas, le bouchon est plus loin&nbsp;: "
   "appelez-nous.",
 ],
 "danger": ("Pas de soude ni d'acide dans un lavabo&nbsp;: les siphons en plastique et "
            "les vasques en résine n'y résistent pas, et le produit vous éclabousse "
            "au démontage. Si vous en avez versé, ne démontez rien et dites-le-nous."),
 "sections": [
  ("Les trois endroits où se forme le bouchon",
   ["Un lavabo reçoit des cheveux, du savon, du dentifrice et parfois des résidus de "
    "rasage. Ce mélange se colle à trois endroits précis&nbsp;:"],
   ["Sous le bouchon de bonde, surtout les modèles à tirette dont la tige retient "
    "les cheveux",
    "Dans le siphon, le coude sous la vasque, qui retient ce qui est plus lourd",
    "Dans le tuyau mural, au-delà du siphon, quand les dépôts s'y sont accumulés "
    "pendant des années"]),
  ("Démonter le siphon sans inonder",
   ["Un siphon en plastique se dévisse à la main. Posez d'abord une bassine dessous, "
    "car il est plein d'eau, puis dévissez les deux écrous. Rincez-le dans un autre "
    "évier, vérifiez les joints, et revissez sans forcer. Faites couler l'eau et "
    "regardez s'il goutte.",
    "Si le siphon est en métal, ancien ou grippé, ne forcez pas&nbsp;: un écrou cassé "
    "transforme un bouchon en fuite. Nous venons avec des siphons de rechange."],
   None),
  ("Quand le bouchon est dans le mur",
   ["Si l'eau ne passe pas alors que le siphon est propre, le bouchon est dans le "
    "tuyau d'évacuation. Le furet électrique le traverse sans casser. Si le lavabo "
    "partage ce tuyau avec la douche ou la baignoire, nous les testons aussi&nbsp;: "
    "souvent, le bouchon est au point où ils se rejoignent."],
   None),
 ],
 "villes_titre": "Les lavabos bouchés à Brest, quartier par quartier",
 "villes_intro": ("La configuration des salles de bain varie beaucoup d'un quartier à "
                  "l'autre. Voici ce que nous rencontrons le plus souvent."),
 "villes": [
   ("Centre-ville", "Salles de bain d'immeubles de la Reconstruction, évacuations "
    "en fonte parfois d'origine&nbsp;: les dépôts collent à la paroi rugueuse."),
   ("Saint-Martin", "Appartements anciens et colocations, lavabos très sollicités. "
    "Les bondes à tirette encrassées y sont fréquentes."),
   ("Saint-Marc", "Pavillons et salles de bain rénovées, vasques à bonde clic-clac. "
    "Le bouchon est presque toujours sous la bonde."),
   ("Bellevue", "Logements collectifs des années 1960 et 1970. Si plusieurs "
    "logements se bouchent, c'est une colonne&nbsp;: prévenez le bailleur."),
   ("Kerinou", "Maisons de quartier, salles d'eau à l'étage reliées par de longs "
    "tuyaux horizontaux&nbsp;: le bouchon se forme souvent loin du lavabo."),
 ],
 "faq": [
  ("Pourquoi mon lavabo sent-il mauvais en plus d'être bouché&nbsp;?",
   "Les dépôts qui stagnent dans le siphon fermentent. Le nettoyage du siphon règle "
   "généralement les deux problèmes à la fois."),
  ("Le vinaigre blanc suffit-il&nbsp;?",
   "Contre un léger dépôt de calcaire, parfois. Contre des cheveux agglomérés, non."),
  ("Combien coûte un débouchage de lavabo&nbsp;?",
   "Le tarif vous est donné au téléphone avant le déplacement, selon que le bouchon "
   "est accessible ou plus loin dans le tuyau."),
  ("Comment éviter que ça recommence&nbsp;?",
   "Un filtre à cheveux sur la bonde, et un nettoyage du bouchon tous les deux mois."),
 ],
},

{
 "slug": "objet-tombe-dans-les-wc-brest",
 "court": "Objet tombé dans les WC (Brest)",
 "dept": "29", "act": "degorgement", "date": "2026-12-28", "ville": "Brest",
 "titre": "Objet tombé dans les WC à Brest : que faire — Les Plombiers Bretons",
 "h1": "Téléphone, jouet ou objet tombé dans les WC à Brest&nbsp;: surtout ne pas tirer la chasse",
 "meta": "Téléphone, jouet, bijou ou brosse tombé dans les toilettes à Brest : les gestes pour le récupérer sans boucher la canalisation. Urgence 02 20 06 00 75.",
 "mots_cles": ("objet tombé dans les WC, téléphone tombé dans les toilettes, jouet dans "
               "les toilettes, récupérer objet WC, WC bouché par un objet, objet tombé dans les toilettes Brest"),
 "chapo": ("Un téléphone qui glisse d'une poche, un jouet lancé par un enfant, un "
           "bijou, une brosse de WC&nbsp;: un objet dans la cuvette n'est pas encore un "
           "bouchon. Il le devient au premier coup de chasse. Voici comment le "
           "récupérer, et ce qu'il ne faut surtout pas faire."),
 "urgent": [
   "Ne tirez pas la chasse, et empêchez quiconque de le faire&nbsp;: c'est elle qui "
   "envoie l'objet dans le siphon.",
   "Mettez des gants, et essayez de le récupérer à la main s'il est encore visible.",
   "S'il a disparu dans le siphon, n'utilisez pas de ventouse&nbsp;: elle l'enfonce "
   "plus loin.",
   "Fermez le robinet d'arrêt du réservoir, derrière les WC, pour éviter tout "
   "remplissage accidentel.",
   "Appelez-nous en décrivant l'objet&nbsp;: taille, forme, matière.",
 ],
 "danger": ("Ne versez aucun produit chimique pour « faire passer » l'objet&nbsp;: il ne "
            "le dissoudra pas, et il rendra la récupération dangereuse pour vous comme "
            "pour le technicien."),
 "sections": [
  ("Où l'objet s'arrête",
   ["Une cuvette de WC a un siphon intégré, un coude étroit en forme de S. La plupart "
    "des objets s'y bloquent&nbsp;: c'est une bonne nouvelle, car ils sont encore "
    "accessibles. Ce qui passe le siphon peut se coincer dans la pipe de raccordement "
    "ou dans le coude de la canalisation, plus loin."],
   ["Un objet dur et plat, comme un téléphone, reste souvent coincé dans le siphon",
    "Un jouet souple ou une brosse peuvent passer et se bloquer en travers du tuyau",
    "Une lingette ou une serviette qui accompagnait l'objet aggrave le bouchon"]),
  ("Comment nous le récupérons",
   ["Nous commençons par un outil de récupération, un furet à griffes ou une pince "
    "longue, introduit dans le siphon. Si l'objet est trop engagé, nous déposons la "
    "cuvette&nbsp;: nous coupons l'eau, vidons le réservoir, desserrons les fixations "
    "et basculons la cuvette pour accéder au siphon par l'arrière. Elle est ensuite "
    "reposée avec un joint neuf.",
    "Si l'objet est passé dans la canalisation, une caméra permet de le localiser "
    "avant de le retirer, plutôt que de pousser au hasard."],
   None),
  ("Et le téléphone&nbsp;?",
   ["Un téléphone récupéré se rince à l'eau claire, s'éteint et se sèche au plus "
    "vite. Ne le rallumez pas tout de suite. Côté hygiène, désinfectez-le avec un "
    "produit compatible avec les écrans avant de le reprendre en main."],
   None),
 ],
 "villes_titre": "Récupérer un objet dans les WC, quartier par quartier",
 "villes_intro": ("La difficulté dépend du type de WC et de la canalisation qui suit. "
                  "Voici ce que nous rencontrons à Brest."),
 "villes": [
   ("Centre-ville", "WC posés au sol raccordés à des colonnes d'immeuble. Si l'objet "
    "passe le siphon, il peut atteindre la colonne commune&nbsp;: appelez vite."),
   ("Recouvrance", "Logements anciens, WC parfois scellés au sol. La dépose de la "
    "cuvette y demande plus de précautions."),
   ("Saint-Marc", "Pavillons et WC suspendus récents. Sur un WC suspendu, la dépose "
    "passe par le bâti-support&nbsp;: nous venons avec les joints adaptés."),
   ("Lambézellec", "Maisons familiales&nbsp;: les jouets d'enfants sont la première "
    "cause d'appel de ce type."),
   ("Bellevue", "Logements collectifs&nbsp;: si le WC refoule après la chute de "
    "l'objet, ne l'utilisez plus et prévenez aussi le bailleur."),
 ],
 "faq": [
  ("Faut-il forcément démonter la cuvette&nbsp;?",
   "Non. Dans la majorité des cas, l'objet se récupère par le siphon avec un outil "
   "adapté. La dépose n'intervient que s'il est trop engagé."),
  ("Et si je ne retrouve rien&nbsp;?",
   "Si l'objet est passé, surveillez l'écoulement. Un WC qui se vide plus lentement "
   "dans les jours qui suivent signale qu'il est bloqué plus loin."),
  ("Est-ce couvert par l'assurance&nbsp;?",
   "La récupération elle-même rarement. Les dégâts causés par un débordement "
   "peuvent l'être au titre du dégât des eaux."),
  ("Combien de temps dure l'intervention&nbsp;?",
   "De quelques minutes à une heure si la cuvette doit être déposée et reposée."),
 ],
},

# ============================================================== 35 — RENNES
{
 "slug": "fuite-receveur-de-douche-rennes",
 "court": "Fuite sous la douche (Rennes)",
 "dept": "35", "act": "plomberie", "date": "2026-12-28", "ville": "Rennes",
 "titre": "Fuite sous le receveur de douche à Rennes — Les Plombiers Bretons",
 "h1": "Fuite sous le receveur de douche à Rennes&nbsp;: trouver si c'est la bonde, les joints ou l'arrivée d'eau",
 "meta": "Douche qui fuit, tache au plafond du dessous ou joint de douche qui laisse passer l'eau à Rennes : le test pour trouver l'origine. 02 20 06 00 75.",
 "mots_cles": ("douche qui fuit, fuite receveur de douche, infiltration douche, joint de "
               "douche qui fuit, fuite bonde de douche, tache plafond sous la douche, "
               "fuite de douche Rennes"),
 "chapo": ("Une tache qui grandit au plafond de la pièce du dessous, un carrelage qui "
           "sonne creux devant la douche, un joint noirci qui s'effrite&nbsp;: la douche "
           "fuit, mais pas forcément là où on le croit. Avant de casser quoi que ce "
           "soit, un test simple dit si l'eau passe par la bonde, par les joints ou "
           "par l'arrivée d'eau."),
 "urgent": [
   "Arrêtez d'utiliser la douche jusqu'au diagnostic&nbsp;: chaque douche ajoute de "
   "l'eau sous le receveur ou dans le plancher.",
   "En appartement, prévenez le voisin du dessous et demandez-lui de surveiller son "
   "plafond.",
   "Si une tache apparaît près d'un plafonnier, faites couper le circuit d'éclairage "
   "de la pièce touchée.",
   "Photographiez les traces d'humidité, chez vous et en dessous, avec la date.",
   "Appelez-nous&nbsp;: le test de la douche se fait en notre présence, en moins "
   "d'une heure.",
 ],
 "danger": ("Ne refaites pas les joints au silicone par-dessus les anciens en espérant "
            "régler la fuite&nbsp;: si l'eau passe par la bonde ou par un raccord, vous "
            "masquez le symptôme pendant que le plancher continue de s'imbiber."),
 "sections": [
  ("Le test en trois temps",
   ["Une fuite de douche ne vient que de trois endroits. Nous les testons séparément, "
    "en faisant couler l'eau là où elle ne peut toucher que l'un d'eux&nbsp;:"],
   ["La bonde&nbsp;: on remplit le receveur bouchon fermé, sans toucher aux parois. "
    "Si l'eau descend sans passer par le siphon, la bonde ou son joint fuit",
    "Les joints et le carrelage&nbsp;: on arrose les parois et les angles, receveur "
    "vide. Si la fuite réapparaît, ce sont les joints ou le silicone",
    "L'arrivée d'eau&nbsp;: robinetterie fermée, on observe le compteur. S'il tourne, "
    "c'est un raccord encastré derrière le mitigeur qui fuit en permanence"]),
  ("Ce qui se répare sans casser",
   ["Un joint de bonde, un silicone périphérique ou une bonde fendue se remplacent "
    "sans toucher au carrelage, dès lors que la bonde est accessible par le dessus. "
    "Les joints de carrelage poreux se refont et s'imperméabilisent.",
    "Une fuite sur un raccord encastré demande d'ouvrir, mais au bon endroit&nbsp;: "
    "la caméra thermique ou le gaz traceur localisent le point exact, et l'ouverture "
    "se limite à quelques carreaux. Vous connaissez l'étendue des travaux avant que "
    "nous commencions."],
   None),
  ("En copropriété, qui fait quoi",
   ["Si l'eau de votre douche abîme le plafond du voisin, la fuite est chez vous et "
    "sa réparation vous revient. Les dégâts chez le voisin relèvent des assurances, "
    "via un constat amiable de dégât des eaux. Notre rapport, avec l'origine de la "
    "fuite et les photos, accélère le traitement du dossier."],
   None),
 ],
 "villes_titre": "Les fuites de douche à Rennes, quartier par quartier",
 "villes_intro": ("Le type d'immeuble change la façon dont la fuite se manifeste et la "
                  "façon de la réparer. Voici nos repères rennais."),
 "villes": [
   ("Centre historique", "Immeubles anciens à planchers bois. L'eau d'une douche qui "
    "fuit s'y propage vite et marque le plafond du dessous en quelques jours."),
   ("Thabor – Saint-Hélier", "Immeubles bourgeois et appartements rénovés, douches "
    "créées à la place de baignoires. Les bondes posées en rénovation sont souvent "
    "en cause."),
   ("Villejean", "Grands ensembles et logements étudiants, douches très utilisées. "
    "Joints de carrelage fatigués et silicones à refaire en tête de liste."),
   ("Le Blosne", "Immeubles des années 1960 et 1970 à dalles béton. La fuite y "
    "marque moins vite, mais elle descend parfois sur plusieurs étages."),
   ("Baud-Chardonnet", "Quartier récent, douches à l'italienne. Si le logement a "
    "moins de dix ans, la garantie décennale du constructeur peut s'appliquer."),
 ],
 "faq": [
  ("Comment savoir si ma douche fuit vraiment&nbsp;?",
   "Si une tache apparaît ou grandit sous la douche après chaque utilisation, et "
   "sèche quand la douche ne sert pas, la fuite est quasi certaine. Le test en trois "
   "temps en donne l'origine."),
  ("Faut-il refaire toute la douche&nbsp;?",
   "Rarement. Une bonde, un joint ou un silicone suffisent dans la majorité des cas. "
   "La réfection complète ne se justifie que si l'étanchéité sous le carrelage est "
   "défaillante."),
  ("Mon assurance couvre-t-elle la recherche de fuite&nbsp;?",
   "Beaucoup de contrats habitation prennent en charge la recherche de fuite quand "
   "elle cause un dégât des eaux. Vérifiez votre contrat et gardez notre rapport."),
  ("Combien de temps attendre avant de réutiliser la douche&nbsp;?",
   "Après un silicone neuf, comptez au moins vingt-quatre heures de séchage. Après "
   "une bonde remplacée, la douche est utilisable tout de suite."),
 ],
},

{
 "slug": "fuite-colonne-eau-immeuble-rennes",
 "court": "Fuite sur colonne d'eau d'immeuble (Rennes)",
 "dept": "35", "act": "plomberie", "date": "2026-12-28", "ville": "Rennes",
 "titre": "Fuite sur la colonne d'eau d'un immeuble à Rennes — Les Plombiers Bretons",
 "h1": "Fuite sur la colonne d'eau d'un immeuble à Rennes&nbsp;: qui appeler, qui coupe, qui paie",
 "meta": "Fuite d'eau dans les parties communes, la gaine technique ou sur la colonne montante d'un immeuble à Rennes : qui coupe l'eau et qui intervient. 02 20 06 00 75.",
 "mots_cles": ("fuite colonne montante immeuble, fuite parties communes que faire, fuite "
               "gaine technique palier, colonne d'eau froide qui fuit, fuite avant "
               "compteur appartement, fuite colonne d'eau Rennes"),
 "chapo": ("De l'eau qui coule dans la gaine technique du palier, une flaque au pied "
           "d'une colonne en cave, un mur de cage d'escalier qui ruisselle&nbsp;: en "
           "immeuble, une fuite sur l'alimentation commune touche tout le monde et "
           "n'appartient à personne en particulier. Voici à qui revient chaque geste, "
           "pour ne pas perdre une heure à se renvoyer la question."),
 "urgent": [
   "Prévenez immédiatement le gardien ou l'astreinte du syndic&nbsp;: c'est lui qui "
   "a accès à la vanne de pied de colonne.",
   "Si l'eau coule près des compteurs électriques ou d'un tableau de palier, "
   "n'approchez pas et signalez-le en priorité.",
   "Si la fuite est après votre compteur individuel, côté appartement, fermez votre "
   "vanne de logement.",
   "Prévenez les voisins des étages inférieurs, qui peuvent être touchés avant vous.",
   "Photographiez la fuite et ses traces&nbsp;: elles serviront au syndic et aux "
   "assurances.",
 ],
 "danger": ("N'ouvrez pas une gaine technique où l'eau ruisselle sur des câbles ou des "
            "compteurs électriques. Le risque d'électrocution est réel&nbsp;: signalez-le "
            "au gardien ou au syndic, qui fait couper le courant avant toute "
            "intervention."),
 "sections": [
  ("Avant ou après le compteur&nbsp;: la question qui décide de tout",
   ["Dans un immeuble, l'eau monte par une colonne commune puis se répartit dans "
    "chaque logement, généralement par un compteur individuel posé au palier ou dans "
    "le logement. La frontière entre ce qui est commun et ce qui est privé passe "
    "souvent par ce compteur, mais le règlement de copropriété peut la placer "
    "ailleurs&nbsp;:"],
   ["Fuite sur la colonne ou avant le compteur&nbsp;: partie commune, le syndic fait "
    "intervenir et la copropriété paie",
    "Fuite après le compteur, dans votre logement&nbsp;: partie privative, à votre "
    "charge ou à celle du propriétaire si vous êtes locataire",
    "Fuite sur la vanne même du logement&nbsp;: tout dépend du règlement de "
    "copropriété, qu'il faut consulter"]),
  ("Ce que nous faisons sur place",
   ["Sur une colonne, nous intervenons à la demande du syndic, du gardien ou du "
    "bailleur, qui autorise la coupure. Nous isolons la colonne, réparons ou "
    "remplaçons le tronçon en cause, puis remettons en eau progressivement en "
    "purgeant l'air, étage par étage. Les habitants sont prévenus de la durée de la "
    "coupure avant qu'elle commence.",
    "Dans les immeubles rennais des années 1960 et 1970, les colonnes d'origine en "
    "acier galvanisé arrivent souvent en fin de vie&nbsp;: une fuite en annonce "
    "d'autres. Nous le signalons au syndic avec un état des lieux, pour qu'il puisse "
    "programmer un remplacement plutôt que de subir les urgences."],
   None),
  ("Locataire, propriétaire, syndic&nbsp;: qui appeler",
   ["Locataire, prévenez votre propriétaire ou votre agence en plus du gardien. "
    "Propriétaire occupant, appelez le syndic et, si la fuite est chez vous, "
    "votre assureur. Si personne ne répond et que l'eau coule, vous pouvez nous "
    "appeler directement&nbsp;: nous sécurisons, et le syndic est informé."],
   None),
 ],
 "villes_titre": "Les fuites de colonnes à Rennes, quartier par quartier",
 "villes_intro": ("L'âge des immeubles dit beaucoup de l'état des colonnes d'eau. "
                  "Voici ce que nous rencontrons dans les principaux quartiers."),
 "villes": [
   ("Centre historique", "Immeubles anciens aux colonnes plusieurs fois reprises. "
    "La vanne de pied de colonne y est parfois difficile à trouver&nbsp;: le gardien "
    "est précieux."),
   ("Villejean", "Grands ensembles des années 1960 et 1970, colonnes souvent "
    "d'origine. Les fuites y sont fréquentes et annoncent un remplacement à prévoir."),
   ("Maurepas", "Immeubles collectifs gérés pour beaucoup par des bailleurs "
    "sociaux&nbsp;: c'est le bailleur qui fait intervenir sur les parties communes."),
   ("Le Blosne", "Immeubles de grande hauteur&nbsp;: une coupure de colonne y concerne "
    "beaucoup de logements, d'où l'importance de prévenir avant de couper."),
   ("Cleunay", "Mélange de petits collectifs et de maisons. En petit collectif sans "
    "gardien, le syndic bénévole est souvent le seul contact."),
 ],
 "faq": [
  ("Qui paie une fuite sur la colonne montante&nbsp;?",
   "La colonne est en principe une partie commune&nbsp;: la réparation est payée par "
   "la copropriété. Le règlement de copropriété peut toutefois préciser les choses."),
  ("Puis-je faire intervenir un plombier moi-même&nbsp;?",
   "Pour sécuriser une fuite active, oui, en prévenant le syndic. Pour réparer une "
   "partie commune, c'est le syndic qui commande les travaux."),
  ("Combien de temps dure une coupure de colonne&nbsp;?",
   "Une à trois heures pour une réparation localisée. Le temps est annoncé aux "
   "habitants avant la coupure."),
  ("La fuite est sur la vanne de mon appartement&nbsp;: c'est à moi&nbsp;?",
   "Cela dépend du règlement de copropriété, qui fixe la limite entre parties "
   "communes et privatives. Consultez-le ou interrogez le syndic."),
 ],
},

{
 "slug": "canalisation-bouchee-apres-travaux-rennes",
 "court": "Canalisation bouchée après travaux (Rennes)",
 "dept": "35", "act": "degorgement", "date": "2026-12-28", "ville": "Rennes",
 "titre": "Canalisation bouchée après travaux à Rennes — Les Plombiers Bretons",
 "h1": "Canalisation bouchée après des travaux à Rennes&nbsp;: plâtre, ciment, colle de carrelage",
 "meta": "Évacuation bouchée après des travaux de rénovation à Rennes : plâtre, ciment ou colle dans les canalisations. Ce qu'il faut faire tout de suite. 02 20 06 00 75.",
 "mots_cles": ("canalisation bouchée après travaux, ciment dans canalisation, plâtre dans "
               "évacuation, colle carrelage dans les WC, gravats dans canalisation, "
               "canalisation bouchée après travaux Rennes"),
 "chapo": ("Les travaux sont finis, ou presque, et l'évier, la douche ou les WC ne "
           "s'évacuent plus. Quelqu'un a rincé un seau de plâtre, de colle à "
           "carrelage ou de ciment dans une évacuation. Ces matériaux durcissent "
           "dans le tuyau&nbsp;: plus on attend, plus le débouchage est lourd."),
 "urgent": [
   "Appelez vite&nbsp;: un mortier encore frais se rince, un mortier pris doit être "
   "fraisé dans la canalisation.",
   "Ne versez plus d'eau dans l'évacuation concernée&nbsp;: l'eau fait prendre le "
   "ciment et le plâtre.",
   "Demandez aux artisans ce qui a été rincé, à quel endroit et à quelle heure.",
   "Ne mettez pas de déboucheur chimique&nbsp;: il ne dissout ni le ciment ni le "
   "plâtre.",
   "En copropriété, prévenez le syndic si plusieurs logements sont touchés.",
 ],
 "danger": ("N'essayez pas de casser un bouchon de ciment avec une tige métallique ou "
            "un furet de location&nbsp;: un tuyau en PVC se perce, un tuyau en fonte "
            "ancien se fend. La fraise rotative s'utilise avec une caméra, pour voir "
            "ce qu'on fait."),
 "sections": [
  ("Pourquoi c'est une course contre la montre",
   ["Le plâtre fait prise en quelques dizaines de minutes, le ciment et les colles à "
    "carrelage en quelques heures. Tant qu'ils sont frais, un hydrocurage les "
    "évacue. Une fois durs, ils forment dans le tuyau un bouchon aussi solide que la "
    "canalisation elle-même. Les situations les plus fréquentes que nous voyons sur "
    "les chantiers de rénovation&nbsp;:"],
   ["Un seau de lavage de carrelage vidé dans les WC, avec le reste de joint",
    "Des outils rincés dans la douche ou l'évier pendant le chantier",
    "Des gravats tombés dans une évacuation laissée ouverte, sans bouchon de "
    "protection",
    "De la colle ou du mortier coulé dans une bonde de douche à l'italienne pendant "
    "la pose"]),
  ("Ce que nous faisons",
   ["Nous commençons par une inspection caméra&nbsp;: elle dit ce qui bouche, sur "
    "quelle longueur et à quel stade de prise. Un dépôt frais s'évacue à "
    "l'hydrocurage. Un dépôt durci se retire à la fraise rotative, une tête qui "
    "grignote le bouchon sans attaquer la paroi, en contrôlant à la caméra.",
    "Si le tuyau a été endommagé, ou si le bouchon est trop long pour être fraisé, "
    "le tronçon est remplacé. Nous vous remettons un rapport avec les images&nbsp;: "
    "il sert à faire valoir vos droits auprès de l'entreprise de travaux si elle est "
    "à l'origine du bouchon."],
   None),
  ("Qui paie&nbsp;?",
   ["Si le bouchon vient des travaux d'une entreprise, c'est en principe à elle "
    "d'assumer le débouchage, au titre de sa responsabilité ou de son assurance. Le "
    "rapport caméra en est la preuve. Si vous avez fait les travaux vous-même, le "
    "débouchage vous revient."],
   None),
 ],
 "villes_titre": "Les bouchons de chantier à Rennes, quartier par quartier",
 "villes_intro": ("Rennes rénove beaucoup&nbsp;: appartements anciens, logements "
                  "locatifs, immeubles des années 1970. Voici où nous intervenons le "
                  "plus souvent après travaux."),
 "villes": [
   ("Centre historique", "Rénovations d'appartements anciens à évacuations en fonte. "
    "Un bouchon de ciment y demande des précautions&nbsp;: la fonte ancienne se fend."),
   ("Sainte-Thérèse", "Maisons de ville rénovées, salles de bain refaites "
    "entièrement&nbsp;: les bondes de douche à l'italienne sont souvent touchées."),
   ("Villejean", "Logements locatifs remis à neuf entre deux locataires, chantiers "
    "rapides&nbsp;: le seau rincé dans les WC est la cause numéro un."),
   ("Cleunay", "Maisons rénovées par leurs propriétaires. Le bouchon vient souvent "
    "d'un rinçage d'outils dans l'évier du garage."),
   ("Baud-Chardonnet", "Logements neufs et aménagements de fin de chantier. Si le "
    "logement est sous garantie, signalez le bouchon au promoteur."),
 ],
 "faq": [
  ("Un déboucheur peut-il dissoudre le ciment&nbsp;?",
   "Non. Aucun déboucheur ménager ne dissout le ciment, le plâtre ou la colle "
   "durcis. Seule une action mécanique les retire."),
  ("Combien de temps ai-je avant que ça durcisse&nbsp;?",
   "Quelques dizaines de minutes pour le plâtre, quelques heures pour le ciment et "
   "les colles. Appelez dès que vous constatez le problème."),
  ("Faut-il remplacer la canalisation&nbsp;?",
   "Pas forcément. Un bouchon durci se fraise dans la plupart des cas. Le "
   "remplacement n'intervient que si le tuyau est abîmé ou le bouchon très long."),
  ("L'entreprise de travaux doit-elle payer&nbsp;?",
   "Si elle est à l'origine du bouchon, c'est en principe à elle d'en assumer le "
   "coût. Notre rapport caméra documente la cause."),
 ],
},

{
 "slug": "wc-qui-se-vide-tout-seul-gargouille-rennes",
 "court": "WC qui se vide tout seul (Rennes)",
 "dept": "35", "act": "degorgement", "date": "2026-12-28", "ville": "Rennes",
 "titre": "WC qui se vide tout seul ou qui gargouille à Rennes — Les Plombiers Bretons",
 "h1": "WC qui se vide tout seul ou qui gargouille à Rennes&nbsp;: un bouchon qui s'annonce",
 "meta": "Niveau d'eau qui baisse dans la cuvette, WC qui gargouille quand on vide la baignoire à Rennes : les causes et ce qu'il faut faire. 02 20 06 00 75.",
 "mots_cles": ("WC qui se vide tout seul, toilettes qui gargouillent, niveau d'eau bas "
               "cuvette WC, glouglou dans les toilettes, canalisation qui gargouille, "
               "WC qui gargouille Rennes"),
 "chapo": ("L'eau de la cuvette baisse toute seule, ou les toilettes gargouillent "
           "quand quelqu'un vide la baignoire ou que le lave-linge vidange. Ce n'est "
           "pas encore un bouchon, mais c'en est souvent l'annonce&nbsp;: l'air ne "
           "circule plus correctement dans les canalisations. Voici ce que cela "
           "signifie et ce qu'il faut faire avant que ça déborde."),
 "urgent": [
   "Remettez de l'eau dans la cuvette avec un seau si le niveau a beaucoup baissé&nbsp;: "
   "sans cette garde d'eau, les odeurs d'égout remontent.",
   "Notez ce qui déclenche le gargouillis&nbsp;: baignoire, lave-linge, WC du voisin.",
   "Vérifiez qu'aucun fil, tissu ou papier ne pend dans la cuvette&nbsp;: il aspire "
   "l'eau par capillarité.",
   "Si les autres évacuations se vident plus lentement que d'habitude, limitez leur "
   "usage.",
   "Appelez-nous si le phénomène se répète ou s'accompagne d'odeurs.",
 ],
 "danger": ("Ne vous contentez pas de remettre de l'eau à chaque fois en ignorant le "
            "problème&nbsp;: un siphon qui se vide est un siphon qui laisse passer les "
            "gaz d'égout, dont l'odeur n'est que la partie visible."),
 "sections": [
  ("Pourquoi l'eau de la cuvette disparaît",
   ["L'eau qui reste au fond de la cuvette est une garde d'eau&nbsp;: elle bouche le "
    "siphon et empêche les gaz de l'égout de remonter. Elle disparaît pour l'une de "
    "ces raisons&nbsp;:"],
   ["Une dépression dans la canalisation&nbsp;: quand un gros volume d'eau descend "
    "ailleurs, il aspire l'eau du siphon des WC, faute d'air",
    "Une ventilation bouchée ou absente&nbsp;: la colonne ou le tuyau qui doit faire "
    "entrer l'air par le toit ne joue plus son rôle",
    "Un bouchon partiel en aval, qui ralentit l'écoulement et provoque des remous",
    "Un fil ou un tissu qui pend dans la cuvette et aspire l'eau goutte à goutte",
    "Plus rarement, une fissure de la céramique"]),
  ("Le gargouillis, signe d'un bouchon en formation",
   ["Quand les toilettes gargouillent au moment où la baignoire ou le lave-linge se "
    "vide, l'air cherche à passer par le seul chemin disponible&nbsp;: votre siphon. "
    "C'est souvent le signe que la canalisation commune se rétrécit, par des dépôts "
    "ou un bouchon naissant. Traité à ce stade, le problème se règle par un "
    "débouchage simple. Attendu, il finit en refoulement."],
   None),
  ("Ce que nous vérifions",
   ["Nous testons l'écoulement de chaque appareil, puis nous contrôlons la "
    "ventilation de la canalisation. En appartement, la ventilation est celle de la "
    "colonne commune&nbsp;: si elle est en cause, l'information va au syndic. En "
    "maison, nous vérifions la sortie en toiture et, s'il y en a un, le clapet "
    "aérateur, une petite valve qui laisse entrer l'air et qui finit par se bloquer. "
    "Un curage de la partie bouchée règle le reste."],
   None),
 ],
 "villes_titre": "Les WC qui gargouillent à Rennes, quartier par quartier",
 "villes_intro": ("La façon dont les logements sont ventilés change d'un type "
                  "d'immeuble à l'autre. Voici ce que nous constatons à Rennes."),
 "villes": [
   ("Centre historique", "Immeubles anciens dont les colonnes ont été prolongées au "
    "fil des rénovations, parfois sans ventilation suffisante&nbsp;: les gargouillis "
    "y sont fréquents."),
   ("Villejean", "Grands ensembles, colonnes longues et très sollicitées. Un "
    "gargouillis partagé par plusieurs logements signale la colonne."),
   ("Maurepas", "Logements collectifs gérés par des bailleurs&nbsp;: si le problème "
    "touche la colonne, c'est au bailleur de faire intervenir."),
   ("Bréquigny", "Immeubles et maisons. En maison, le clapet aérateur sous l'évier "
    "ou derrière les WC est souvent bloqué."),
   ("Thabor – Saint-Hélier", "Appartements rénovés où une salle de bain a été "
    "ajoutée loin de la colonne&nbsp;: l'évacuation longue manque d'air."),
 ],
 "faq": [
  ("Est-ce que c'est grave si mes WC gargouillent&nbsp;?",
   "Pas immédiatement, mais c'est un signal. Le plus souvent, un bouchon se forme ou "
   "la ventilation ne fonctionne plus. Traité tôt, c'est une intervention simple."),
  ("Pourquoi ça sent l'égout dans les toilettes&nbsp;?",
   "Parce que le siphon s'est vidé et ne joue plus son rôle de barrière. Remettre de "
   "l'eau soulage, mais il faut traiter la cause."),
  ("En appartement, qui paie&nbsp;?",
   "Si la colonne commune ou sa ventilation est en cause, c'est la copropriété. Si "
   "le problème est dans votre logement, il est à votre charge."),
  ("Un clapet aérateur, c'est quoi&nbsp;?",
   "Une petite valve qui laisse entrer l'air dans la canalisation quand l'eau "
   "descend, sans laisser sortir les odeurs. Elle s'use et se remplace facilement."),
 ],
},

# ============================================================= 56 — LORIENT
{
 "slug": "mitigeur-douche-bloque-eau-brulante-lorient",
 "court": "Mitigeur de douche bloqué (Lorient)",
 "dept": "56", "act": "plomberie", "date": "2026-12-28", "ville": "Lorient",
 "titre": "Mitigeur de douche bloqué, eau brûlante ou froide à Lorient — Les Plombiers Bretons",
 "h1": "Mitigeur de douche bloqué à Lorient&nbsp;: eau brûlante, eau froide ou température qui saute",
 "meta": "Douche qui ne sort que brûlante ou que froide, mitigeur thermostatique bloqué ou qui ne règle plus à Lorient : les causes et la réparation. 02 20 06 00 75.",
 "mots_cles": ("mitigeur thermostatique bloqué, douche eau brûlante, douche que de l'eau "
               "froide, température douche qui varie, cartouche thermostatique, "
               "mitigeur thermostatique Lorient"),
 "chapo": ("La douche ne donne plus que de l'eau froide, ou au contraire brûlante, ou "
           "la température saute d'un extrême à l'autre en pleine douche. Le chauffe-eau "
           "fonctionne pourtant, puisque l'évier donne de l'eau chaude. Le coupable est "
           "presque toujours le mitigeur, et il se répare souvent sans être changé."),
 "urgent": [
   "Si l'eau sort brûlante, n'utilisez plus la douche, surtout pour un enfant ou "
   "une personne âgée.",
   "Vérifiez si l'évier ou le lavabo donnent de l'eau chaude normalement&nbsp;: c'est "
   "le test qui met le chauffe-eau hors de cause.",
   "Ne forcez pas la butée de sécurité des 38&nbsp;°C pour obtenir plus chaud&nbsp;: "
   "elle est là pour éviter les brûlures.",
   "Si le mitigeur fuit en plus, coupez ses robinets d'arrêt s'il en a, sinon la "
   "vanne générale.",
   "Notez la marque du mitigeur, souvent gravée sur le corps ou la poignée.",
 ],
 "danger": ("Une eau à 60&nbsp;°C brûle gravement la peau en quelques secondes, celle "
            "d'un enfant encore plus vite. Tant que le mitigeur ne régule plus, "
            "personne ne se douche sans avoir testé la température à la main."),
 "sections": [
  ("Pourquoi un mitigeur se dérègle",
   ["Un mitigeur thermostatique mélange l'eau chaude et l'eau froide grâce à une "
    "cartouche qui réagit à la température. Quand il se dérègle, la cause est "
    "presque toujours l'une de celles-ci&nbsp;:"],
   ["La cartouche thermostatique entartrée ou grippée, qui ne bouge plus",
    "Les clapets anti-retour bloqués, qui laissent l'eau froide et chaude se mélanger "
    "dans les tuyaux",
    "Des impuretés arrivées après une coupure d'eau ou des travaux, qui obstruent "
    "les filtres d'entrée",
    "Un écart de pression entre l'eau chaude et l'eau froide, par exemple quand la "
    "chasse d'eau se remplit pendant la douche"]),
  ("La réparation",
   ["Nous démontons le mitigeur, nettoyons les filtres d'entrée, et testons la "
    "cartouche et les clapets. Une cartouche grippée se remplace&nbsp;: pour les "
    "marques courantes, nous l'avons dans le véhicule. Après remontage, nous "
    "réglons la butée de sécurité à 38&nbsp;°C et vérifions la température au "
    "thermomètre.",
    "Si le corps du mitigeur est fissuré, si les pièces ne sont plus fabriquées, ou "
    "si les raccords muraux fuient, le remplacement s'impose. Vous avez le prix des "
    "deux options avant de décider."],
   None),
  ("Éviter la récidive",
   ["L'eau bretonne, douce, entartre moins qu'ailleurs en France, mais les impuretés, "
    "elles, arrivent à chaque coupure du réseau. Faire couler l'eau quelques "
    "instants au robinet de l'évier avant de rouvrir la douche après une coupure "
    "protège la cartouche."],
   None),
 ],
 "villes_titre": "Les douches que nous dépannons à Lorient",
 "villes_intro": ("Lorient a été largement reconstruite après la guerre, et ses "
                  "salles de bain ont été refaites par vagues. Voici nos repères."),
 "villes": [
   ("Centre-ville", "Immeubles de la Reconstruction, salles de bain rénovées avec "
    "des mitigeurs récents. La cartouche est presque toujours la pièce en cause."),
   ("Merville", "Maisons et petits immeubles, souvent rénovés par étapes&nbsp;: on y "
    "trouve encore des mitigeurs anciens dont les pièces sont difficiles à trouver."),
   ("Keryado", "Pavillons familiaux, douches très utilisées. Les clapets "
    "anti-retour s'y bloquent régulièrement."),
   ("Kervénanec", "Logements collectifs. Si plusieurs appartements ont le même "
    "problème après une coupure, des impuretés sont arrivées par le réseau."),
   ("Lanveur", "Maisons et collectifs. Nous y voyons souvent des douches dont la "
    "température varie quand la chasse d'eau se remplit."),
 ],
 "faq": [
  ("Mon chauffe-eau est-il en panne&nbsp;?",
   "Si l'évier ou le lavabo donnent de l'eau chaude normalement, non. Le problème "
   "est dans le mitigeur de la douche."),
  ("Peut-on régler soi-même la température&nbsp;?",
   "La poignée graduée règle la température voulue. La butée de sécurité, elle, "
   "doit rester à 38&nbsp;°C pour éviter les brûlures."),
  ("Combien coûte une cartouche thermostatique&nbsp;?",
   "Le prix dépend de la marque. Nous vous le donnons au téléphone si vous "
   "connaissez le modèle, et sur place sinon, avant toute intervention."),
  ("Combien de temps dure la réparation&nbsp;?",
   "Environ une heure, réglage et test de température compris."),
 ],
},

{
 "slug": "fuite-au-pied-des-wc-lorient",
 "court": "Fuite au pied des WC (Lorient)",
 "dept": "56", "act": "plomberie", "date": "2026-12-28", "ville": "Lorient",
 "titre": "Fuite au pied des WC à Lorient : d'où vient l'eau — Les Plombiers Bretons",
 "h1": "Eau au pied des WC à Lorient&nbsp;: flexible, joint de sortie ou condensation&nbsp;?",
 "meta": "Flaque d'eau au pied des toilettes à Lorient : flexible, joint de pipe, réservoir, condensation. Le test pour trouver la fuite et la réparer. 02 20 06 00 75.",
 "mots_cles": ("fuite au pied des WC, eau au sol toilettes, flaque sous les WC, fuite "
               "pipe WC, joint de sortie WC qui fuit, réservoir WC qui goutte, "
               "fuite WC Lorient"),
 "chapo": ("Une flaque revient au pied des toilettes, ou le sol reste humide autour "
           "de la cuvette. L'eau peut venir du réseau d'eau propre ou de "
           "l'évacuation, et la différence compte&nbsp;: dans un cas c'est de l'eau "
           "claire, dans l'autre des eaux usées. Voici comment savoir d'où elle vient."),
 "urgent": [
   "Essuyez entièrement le sol et le pied de la cuvette, puis posez du papier "
   "absorbant tout autour.",
   "Observez où le papier se mouille en premier&nbsp;: derrière, sous le réservoir, "
   "ou au pied de la cuvette.",
   "Si la flaque apparaît surtout après avoir tiré la chasse, n'utilisez plus les "
   "WC.",
   "Si elle apparaît sans que personne ne les utilise, fermez le robinet d'arrêt du "
   "réservoir.",
   "Si l'eau est sale ou sent mauvais, aérez et appelez-nous&nbsp;: c'est "
   "l'évacuation.",
 ],
 "danger": ("Une fuite d'eaux usées au pied des WC imbibe le sol et le plancher, et "
            "elle n'est pas hygiénique. Ne vous contentez pas d'éponger chaque jour&nbsp;: "
            "en appartement, elle finit souvent au plafond du voisin."),
 "sections": [
  ("Les quatre origines possibles",
   ["L'endroit et le moment où l'eau apparaît disent presque toujours d'où elle "
    "vient&nbsp;:"],
   ["Derrière les WC, sans qu'on les utilise&nbsp;: le flexible d'alimentation ou le "
    "robinet d'arrêt, qui suintent en permanence",
    "Sous le réservoir, goutte à goutte&nbsp;: les joints de fixation entre le "
    "réservoir et la cuvette",
    "Au pied de la cuvette, après chaque chasse&nbsp;: le joint de la pipe de "
    "raccordement, entre la cuvette et l'évacuation",
    "Des gouttes partout sur la céramique, sans fuite franche&nbsp;: de la "
    "condensation"]),
  ("La condensation, fréquente près de la mer",
   ["Quand l'air de la salle de bain est humide et que l'eau du réservoir est "
    "froide, l'humidité se dépose sur la céramique et ruisselle jusqu'au sol. "
    "C'est fréquent dans les logements mal ventilés d'une ville côtière comme "
    "Lorient, surtout en hiver. Le test est simple&nbsp;: si la céramique est "
    "couverte de fines gouttes et que le phénomène s'arrête quand la pièce est "
    "aérée, ce n'est pas une fuite. La solution est alors une meilleure "
    "ventilation, pas un plombier."],
   None),
  ("Les réparations",
   ["Un flexible ou un robinet d'arrêt se remplacent en quelques minutes. Les joints "
    "du réservoir demandent de le déposer, puis de le reposer avec des joints neufs. "
    "Le joint de pipe impose de desceller ou de déposer la cuvette&nbsp;: nous la "
    "reposons ensuite sur un joint neuf, en vérifiant que la cuvette est bien "
    "fixée, car une cuvette qui bouge finit toujours par refaire fuir ce joint."],
   None),
 ],
 "villes_titre": "Les fuites de WC à Lorient, quartier par quartier",
 "villes_intro": ("Le type de logement et sa ventilation changent beaucoup l'origine "
                  "de la fuite. Voici ce que nous constatons."),
 "villes": [
   ("Centre-ville", "Appartements de la Reconstruction, WC posés au sol et "
    "raccordés à des colonnes d'immeuble. Le joint de pipe est souvent fatigué."),
   ("Le Moustoir", "Petits immeubles et maisons, pièces d'eau parfois sans fenêtre. "
    "La condensation y est une cause fréquente."),
   ("Keryado", "Pavillons des années 1960 à 1980, flexibles d'origine qui "
    "vieillissent&nbsp;: nous les changeons très souvent."),
   ("Bois-du-Château", "Logements collectifs. En cas de fuite d'évacuation, "
    "prévenez aussi le bailleur et le voisin du dessous."),
   ("Merville", "Maisons rénovées, WC suspendus de plus en plus fréquents. Sur un "
    "WC suspendu, la fuite vient souvent du raccordement derrière le bâti."),
 ],
 "faq": [
  ("Comment savoir si c'est de la condensation&nbsp;?",
   "Si toute la céramique est couverte de fines gouttes, surtout le réservoir, et "
   "que cela cesse quand la pièce est aérée, c'est de la condensation."),
  ("Peut-on continuer à utiliser les WC&nbsp;?",
   "Si la fuite est sur l'alimentation, oui, en surveillant. Si elle apparaît après "
   "chaque chasse, non&nbsp;: c'est l'évacuation qui fuit."),
  ("Faut-il changer la cuvette&nbsp;?",
   "Rarement. Un joint neuf suffit dans la grande majorité des cas, sauf si la "
   "céramique est fissurée."),
  ("Combien de temps dure la réparation&nbsp;?",
   "Quelques minutes pour un flexible, une heure environ pour un joint de pipe avec "
   "dépose de la cuvette."),
 ],
},

{
 "slug": "siphon-de-sol-bouche-garage-lorient",
 "court": "Siphon de sol bouché (Lorient)",
 "dept": "56", "act": "degorgement", "date": "2026-12-28", "ville": "Lorient",
 "titre": "Siphon de sol bouché (garage, buanderie) à Lorient — Les Plombiers Bretons",
 "h1": "Siphon de sol bouché à Lorient&nbsp;: garage, buanderie, cave ou terrasse qui ne s'évacue plus",
 "meta": "Siphon de sol ou caniveau bouché dans un garage, une buanderie ou sur une terrasse à Lorient : nettoyer, déboucher, éviter les odeurs. 02 20 06 00 75.",
 "mots_cles": ("siphon de sol bouché, évacuation garage bouchée, siphon de sol qui sent "
               "mauvais, caniveau bouché, siphon buanderie bouché, grille d'évacuation "
               "terrasse bouchée, siphon de sol bouché Lorient"),
 "chapo": ("L'eau stagne dans le garage après un lavage, la buanderie se remplit quand "
           "le lave-linge vidange, ou la grille de la terrasse déborde à chaque "
           "averse. Un siphon de sol est fait pour être oublié&nbsp;: c'est justement "
           "pour cela qu'il se bouche. Voici comment le remettre en service."),
 "urgent": [
   "Arrêtez ce qui envoie de l'eau vers le siphon&nbsp;: lave-linge, nettoyeur, "
   "tuyau d'arrosage.",
   "Retirez la grille et le panier s'il y en a un, avec des gants.",
   "Enlevez à la main la boue, le sable, les feuilles ou les poils accumulés.",
   "Versez un seau d'eau&nbsp;: si elle ne descend pas, le bouchon est plus loin.",
   "Si de l'eau sale remonte par le siphon sans que vous en versiez, appelez-nous&nbsp;: "
   "c'est un refoulement du réseau.",
 ],
 "danger": ("Ne versez jamais d'huile de vidange, de solvant ou de peinture dans un "
            "siphon de sol. C'est interdit, ces produits polluent le réseau, et ils "
            "collent aux parois en formant un bouchon que seul un curage retire."),
 "sections": [
  ("Ce qui bouche un siphon de sol",
   ["Un siphon de sol reçoit ce qui traîne par terre. Selon la pièce, les bouchons "
    "ne sont pas les mêmes&nbsp;:"],
   ["Garage&nbsp;: sable, terre, graviers rapportés par les roues, feuilles",
    "Buanderie&nbsp;: peluches et fibres du lave-linge, lessive en poudre, poils "
    "d'animaux",
    "Cave&nbsp;: dépôts accumulés pendant des années sans écoulement",
    "Terrasse ou cour&nbsp;: feuilles, mousse, aiguilles de pin, sable apporté par "
    "le vent"]),
  ("Pourquoi il sent mauvais même sans être bouché",
   ["Un siphon de sol contient une garde d'eau qui bloque les odeurs du réseau. Dans "
    "un garage ou une cave où l'on ne verse jamais d'eau, elle s'évapore en quelques "
    "semaines, et l'odeur d'égout remonte. Un demi-seau d'eau tous les mois suffit à "
    "l'éviter. Si l'odeur persiste malgré l'eau, la garde n'est plus étanche ou le "
    "siphon est cassé&nbsp;: il faut le remplacer."],
   None),
  ("Ce que nous faisons",
   ["Si le bouchon est dans le siphon, nous le nettoyons et vérifions son joint. "
    "S'il est plus loin, un furet ou un hydrocurage dégage la canalisation. Nous "
    "vérifions aussi où elle mène&nbsp;: un siphon de garage raccordé aux eaux "
    "usées ne se traite pas comme un siphon de terrasse raccordé aux eaux "
    "pluviales, qui peut refouler à chaque grosse pluie si le réseau est saturé. "
    "Dans ce cas, un clapet anti-retour peut être la vraie solution."],
   None),
 ],
 "villes_titre": "Les siphons de sol à Lorient, quartier par quartier",
 "villes_intro": ("Selon les quartiers, ce sont les garages, les buanderies ou les "
                  "cours qui nous appellent. Voici nos repères."),
 "villes": [
   ("Keryado", "Pavillons avec garage et buanderie au sous-sol. Les peluches de "
    "lave-linge y sont la première cause de bouchon."),
   ("Lanveur", "Maisons avec cour et garage. Sable et feuilles bouchent les "
    "siphons extérieurs après les coups de vent."),
   ("Merville", "Maisons anciennes rénovées, caves parfois humides. Les siphons de "
    "cave inutilisés y sentent mauvais faute d'eau."),
   ("Centre-ville", "Immeubles de la Reconstruction, caves et locaux communs. Un "
    "siphon de local commun relève du syndic ou du bailleur."),
   ("Kerentrech", "Maisons avec terrasse et jardin. Les grilles de terrasse "
    "débordent à chaque averse quand elles sont colmatées par les feuilles."),
 ],
 "faq": [
  ("Mon siphon de sol sent l'égout, que faire&nbsp;?",
   "Versez un seau d'eau&nbsp;: la garde d'eau s'est probablement évaporée. Si "
   "l'odeur revient vite, le siphon n'est plus étanche."),
  ("Faut-il un clapet anti-retour sur un siphon de sol&nbsp;?",
   "Si de l'eau remonte par le siphon lors des fortes pluies, oui, c'est souvent la "
   "meilleure protection."),
  ("Puis-je utiliser un nettoyeur haute pression&nbsp;?",
   "Pour rincer la grille, oui. Pour le tuyau, non&nbsp;: un nettoyeur de jardin "
   "pousse le bouchon plus loin au lieu de le retirer."),
  ("Combien de temps dure un débouchage de siphon de sol&nbsp;?",
   "Moins d'une heure si le bouchon est dans le siphon ou juste après."),
 ],
},

{
 "slug": "canalisation-cassee-affaissee-lorient",
 "court": "Canalisation cassée ou affaissée (Lorient)",
 "dept": "56", "act": "degorgement", "date": "2026-12-28", "ville": "Lorient",
 "titre": "Canalisation cassée ou affaissée à Lorient — Les Plombiers Bretons",
 "h1": "Canalisation cassée ou affaissée à Lorient&nbsp;: les signes, le diagnostic caméra et les solutions",
 "meta": "Bouchons à répétition, odeur d'égout dans le jardin, sol qui s'affaisse à Lorient : signes d'une canalisation cassée. Diagnostic et réparation. 02 20 06 00 75.",
 "mots_cles": ("canalisation cassée, canalisation affaissée, tuyau d'évacuation fissuré, "
               "canalisation enterrée cassée, chemisage canalisation, bouchons à "
               "répétition, canalisation cassée Lorient"),
 "chapo": ("Les bouchons reviennent tous les deux mois, une odeur d'égout flotte dans "
           "le jardin, ou un creux apparaît dans la pelouse au-dessus du tuyau. Ces "
           "signes, pris séparément, peuvent avoir d'autres causes. Ensemble, ils "
           "décrivent une canalisation enterrée cassée ou affaissée. Voici comment en "
           "être sûr, et ce que coûte vraiment la réparation."),
 "urgent": [
   "Si les WC ou les évacuations refoulent, limitez l'usage de l'eau dans toute la "
   "maison.",
   "Ne creusez pas vous-même au-dessus d'un affaissement&nbsp;: d'autres réseaux "
   "peuvent passer là.",
   "Balisez un éventuel trou ou creux dans le jardin pour éviter une chute.",
   "Notez depuis quand les symptômes durent et à quelle fréquence les bouchons "
   "reviennent.",
   "Appelez-nous pour un diagnostic caméra&nbsp;: c'est le seul moyen de voir la "
   "casse sans creuser.",
 ],
 "danger": ("Un affaissement de terrain au-dessus d'une canalisation peut cacher une "
            "cavité creusée par l'eau. Ne marchez pas dessus et n'y faites pas rouler "
            "de véhicule tant que la cause n'est pas connue."),
 "sections": [
  ("Les signes qui doivent alerter",
   ["Aucun de ces signes ne suffit seul, mais plusieurs ensemble justifient une "
    "inspection&nbsp;:"],
   ["Des bouchons qui reviennent malgré des débouchages répétés",
    "Une odeur d'égout dans le jardin ou au pied de la façade",
    "Un creux, un affaissement ou une zone de pelouse plus verte au-dessus du tuyau",
    "Un regard où l'eau stagne alors que le réseau public est dégagé",
    "Des rats ou des racines visibles dans un regard"]),
  ("Le diagnostic caméra",
   ["Une caméra descend dans la canalisation depuis un regard ou un siphon, et "
    "montre en direct l'état du tuyau&nbsp;: fissure, déboîtement d'un joint, "
    "écrasement, contre-pente ou racines. Elle donne aussi la distance du défaut "
    "depuis le point d'entrée, et un détecteur permet de le repérer depuis la "
    "surface. On sait ainsi exactement où creuser, et sur quelle longueur.",
    "À Lorient, entre les sols humides proches des estuaires du Scorff et du "
    "Blavet et les terrains remaniés de la Reconstruction, les mouvements de sol "
    "fatiguent les canalisations anciennes&nbsp;: les déboîtements de joints sont "
    "une cause fréquente."],
   None),
  ("Réparer&nbsp;: tranchée ou chemisage",
   ["Pour un défaut localisé et peu profond, la réparation par tranchée reste la "
    "plus simple&nbsp;: on ouvre au bon endroit, on remplace le tronçon, on referme. "
    "Pour une canalisation sous une dalle, une terrasse ou une allée, le chemisage "
    "évite de casser&nbsp;: une gaine imprégnée de résine est introduite dans le "
    "tuyau et durcie en place, formant un tuyau neuf à l'intérieur de l'ancien.",
    "Nous vous présentons le diagnostic avec les images, les solutions possibles et "
    "leur prix, avant toute décision. Si la canalisation est en partie publique, "
    "nous vous indiquons ce qui relève du service d'assainissement."],
   None),
 ],
 "villes_titre": "Les canalisations abîmées à Lorient, quartier par quartier",
 "villes_intro": ("L'âge du réseau et la nature du sol changent la façon dont les "
                  "canalisations vieillissent. Voici ce que nous constatons."),
 "villes": [
   ("Centre-ville", "Réseaux posés lors de la Reconstruction, sur des terrains "
    "remaniés. Les déboîtements de joints y sont les défauts les plus courants."),
   ("Merville", "Maisons plus anciennes, canalisations en grès ou en fonte. Le grès "
    "se fissure, et les racines s'y infiltrent."),
   ("Keryado", "Pavillons avec jardin, canalisations longues jusqu'à la rue. Les "
    "racines des haies sont souvent en cause."),
   ("Lanveur", "Maisons et collectifs. Nous y rencontrons des contre-pentes qui "
    "retiennent les dépôts et provoquent des bouchons à répétition."),
   ("Kerentrech", "Quartier ancien proche du Scorff, sols humides. Les "
    "affaissements de canalisations y sont plus fréquents qu'ailleurs."),
 ],
 "faq": [
  ("Comment savoir si ma canalisation est cassée sans creuser&nbsp;?",
   "Par une inspection caméra. Elle montre l'état du tuyau et localise le défaut "
   "au mètre près, sans travaux."),
  ("Le chemisage est-il aussi solide qu'un tuyau neuf&nbsp;?",
   "Il forme un tuyau continu et étanche à l'intérieur de l'ancien. Il convient à "
   "la plupart des défauts, sauf un tuyau complètement écrasé."),
  ("Qui paie si la casse est sous le trottoir&nbsp;?",
   "Le branchement sous le domaine public relève généralement du service "
   "d'assainissement. La partie dans votre terrain est à votre charge."),
  ("Mon assurance couvre-t-elle la réparation&nbsp;?",
   "Rarement la canalisation elle-même, plus souvent les dégâts qu'elle a causés. "
   "Vérifiez votre contrat avec notre rapport caméra."),
 ],
},

]
