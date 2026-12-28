# Page outil : générer des QR codes en masse (9 déc 2026). Tout gratuit, tout dans le navigateur.

PAGES_M = [

dict(slug="qr-code-en-masse", outil="masse", type="url", cap="", nav="QR codes en masse",
title="Générer des QR codes en masse gratuitement (Excel, CSV, ZIP, PDF)",
desc="Créez des centaines de QR codes d'un coup à partir d'une liste ou d'un fichier Excel ou CSV. Téléchargement en ZIP ou planche PDF à imprimer. Gratuit, sans inscription.",
h1="Générer des QR codes en masse, gratuitement",
lead="Collez une liste ou importez un fichier Excel ou CSV : chaque ligne devient un QR code. Récupérez-les tous dans un ZIP, ou sur des planches PDF prêtes à imprimer et à découper. Gratuit, sans compte, et vos données ne quittent pas votre appareil.",
body="""<h2>À quoi sert la génération en masse</h2>
<p>Créer un QR code à la main, c'est rapide. En créer cinquante ou trois cents, un par un, c'est une après-midi perdue et un risque d'erreur à chaque copier-coller. La génération en masse règle ce problème : vous donnez une liste de contenus, et l'outil fabrique tous les QR codes d'un coup, avec le même style et des noms de fichiers clairs.</p>
<p>C'est utile dans beaucoup de situations du quotidien et du travail :</p>
<ul><li><b>Restaurants et bars</b> : un QR code par table, qui ouvre le menu avec le numéro de la table dans le lien, pour savoir d'où vient la commande.</li>
<li><b>Événements</b> : un code par invité, par atelier ou par stand, imprimé sur les badges ou les plans.</li>
<li><b>Commerces et stocks</b> : un code par produit ou par emplacement, qui renvoie vers la fiche produit ou un formulaire de suivi.</li>
<li><b>Écoles, associations et clubs</b> : un code par élève, par adhérent ou par fiche d'activité.</li>
<li><b>Immobilier</b> : un code par annonce, à coller sur les vitrines ou les panneaux.</li></ul>

<h2>Comment ça marche, étape par étape</h2>
<p><b>1. Donnez vos contenus.</b> Deux possibilités. Soit vous collez une liste dans la zone de texte, une ligne par QR code. Soit vous importez un fichier Excel (.xlsx, .xls), OpenOffice (.ods) ou CSV, et vous choisissez la colonne qui contient les liens ou les textes.</p>
<p><b>2. Ajoutez un nom si vous voulez.</b> Dans la liste collée, écrivez le nom, un point-virgule, puis le contenu : <code>Table 4;https://monresto.fr/menu?table=4</code>. Dans un fichier, choisissez simplement la colonne des noms. Le nom sert à nommer chaque fichier et peut être écrit sous le QR code.</p>
<p><b>3. Choisissez le style.</b> Couleur des points, couleur du fond, forme (carrée, arrondie ou en points) et texte sous le code : rien, le nom ou le contenu. Le même style s'applique à tous les codes, ce qui donne un ensemble cohérent.</p>
<p><b>4. Téléchargez.</b> Le bouton ZIP vous donne un fichier par QR code, en PNG (jusqu'à 2048 pixels, pour l'impression) ou en SVG (vectoriel, net à toutes les tailles). Le bouton PDF crée des planches A4 avec 6, 12 ou 20 codes par page, et des traits de coupe en pointillés si vous le souhaitez.</p>

<h2>Préparer un bon fichier Excel ou CSV</h2>
<p>Le plus simple est une colonne par information, avec une ligne de titres en haut : par exemple <i>Nom</i> dans la colonne A et <i>Lien</i> dans la colonne B. Cochez « La première ligne contient des titres » pour qu'elle ne devienne pas un QR code. Seule la première feuille du classeur est lue.</p>
<p>Vérifiez quelques points avant d'importer :</p>
<ul><li>Écrivez les liens en entier, avec <code>https://</code> au début : certains téléphones n'ouvrent pas un lien incomplet.</li>
<li>Supprimez les lignes vides et les doublons, sinon vous aurez des codes en trop.</li>
<li>Gardez des contenus courts. Plus un contenu est long, plus le QR code est dense, et plus il faut l'imprimer grand pour qu'il se scanne bien.</li></ul>
<p>Un export CSV depuis Google Sheets, Numbers ou un logiciel de caisse fonctionne aussi. L'outil accepte jusqu'à 1 000 lignes à la fois : au-delà, découpez votre fichier en plusieurs parties.</p>

<h2>Vos données restent chez vous</h2>
<p>Tout se passe dans votre navigateur. Votre liste et votre fichier ne sont jamais envoyés sur nos serveurs : les QR codes sont dessinés sur votre ordinateur ou votre téléphone, puis rangés dans le ZIP ou le PDF. Vous pouvez donc traiter sans crainte une liste de clients, d'élèves ou de codes internes.</p>
<p>Les QR codes créés ici sont des QR codes classiques : leur contenu est écrit dans le dessin. Ils marchent pour toujours, sans abonnement, mais on ne peut plus changer leur destination après l'impression. Si vous voulez pouvoir modifier un lien plus tard et compter les scans, utilisez plutôt un <a href="/qr-code-dynamique/">QR code dynamique</a>.</p>

<h2>Bien imprimer ses QR codes</h2>
<p>Pour un scan sans souci, un QR code imprimé doit mesurer au moins 2 cm de côté, et davantage s'il sera lu de loin : une bonne règle est de compter environ un dixième de la distance de lecture. Les planches à 20 codes par page conviennent aux étiquettes et aux petits supports, celles à 6 codes aux affiches de table et aux badges.</p>
<p>Gardez un bon contraste, des points foncés sur un fond clair, et testez toujours deux ou trois codes avec votre téléphone avant de lancer une grosse impression. Pour l'impression d'étiquettes, réglez l'imprimante sur « taille réelle » et non « ajuster à la page », pour que les traits de coupe tombent au bon endroit.</p>""",
faq=[("La génération en masse est-elle vraiment gratuite ?","Oui, entièrement : pas de compte, pas de filigrane, pas de limite d'utilisation. Seule une limite de 1 000 lignes par lot évite de bloquer votre navigateur."),
("Quels fichiers puis-je importer ?","Les fichiers Excel (.xlsx et .xls), OpenOffice ou LibreOffice (.ods) et CSV. Seule la première feuille est lue. Vous pouvez aussi coller directement une liste, une ligne par QR code."),
("Mes données sont-elles envoyées quelque part ?","Non. Le fichier est lu et les QR codes sont créés dans votre navigateur. Rien n'est envoyé ni enregistré sur nos serveurs."),
("Comment nommer chaque fichier ?","Ajoutez un nom avant le contenu, séparé par un point-virgule, ou choisissez une colonne de noms dans votre fichier. Sans nom, les fichiers sont numérotés dans l'ordre de la liste."),
("Puis-je mettre un logo sur les QR codes en masse ?","Pas pour l'instant : la génération en masse crée des codes avec vos couleurs et votre forme, sans logo. Pour un QR code avec logo, utilisez le générateur de la page d'accueil."),
("Puis-je modifier les liens après l'impression ?","Non, ce sont des QR codes classiques. Pour un lien modifiable avec statistiques, créez des QR codes dynamiques depuis votre espace gratuit.")]),

]
