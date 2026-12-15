# Guides (articles) de QR Code Panda. Faits vérifiés le 8 déc 2026 sur les pages d'aide officielles citées.
# Champs : slug, date (AAAA-MM-JJ), nav (titre court), title, desc, h1, lead, body (HTML), faq [(q, r)]

GUIDES = [
dict(slug="qr-code-ne-marche-plus", amz=("Pour coller un nouveau QR code sur vos supports", [("Papier autocollant imprimable A4", "Imprimez le nouveau code chez vous et collez-le par-dessus l'ancien.", "papier autocollant imprimable A4"), ("Étiquettes rondes autocollantes", "Un format propre pour recouvrir un code sur un menu ou un flyer.", "etiquettes rondes autocollantes imprimables"), ("Plastifieuse A4", "Pour protéger un code affiché en vitrine ou à l'extérieur.", "plastifieuse A4")]), og="Les causes, et comment le réparer sans repayer.", date="2026-12-08", nav="QR code qui ne marche plus",
title="QR code qui ne marche plus : pourquoi et que faire",
desc="Votre QR code ne marche plus ou affiche « code désactivé » ? Les causes (essai terminé, abonnement, lien mort) et les solutions, sans repayer.",
h1="Mon QR code ne marche plus : pourquoi, et comment réparer",
lead="Un QR code ne s'use pas. S'il s'arrête du jour au lendemain, c'est presque toujours que le site qui l'a créé l'a coupé, ou que le lien qu'il contient ne marche plus. Voici comment trouver la cause en deux minutes et quoi faire ensuite.",
body="""<h2>La cause la plus fréquente : un QR code « dynamique » coupé</h2>
<p>Beaucoup de générateurs en ligne ne mettent pas votre lien dans le QR code. Ils y mettent une adresse à eux, qui renvoie ensuite vers votre site. On appelle ça un QR code <b>dynamique</b>. C'est pratique pour changer la destination après l'impression, mais le code dépend entièrement de leur serveur.</p>
<p>Quand l'essai gratuit ou l'abonnement s'arrête, ils désactivent cette redirection. Le QR code imprimé sur vos menus, vos flyers ou votre vitrine mène alors vers une page du générateur au lieu de votre site. Chez QR Code Generator PRO par exemple, l'aide officielle explique qu'à la fin de l'essai de 14 jours, les QR codes dynamiques sont désactivés et renvoient vers une page de service à la place de la destination d'origine, alors que les QR codes statiques continuent de marcher.</p>
<p><b>Comment le reconnaître</b> : scannez le code et regardez l'adresse qui s'affiche avant d'ouvrir le lien. Si ce n'est pas l'adresse de votre site mais une adresse courte du générateur (souvent un nom de domaine que vous ne connaissez pas), c'est un QR code dynamique. Si la page dit que le code est inactif, désactivé ou qu'il faut passer à une offre payante, vous avez votre réponse.</p>
<h2>Les autres causes possibles</h2>
<ul><li><b>Le lien ne marche plus</b> : la page a été supprimée, le site a changé d'adresse, le nom de domaine n'a pas été renouvelé. Le QR code fonctionne, mais il mène vers une erreur. Ouvrez le lien sur un ordinateur pour vérifier.</li>
<li><b>Une faute de frappe</b> dans le lien au moment de la création. Un seul caractère faux suffit.</li>
<li><b>Le code est trop petit ou abîmé</b> : en dessous de 2 cm de côté, ou froissé, rayé, plastifié avec des reflets, beaucoup de téléphones n'arrivent plus à le lire.</li>
<li><b>Pas assez de contraste</b> : points clairs sur fond foncé, couleurs pâles, fond chargé. Les téléphones lisent mieux des points foncés sur un fond clair.</li>
<li><b>Un logo trop grand</b> au centre : il cache trop de points. Un bon générateur augmente automatiquement la correction d'erreurs quand on ajoute un logo, mais il y a une limite.</li>
<li><b>Le Wi-Fi a changé</b> : pour un QR code Wi-Fi, si le mot de passe ou le nom du réseau a changé, il faut en refaire un.</li></ul>
<h2>Que faire si votre QR code a été désactivé</h2>
<p>Vous avez trois options, de la plus rapide à la plus durable.</p>
<ul><li><b>Payer pour le réactiver.</b> C'est ce que propose le générateur. C'est la seule façon de faire remarcher les codes déjà imprimés, mais il faudra payer tant que vous voudrez qu'ils marchent. Lisez bien les conditions de résiliation avant de vous engager.</li>
<li><b>Créer un nouveau QR code statique et réimprimer.</b> Un QR code statique contient directement votre lien : il ne passe par aucun serveur, personne ne peut le couper, et il marche tant que votre lien existe. Pour des menus ou des cartes, c'est souvent le moins cher sur la durée.</li>
<li><b>Coller le nouveau code par-dessus l'ancien.</b> Imprimez le nouveau QR code sur des étiquettes autocollantes de la même taille et collez-les sur vos supports existants. Mettez votre adresse ou le nom de votre commerce en légende sous le code, pour que vos clients sachent qu'il est bien de vous.</li></ul>
<h2>Comment éviter que ça recommence</h2>
<p>Avant de créer un QR code, demandez-vous si vous aurez vraiment besoin de changer la destination après l'impression. Dans la grande majorité des cas (lien vers votre site, votre fiche Google, votre menu en ligne, votre Wi-Fi, votre carte de visite), la réponse est non, et un QR code statique suffit.</p>
<p>Astuce si vous voulez quand même pouvoir changer de destination : faites pointer le QR code vers une page de <b>votre</b> site, par exemple votresite.fr/menu, puis changez le contenu de cette page quand vous voulez. Le QR code ne change pas, et il ne dépend que de vous.</p>
<p>Enfin, testez toujours le code avec deux téléphones différents avant d'imprimer, et gardez le fichier d'origine (SVG ou PNG haute définition) pour pouvoir le réimprimer.</p>
<h2>Créer un QR code qui n'expire jamais</h2>
<p>Sur QR Code Panda, le générateur crée des QR codes statiques : votre lien est écrit dans le code lui-même. Il n'y a ni essai, ni abonnement, ni compte, et le code est créé dans votre navigateur. Couleurs, logo, légende et téléchargement en haute définition sont gratuits. Même si notre site disparaissait, ces QR codes continueraient de marcher.</p>
<p>Et si vous avez vraiment besoin de changer le lien après l'impression, notre <a href="/qr-code-dynamique/">QR code dynamique</a> est gratuit lui aussi : codes et scans illimités, et nous ne coupons jamais un code pour vous faire payer.</p>""",
faq=[("Un QR code peut-il expirer tout seul ?","Non. Un QR code statique contient directement l'information et marche tant que le lien existe. Seuls les QR codes dynamiques, qui passent par le serveur d'un générateur, peuvent être coupés."),
("Je n'ai rien payé, pourquoi mon QR code est-il désactivé ?","Vous avez probablement créé un QR code dynamique pendant un essai gratuit. À la fin de l'essai, le générateur coupe la redirection tant que vous ne prenez pas d'abonnement."),
("Puis-je réparer un QR code déjà imprimé sans payer ?","Pas s'il est dynamique et désactivé : la redirection dépend du générateur. La solution gratuite est de créer un QR code statique et de le coller par-dessus l'ancien."),
("Comment savoir si mon QR code est statique ou dynamique ?","Scannez-le et regardez l'adresse affichée. Si c'est directement l'adresse de votre site, il est statique. Si c'est une adresse courte du générateur, il est dynamique.")]),

dict(slug="alternative-qr-code-generator", og="Sans essai de 14 jours, sans abonnement, sans code coupé.", date="2026-12-08", nav="Alternative à QR Code Generator",
title="Alternative gratuite à QR Code Generator, sans abonnement",
desc="QR Code Generator PRO coupe les QR codes dynamiques après l'essai de 14 jours. Comparatif honnête et alternative gratuite qui n'expire jamais.",
h1="Alternative gratuite à QR Code Generator, sans essai de 14 jours",
lead="QR Code Generator (qr-code-generator.com) est l'un des sites les plus connus pour créer un QR code. Son modèle repose sur un essai gratuit puis un abonnement. Voici ce que ça implique concrètement, et quand une alternative gratuite suffit.",
body="""<h2>Comment marche QR Code Generator PRO</h2>
<p>QR Code Generator PRO propose un essai gratuit de 14 jours. Pendant l'essai, vous pouvez créer des QR codes <b>dynamiques</b> : le QR code contient une adresse du service, qui redirige ensuite vers votre lien. Vous pouvez changer la destination plus tard et voir le nombre de scans.</p>
<p>D'après l'aide officielle du service, voici ce qui se passe à la fin de l'essai :</p>
<ul><li>vous pouvez toujours vous connecter à votre compte ;</li>
<li>les QR codes dynamiques sont désactivés et renvoient vers une page de service au lieu de votre destination ;</li>
<li>les QR codes statiques de votre compte continuent de marcher.</li></ul>
<p>L'aide précise aussi que le compte ne passe pas automatiquement à une offre payante : si vous ne faites rien, l'essai s'arrête. Mais pour garder vos codes dynamiques actifs, il faut prendre un abonnement, et le payer tant que vous voulez qu'ils marchent.</p>
<p>Le piège n'est donc pas un prélèvement surprise, c'est le moment où on s'en rend compte : souvent après avoir imprimé des menus, des flyers ou des cartes de visite avec un code qui s'arrêtera deux semaines plus tard.</p>
<h2>Ce qu'apporte vraiment un QR code dynamique</h2>
<p>Les QR codes dynamiques ont de vrais avantages : changer la destination sans réimprimer, compter les scans, savoir d'où ils viennent. Pour une agence qui gère des campagnes ou une grande enseigne qui imprime des milliers d'affiches, ça peut valoir un abonnement.</p>
<p>Pour la plupart des usages courants, en revanche, on n'en a pas besoin :</p>
<ul><li>un lien vers votre site, votre page Instagram ou votre fiche d'avis Google ;</li>
<li>le Wi-Fi de votre commerce ou de votre location ;</li>
<li>une carte de visite (vCard) ;</li>
<li>un menu de restaurant hébergé sur votre site ;</li>
<li>un PDF, une adresse Google Maps, un numéro WhatsApp.</li></ul>
<p>Dans tous ces cas, la destination ne change pas, ou vous pouvez changer le contenu de la page elle-même sans toucher au QR code.</p>
<h2>QR Code Panda : l'alternative sans abonnement</h2>
<table class="compare"><thead><tr><th></th><th>QR Code Panda</th><th>QR Code Generator PRO</th></tr></thead><tbody>
<tr><td>Prix</td><td>Gratuit, sans limite de durée</td><td>Essai de 14 jours, puis abonnement</td></tr>
<tr><td>Compte</td><td>Aucun pour le statique, gratuit pour le dynamique</td><td>Obligatoire</td></tr>
<tr><td>Type de QR code</td><td>Statique, et dynamique gratuit</td><td>Dynamique (et statique)</td></tr>
<tr><td>Après 14 jours</td><td>Le code marche toujours</td><td>Les codes dynamiques sont désactivés sans abonnement</td></tr>
<tr><td>Couleurs, logo, légende</td><td>Gratuits</td><td>Inclus dans l'essai</td></tr>
<tr><td>Changer le lien après impression</td><td>Oui, avec le QR code dynamique gratuit (compte, codes illimités)</td><td>Oui, avec un abonnement actif</td></tr>
<tr><td>Statistiques de scans</td><td>Oui, avec le QR code dynamique gratuit</td><td>Oui, avec un abonnement actif</td></tr></tbody></table>
<p>Avec notre générateur classique, votre lien est écrit directement dans le QR code. Il ne passe par aucun serveur, ni le nôtre ni un autre, donc personne ne peut le désactiver. Si vous avez besoin de changer la destination ou de compter les scans, notre <a href="/qr-code-dynamique/">QR code dynamique</a> est gratuit : codes et scans illimités. Le code est créé dans votre navigateur : vos liens, mots de passe Wi-Fi et logos ne sont envoyés nulle part.</p>
<p>Pour suivre les visites quand même, cochez l'option UTM : le QR code ajoute des étiquettes à votre lien, et les visites venues du code apparaissent dans Google Analytics, Shopify, Wix ou les statistiques de votre site.</p>
<h2>Vous avez déjà des QR codes désactivés ?</h2>
<p>Si vos codes imprimés renvoient vers une page « QR code désactivé », vous pouvez soit reprendre un abonnement pour les réactiver, soit créer un QR code statique et le coller par-dessus l'ancien sur une étiquette. Nous expliquons les deux options en détail dans notre guide <a href="../qr-code-ne-marche-plus/">QR code qui ne marche plus</a>.</p>
<h2>Les autres alternatives gratuites</h2>
<p>D'autres sites proposent des QR codes statiques gratuits, et certains outils comme Canva permettent aussi de créer un code statique. Avant d'en choisir un, vérifiez trois choses : que le code soit bien statique (l'adresse affichée au scan doit être la vôtre), que le téléchargement ne demande pas de compte, et que le logo ou les couleurs ne soient pas réservés à une offre payante.</p>""",
faq=[("QR Code Generator est-il gratuit ?","Il propose un essai gratuit de 14 jours. À la fin de l'essai, les QR codes dynamiques sont désactivés si vous ne prenez pas d'abonnement ; les QR codes statiques continuent de marcher."),
("Mon compte passe-t-il automatiquement en payant ?","Non, d'après l'aide officielle : l'essai s'arrête simplement si vous ne faites rien. En revanche, vos codes dynamiques cessent de marcher."),
("Existe-t-il un générateur de QR code vraiment gratuit ?","Oui. Un QR code statique ne coûte rien à créer ni à garder. Sur QR Code Panda, les QR codes statiques sont gratuits et sans compte, et les QR codes dynamiques sont gratuits aussi, sans limite."),
("Que perd-on avec un QR code statique ?","La possibilité de changer la destination après l'impression et le comptage des scans. Si vous en avez besoin, le QR code dynamique gratuit de QR Code Panda les offre sans abonnement.")]),

dict(slug="comment-scanner-un-qr-code", og="Sur iPhone et Android, sans application.", date="2026-12-09", nav="Comment scanner un QR code",
title="Comment scanner un QR code avec son téléphone (iPhone et Android)",
desc="Scanner un QR code sans application : avec l'appareil photo de l'iPhone ou d'Android, le scanner rapide, Google Lens. Et que faire si ça ne marche pas.",
h1="Comment scanner un QR code avec son téléphone",
lead="Pas besoin de télécharger une application : sur un iPhone comme sur un téléphone Android récent, l'appareil photo lit les QR codes tout seul. Voici comment faire, les raccourcis utiles, et quoi vérifier quand le code ne se lit pas.",
body="""<h2>Sur iPhone : l'appareil photo suffit</h2>
<p>L'application Appareil photo de l'iPhone et de l'iPad reconnaît les QR codes automatiquement. D'après l'aide officielle d'Apple :</p>
<ul><li>ouvrez l'Appareil photo depuis l'écran d'accueil, l'écran verrouillé ou le centre de contrôle ;</li>
<li>tenez le téléphone pour que le QR code apparaisse dans le viseur, sans prendre de photo ;</li>
<li>touchez le lien qui s'affiche pour ouvrir le contenu.</li></ul>
<p>Apple propose aussi un <b>scanner de code</b> dédié, accessible depuis le centre de contrôle. S'il n'y est pas encore, ouvrez le centre de contrôle, touchez longuement le fond de l'écran, choisissez d'ajouter une commande, puis sélectionnez la commande de scan de code. Ce scanner est pratique quand l'appareil photo est réglé sur un autre mode, ou pour scanner d'une seule main.</p>
<p>Le QR code peut contenir autre chose qu'un lien : un réseau Wi-Fi, une carte de visite, un numéro de téléphone. Dans ce cas, l'iPhone propose l'action correspondante, par exemple rejoindre le réseau ou ajouter le contact.</p>
<h2>Sur Android : l'appareil photo, le raccourci ou Google Lens</h2>
<p>Sur la plupart des téléphones Android récents, l'appareil photo lit aussi les QR codes. Pointez-le vers le code, attendez une seconde, puis touchez la bulle ou le lien qui apparaît. Il n'est pas nécessaire de prendre une photo.</p>
<p>Sur les téléphones Pixel, l'aide officielle de Google précise deux choses utiles :</p>
<ul><li>dans les réglages de l'appareil photo, l'option de suggestions de scan doit être activée pour que les codes soient reconnus ;</li>
<li>un bouton de scan de QR code existe dans les réglages rapides : faites glisser l'écran vers le bas depuis le haut, puis touchez ce bouton.</li></ul>
<p>Sur les autres marques (Samsung, Xiaomi, Oppo...), les menus changent un peu, mais le principe est le même : l'appareil photo ou un raccourci dans les réglages rapides. Si rien ne s'affiche, utilisez <b>Google Lens</b>, disponible dans l'application Google : il reconnaît les QR codes en plus des objets et du texte.</p>
<h2>Scanner un QR code affiché sur votre propre écran</h2>
<p>Quand le QR code est dans un e-mail, sur une page web ou dans une capture d'écran, vous ne pouvez pas le filmer avec le téléphone qui l'affiche. Deux solutions :</p>
<ul><li>sur Android, Google explique qu'on peut utiliser <b>Entourer pour chercher</b> (Circle to Search) pour lire un code directement à l'écran, sur les téléphones compatibles ;</li>
<li>sur iPhone comme sur Android, ouvrez la capture d'écran dans Google Lens ou dans Photos : le code est souvent reconnu dans l'image.</li></ul>
<p>Sinon, le plus simple reste d'afficher le code sur un ordinateur et de le scanner avec le téléphone.</p>
<h2>Le QR code ne se lit pas : quoi vérifier</h2>
<ul><li><b>La distance</b> : reculez un peu. Le code entier doit tenir dans l'écran, avec un peu de marge autour.</li>
<li><b>La lumière et les reflets</b> : un code plastifié ou derrière une vitre renvoie souvent la lumière. Inclinez légèrement le téléphone.</li>
<li><b>La netteté</b> : touchez l'écran sur le code pour faire la mise au point, et nettoyez l'objectif.</li>
<li><b>Le code lui-même</b> : s'il est très petit, abîmé, ou en couleurs pâles sur fond foncé, certains téléphones n'y arrivent pas. Ce n'est pas votre téléphone qui est en cause.</li>
<li><b>Le lien derrière</b> : si le scan marche mais que la page affiche une erreur ou « code désactivé », le problème vient du lien ou du générateur. Voyez notre guide <a href="../qr-code-ne-marche-plus/">QR code qui ne marche plus</a>.</li></ul>
<h2>Avant d'ouvrir : regardez l'adresse</h2>
<p>Un QR code n'est qu'un lien caché dans une image. Avant de toucher le lien, lisez l'adresse qui s'affiche. Méfiez-vous des codes collés par-dessus un autre (parcmètres, bornes de recharge, affiches), des adresses qui ressemblent à un site connu avec une faute, et des pages qui demandent tout de suite un paiement ou vos identifiants. En cas de doute, notre outil <a href="/qr-code-arnaque/">Vérifier un QR code</a> montre où mène un code avant de l'ouvrir.</p>
<h2>Créer votre propre QR code</h2>
<p>Pour que vos clients scannent sans difficulté, gardez des points foncés sur un fond clair, une taille d'au moins 2 à 3 cm, et testez avec deux téléphones différents avant d'imprimer. Sur <a href="/">QR Code Panda</a>, vous créez un QR code statique gratuit, sans compte, avec vos couleurs, votre logo et une légende. Il n'expire jamais.</p>""",
faq=[("Faut-il une application pour scanner un QR code ?","Non, sur la plupart des téléphones récents. L'appareil photo de l'iPhone et celui des Android récents lisent les QR codes. Google Lens peut servir de solution de secours sur Android."),
("Faut-il prendre une photo du QR code ?","Non. Il suffit de cadrer le code dans le viseur : un lien ou une bulle apparaît, qu'on touche pour l'ouvrir."),
("Comment scanner un QR code reçu par e-mail sur le même téléphone ?","Faites une capture d'écran et ouvrez-la dans Google Lens, ou utilisez Entourer pour chercher sur un Android compatible."),
("Scanner un QR code est-il dangereux ?","Le scan lui-même non, mais le lien peut mener vers un faux site. Lisez toujours l'adresse affichée avant de l'ouvrir et ne donnez pas d'informations bancaires sur une page arrivée par un QR code douteux.")]),

dict(slug="plus-d-avis-google-qr-code", amz=("Pour afficher votre QR code d'avis", [("Chevalet en plexiglas A6", "Près de la caisse, là où le client attend.", "chevalet plexiglas A6"), ("Plaque avis Google avec puce NFC", "Le client approche son téléphone ou scanne le code.", "plaque avis google NFC"), ("Papier autocollant imprimable A4", "Pour l'ajouter sur les tickets, sacs ou factures.", "papier autocollant imprimable A4")]), og="Le lien officiel, où l'afficher, et les règles de Google.", date="2026-12-09", nav="Plus d'avis Google avec un QR code",
title="Avoir plus d'avis Google avec un QR code : la méthode et les règles",
desc="Comment obtenir le lien ou le QR code d'avis Google de votre fiche, où l'afficher, et ce que Google interdit (cadeaux contre avis, tri des clients).",
h1="Plus d'avis Google avec un QR code : la méthode et les règles à respecter",
lead="La plupart des clients contents ne laissent pas d'avis, simplement parce que personne ne leur demande et que chercher la fiche prend du temps. Un QR code qui mène directement à la fenêtre d'avis règle ce problème. Voici comment l'obtenir, où le mettre, et les règles de Google à ne pas franchir.",
body="""<h2>Pourquoi un QR code marche bien pour les avis</h2>
<p>Pour laisser un avis, un client doit trouver votre fiche sur Google, ouvrir l'onglet des avis, puis toucher le bouton pour écrire. Chaque étape en perd une partie. Un QR code ouvre directement la fenêtre d'avis : le client scanne, met ses étoiles, écrit deux lignes, c'est fini. Et il le fait au bon moment, quand l'expérience est encore fraîche.</p>
<h2>Étape 1 : récupérer le lien officiel de votre fiche</h2>
<p>Google fournit lui-même un lien et un QR code de demande d'avis. D'après l'aide officielle de Google Business Profile, la marche à suivre sur ordinateur est :</p>
<ul><li>ouvrez votre fiche d'établissement sur business.google.com ;</li>
<li>sélectionnez « Voir les avis », puis l'icône de partage à côté de « Recevoir plus d'avis » ;</li>
<li>copiez le lien avec « Copier », ou téléchargez le QR code par un clic droit puis « Enregistrer l'image sous ».</li></ul>
<p>Google précise que les QR codes d'avis ne peuvent être générés que depuis un navigateur sur ordinateur. Depuis un téléphone, vous pouvez en revanche envoyer la demande d'avis par e-mail, WhatsApp ou Facebook.</p>
<h2>Étape 2 : faire un QR code à votre image</h2>
<p>Le QR code fourni par Google est basique, en noir et blanc, sans légende. Si vous voulez un code aux couleurs de votre commerce, avec votre logo au centre et une phrase claire en dessous, copiez le lien d'avis et collez-le dans notre <a href="/qr-code-avis-google/">générateur de QR code avis Google</a>. Le code est statique : il contient directement le lien de Google et n'expire jamais.</p>
<p>Ajoutez toujours une légende courte, par exemple « Votre avis nous aide, merci ! ». Un QR code seul, sans explication, est beaucoup moins scanné.</p>
<h2>Étape 3 : l'afficher au bon endroit</h2>
<p>Google recommande lui-même plusieurs emplacements : sur vos reçus, dans vos e-mails de remerciement, à la fin d'une conversation avec un client, et imprimé en magasin. Concrètement :</p>
<ul><li><b>près de la caisse</b> ou du terminal de paiement, sur un petit chevalet ;</li>
<li><b>sur les tables</b> d'un restaurant ou d'un café, à côté du menu ;</li>
<li><b>sur le ticket</b> ou la facture ;</li>
<li><b>dans le sac</b> ou le colis, sur une petite carte de remerciement ;</li>
<li><b>sur la carte de visite</b> d'un artisan, à laisser après l'intervention.</li></ul>
<p>Le plus efficace reste de le dire à voix haute : « Si vous êtes content, un petit avis nous aiderait beaucoup, le QR code est là. » Une demande en personne fait toute la différence.</p>
<h2>Ce que Google interdit</h2>
<p>Les règles de Google Maps sur le contenu sont strictes, et une fiche peut être sanctionnée. D'après la politique officielle, un commerçant ne doit pas :</p>
<ul><li><b>offrir une contrepartie</b> contre un avis : argent, réduction, produit ou service gratuit. C'est aussi interdit pour faire modifier ou retirer un avis négatif ;</li>
<li><b>décourager les avis négatifs</b>, ou ne demander des avis qu'aux clients dont on pense qu'ils seront positifs ;</li>
<li><b>publier ou faire publier de faux avis</b>, y compris par des proches ou des employés en conflit d'intérêts.</li></ul>
<p>En pratique : pas de « un café offert contre un avis 5 étoiles », pas de tirage au sort réservé à ceux qui laissent un avis, et pas de QR code montré seulement aux clients souriants. Google indique d'ailleurs qu'on peut lui signaler les commerces qui offrent des avantages contre des avis, y compris par des affiches ou des QR codes. Demandez à tout le monde, sans rien promettre, et acceptez les avis moyens : un mélange d'avis positifs et négatifs paraît plus crédible.</p>
<h2>Répondre aux avis</h2>
<p>Un QR code apporte des avis, vos réponses donnent envie aux suivants. Remerciez pour les avis positifs en quelques mots personnalisés. Pour un avis négatif, restez calme, reconnaissez le problème s'il est réel et proposez une solution. Les futurs clients lisent surtout la façon dont vous répondez.</p>""",
faq=[("Où trouver le lien pour demander un avis Google ?","Dans votre fiche sur business.google.com : « Voir les avis », puis l'icône de partage à côté de « Recevoir plus d'avis ». Vous pouvez copier le lien ou télécharger le QR code."),
("Peut-on offrir une réduction contre un avis Google ?","Non. Google interdit toute contrepartie (argent, réduction, produit ou service gratuit) en échange d'un avis, et les avis obtenus ainsi peuvent être supprimés."),
("Le QR code d'avis peut-il expirer ?","Un QR code statique qui contient le lien officiel de Google ne s'arrête pas. Il marche tant que votre fiche existe."),
("Peut-on demander des avis seulement aux clients satisfaits ?","Non. Google interdit de solliciter sélectivement les avis positifs. Proposez le QR code à tous vos clients.")]),
dict(slug="qr-code-canva", og="Statique ou dynamique, expiration, logo Canva : ce qu'il faut savoir.", date="2026-12-10", nav="QR code Canva",
title="QR code Canva : est-ce qu'il expire, et comment bien le faire",
desc="Les deux sortes de QR codes Canva, statique et dynamique, le logo Canva, la date d'expiration, et une alternative gratuite qui ne s'arrête jamais.",
h1="QR code Canva : expiration, logo et la bonne méthode",
lead="Vous préparez une affiche ou un flyer sur Canva et vous voulez y mettre un QR code ? Bonne nouvelle : un QR code Canva n'expire pas tout seul. Mais Canva propose deux sortes de QR codes qui ne marchent pas du tout pareil, et le choix compte dès que vous imprimez.",
body="""<h2>Les deux QR codes de Canva</h2>
<p>Canva propose aujourd'hui deux outils. Le <b>QR code statique</b> contient directement votre lien : il est fixe, on ne peut plus le modifier une fois créé, et il n'affiche pas de logo Canva. Le <b>QR code dynamique</b> passe par un lien de Canva qui redirige vers votre adresse : vous pouvez changer la destination plus tard, et le changement s'applique à tous vos designs qui contiennent ce code.</p>
<p>Point important : on ne peut pas transformer un code statique en code dynamique, ni l'inverse. Si vous vous trompez de type, il faut en créer un nouveau, et réimprimer si le premier est déjà sur papier.</p>
<h2>Est-ce qu'un QR code Canva expire ?</h2>
<p>Non, pas de lui-même. Un code statique contient votre lien dans son dessin : il marche aussi longtemps que la page de destination existe, Canva n'intervient plus après sa création.</p>
<p>Pour un code dynamique, Canva indique qu'il n'expire pas tant que vous ne lui fixez pas de date d'expiration. Cette option existe sur les offres Canva Business, Enterprise et pour les associations : après la date choisie, les personnes qui scannent sont envoyées vers une adresse de votre choix, ou vers une page d'erreur de Canva si vous n'en avez pas indiqué.</p>
<p>La vraie différence, c'est la dépendance. Un code dynamique a besoin du service de Canva pour rediriger chaque scan. Si le code est supprimé de votre compte, les affiches déjà imprimées ne mènent plus nulle part. Canva précise d'ailleurs qu'un code dynamique supprimé ne peut être restauré que si vous contactez le support dans les 60 jours, et seulement pour les codes créés depuis le 1er octobre 2026.</p>
<h2>Le logo Canva au milieu du code</h2>
<p>Sur les comptes Canva gratuits, Pro, Éducation et associations, les QR codes dynamiques portent par défaut un logo Canva. Pour le retirer ou mettre le vôtre à la place, il faut une offre Canva Business ou Enterprise. Les codes statiques, eux, n'ont pas ce logo.</p>
<p>Si vous voulez votre propre logo au centre sans payer d'abonnement, le plus simple est de créer le code ailleurs, puis de l'importer dans Canva comme une image. Voyez notre page <a href="/qr-code-avec-logo/">QR code avec logo</a> : couleurs, formes et logo au centre, gratuitement.</p>
<h2>Les statistiques de scans</h2>
<p>Canva affiche le nombre de scans de ses codes dynamiques, mais cette fonction « Insights » est réservée aux offres Business, Enterprise et associations. Les comptes gratuits et Pro voient une invitation à passer à l'offre supérieure.</p>
<p>Si vous voulez savoir combien de personnes scannent votre affiche sans payer d'offre professionnelle, il existe d'autres solutions. Sur ce site, les <a href="/qr-code-dynamique/">QR codes dynamiques</a> sont gratuits avec un compte gratuit : vous changez le lien quand vous voulez et vous voyez les scans.</p>
<h2>Faire un QR code dans Canva, pas à pas</h2>
<ul><li>Ouvrez votre design et allez dans les applications, puis cherchez l'outil QR code.</li>
<li>Choisissez entre statique et dynamique : statique si le lien ne changera jamais (votre site, une page Instagram), dynamique si vous voulez pouvoir le modifier après l'impression.</li>
<li>Collez votre lien complet, puis réglez le style : motif, coins, couleurs.</li>
<li>Ajoutez le code à votre design, puis testez-le avec votre téléphone avant de télécharger ou d'imprimer.</li></ul>
<p>Attention, Canva rappelle que changer l'apparence d'un code déjà imprimé oblige à réimprimer : décidez du style avant de lancer l'impression.</p>
<h2>L'autre méthode : créer le code ici, l'importer dans Canva</h2>
<p>Beaucoup de gens font leur visuel sur Canva et le QR code sur un générateur à part. Les avantages : vous choisissez vos couleurs, la forme des points et votre logo au centre, sans logo Canva, et vous téléchargez le code en PNG ou en SVG.</p>
<ul><li>Créez votre code sur notre <a href="/">générateur gratuit</a> et réglez couleurs, formes et logo.</li>
<li>Téléchargez-le en PNG haute définition, ou en SVG pour une impression nette à toutes les tailles.</li>
<li>Dans Canva, importez le fichier dans vos éléments et placez-le sur votre design.</li>
<li>Laissez une marge blanche autour du code, et ne le recadrez pas.</li></ul>
<p>Le code créé ici est statique : il contient votre lien, ne passe par aucun serveur et ne s'arrête jamais. Si vous préférez pouvoir changer le lien plus tard, prenez un QR code dynamique avec un compte gratuit.</p>
<h2>Les erreurs à éviter sur un design Canva</h2>
<ul><li><b>Des couleurs trop claires</b> : un code pastel sur fond coloré se lit mal. Gardez des points foncés sur un fond clair.</li>
<li><b>Un code trop petit</b> : sur un flyer, visez au moins 2 à 3 cm de côté ; sur une affiche lue de loin, beaucoup plus.</li>
<li><b>Un élément du design posé dessus</b> : un texte, une forme ou une ombre qui chevauche le code peut le rendre illisible.</li>
<li><b>Un code jamais testé</b> : scannez-le sur l'écran, puis sur une épreuve imprimée, avec deux téléphones différents.</li>
<li><b>Un dynamique supprimé par erreur</b> : si vous faites le ménage dans votre compte, vérifiez qu'aucun support imprimé n'utilise le code.</li></ul>
<p>Si un ancien code ne répond plus, notre guide <a href="/guides/qr-code-ne-marche-plus/">QR code qui ne marche plus</a> explique comment trouver la cause et le remplacer.</p>""",
faq=[("Un QR code Canva expire-t-il ?","Non, pas tout seul. Un code statique marche tant que la page de destination existe. Un code dynamique n'expire que si vous lui fixez une date d'expiration, une option des offres Business et Enterprise."),
("Comment enlever le logo Canva du QR code ?","Sur les comptes gratuits et Pro, les codes dynamiques ont un logo Canva par défaut. Pour le retirer, il faut une offre Business ou Enterprise, ou bien créer un code statique, ou un code ailleurs à importer dans Canva."),
("Peut-on modifier le lien d'un QR code Canva ?","Oui pour un code dynamique, et la modification s'applique partout où il est utilisé. Non pour un code statique, qu'il faut remplacer."),
("Peut-on mettre un QR code fait ailleurs dans Canva ?","Oui. Téléchargez-le en PNG ou en SVG, puis importez-le dans vos éléments Canva comme n'importe quelle image.")]),
dict(slug="alternative-qr-code-monkey", og="Mêmes codes gratuits, en français, avec un dynamique offert.", date="2026-12-11", nav="Alternative à QR Code Monkey",
amz=("Pour imprimer et afficher votre QR code", [("Chevalets de table en plexiglas A6", "Pour poser le code sur un comptoir ou une table, la feuille se change en quelques secondes.", "chevalet plexiglas A6"), ("Papier autocollant imprimable A4", "Imprimez le code chez vous et collez-le sur une vitrine, un colis ou une porte.", "papier autocollant imprimable A4")]),
title="Alternative à QR Code Monkey : gratuite, en français, modifiable",
desc="QR Code Monkey est gratuit mais ses codes ne se modifient pas. Ce qu'il fait bien, ses limites, et une alternative française avec QR code dynamique gratuit.",
h1="Alternative à QR Code Monkey : ce qui change vraiment",
lead="QR Code Monkey (qrcode-monkey.com) est l'un des générateurs de QR codes les plus utilisés au monde, et il le mérite : ses codes sont gratuits et ne s'arrêtent pas. Voici ce qu'il fait bien, ce qu'il ne fait pas, et dans quels cas une alternative vous rendra plus service.",
body="""<h2>Ce que QR Code Monkey fait bien</h2>
<p>Commençons par être honnêtes : QR Code Monkey n'est pas un piège. D'après sa propre page, les QR codes créés fonctionnent indéfiniment et le nombre de scans n'est pas limité. Vous pouvez les utiliser librement, y compris pour une entreprise, sur un menu, une affiche ou un emballage.</p>
<p>Il propose aussi de vraies options de personnalisation :</p>
<ul><li>la forme des points et des trois coins du code ;</li>
<li>des couleurs, avec un dégradé possible ;</li>
<li>un logo au centre, à importer en PNG, JPG, GIF ou SVG, jusqu'à 2 Mo ;</li>
<li>le téléchargement en PNG, SVG, PDF ou EPS, utile pour un imprimeur.</li></ul>
<p>Si vous cherchez simplement un QR code fixe vers votre site, il fait le travail.</p>
<h2>Ses limites, d'après sa propre page</h2>
<p><b>Les codes ne se modifient pas.</b> La page le dit clairement : les QR codes créés sont statiques, on ne peut pas les changer ensuite. Si l'adresse de votre site change, si votre menu passe sur une autre page ou si vous vous trompez d'un caractère, il faut créer un nouveau code et réimprimer.</p>
<p><b>Pas de statistiques.</b> Un code statique ne passe par aucun serveur : personne ne peut compter les scans, ni vous ni le site qui l'a créé.</p>
<p><b>Le modifiable est payant, ailleurs.</b> Pour changer la destination ou compter les scans, QR Code Monkey renvoie vers un autre produit, QR Code Generator PRO, qui fonctionne avec un essai puis un abonnement. Nous avons détaillé ce modèle dans notre guide sur <a href="/guides/alternative-qr-code-generator/">l'alternative à QR Code Generator</a>.</p>
<p><b>De la publicité sur la page.</b> Au moment où nous l'avons consultée, la page affichait des bannières pour d'autres services de QR codes et de liens courts. Rien de grave, mais il faut savoir sur quoi on clique.</p>
<p><b>Certaines options ne vont pas partout.</b> La page précise que le logo et les personnalisations ne sont disponibles qu'en PNG et en SVG, et que les dégradés ne passent pas en PDF ni en EPS.</p>
<h2>Attention aux sites qui lui ressemblent</h2>
<p>Un nom aussi connu attire les copies. Quand vous cherchez « QR Code Monkey » sur Google, vérifiez l'adresse : le site officiel est qrcode-monkey.com, avec un tiret. Un site au nom proche peut très bien créer des codes qui passent par son serveur, comme beaucoup de générateurs à essai gratuit, et qui s'arrêtent si vous ne payez pas. Un bon réflexe : après avoir téléchargé un code, scannez-le et regardez l'adresse qui s'affiche. Si ce n'est pas votre lien mais celui d'un autre site, le code dépend de ce site. Notre guide <a href="/guides/qr-code-ne-marche-plus/">QR code qui ne marche plus</a> explique comment s'en sortir si c'est déjà imprimé.</p>
<h2>QR Code Panda : ce qui change</h2>
<table class="compare"><thead><tr><th></th><th>QR Code Panda</th><th>QR Code Monkey</th></tr></thead><tbody>
<tr><td>Prix du QR code fixe</td><td>Gratuit</td><td>Gratuit</td></tr>
<tr><td>Durée de vie, scans</td><td>Illimités</td><td>Illimités</td></tr>
<tr><td>Inscription</td><td>Aucune pour le code fixe</td><td>Aucune</td></tr>
<tr><td>Langue</td><td>Français</td><td>Plusieurs langues, dont le français</td></tr>
<tr><td>Couleurs, formes, logo</td><td>Oui, gratuits</td><td>Oui, gratuits</td></tr>
<tr><td>Légende sous le code</td><td>Oui</td><td>Non précisé</td></tr>
<tr><td>Formats</td><td>PNG haute définition et SVG</td><td>PNG, SVG, PDF, EPS</td></tr>
<tr><td>QR code modifiable et statistiques</td><td>Gratuit, avec un compte</td><td>Produit séparé payant</td></tr>
<tr><td>Raccourcis par usage</td><td>Wi-Fi, Instagram, WhatsApp, avis Google, menu...</td><td>Types de contenu à choisir</td></tr>
</tbody></table>
<p>La différence principale est là : sur QR Code Panda, le <a href="/qr-code-dynamique/">QR code dynamique</a> est gratuit lui aussi. Vous changez le lien quand vous voulez, sans réimprimer, et vous voyez combien de fois le code a été scanné. Il suffit de créer un compte gratuit avec votre e-mail.</p>
<p>Autre détail pratique : quand vous collez un lien Instagram, Facebook ou WhatsApp, le générateur reconnaît la plateforme et propose ses couleurs et une légende adaptée. Et votre code est fabriqué directement dans votre navigateur : pour un code fixe, rien ne part sur nos serveurs.</p>
<p>Soyons justes sur un point : si votre imprimeur exige un fichier PDF ou EPS, QR Code Monkey le fournit directement. Chez nous, le SVG fait le même travail pour la plupart des imprimeurs et des logiciels comme Canva, mais vérifiez avec le vôtre.</p>
<h2>Lequel choisir ?</h2>
<ul><li><b>Vous voulez un code fixe vers un lien qui ne bougera jamais</b> : les deux conviennent. Prenez celui dont l'interface vous parle.</li>
<li><b>Votre lien risque de changer</b> (menu, promotion, page d'événement) : prenez un code modifiable. Sur QR Code Panda, il est gratuit.</li>
<li><b>Vous voulez savoir si votre affiche ou vos flyers fonctionnent</b> : il vous faut des statistiques, donc un code dynamique.</li>
<li><b>Votre imprimeur demande de l'EPS</b> : QR Code Monkey le propose directement.</li></ul>
<h2>Créer votre QR code maintenant</h2>
<p>Collez votre lien dans <a href="/">le générateur de QR Code Panda</a> : le code apparaît tout de suite. Choisissez vos couleurs, ajoutez votre logo avec notre page <a href="/qr-code-avec-logo/">QR code avec logo</a> si besoin, puis téléchargez-le. Avant d'imprimer, testez-le toujours avec l'appareil photo de deux téléphones différents.</p>""",
faq=[("QR Code Monkey est-il vraiment gratuit ?","Oui. Sa page indique que les codes sont gratuits, utilisables aussi pour une entreprise, sans limite de durée ni de scans. Ce sont des codes statiques, qu'on ne peut pas modifier après coup."),
("Les QR codes de QR Code Monkey expirent-ils ?","Non, d'après le site : les codes fonctionnent indéfiniment. Méfiez-vous en revanche des sites au nom proche, qui peuvent créer des codes qui s'arrêtent après un essai."),
("Peut-on modifier un QR code créé sur QR Code Monkey ?","Non, il est statique. Pour changer la destination, il faut un code dynamique. QR Code Monkey renvoie vers un produit payant ; sur QR Code Panda, le code dynamique est gratuit avec un compte."),
("Quelle est la meilleure alternative française à QR Code Monkey ?","QR Code Panda propose les mêmes codes fixes gratuits et personnalisables, en français, avec en plus un QR code modifiable et des statistiques gratuits.")]),
dict(slug="taille-qr-code", og="Carte, flyer, affiche : la bonne taille et la bonne marge.", date="2026-12-12", nav="Taille d'un QR code imprimé",
amz=("Pour imprimer votre QR code", [("Papier autocollant imprimable A4", "Imprimez le code à la taille voulue et collez-le sur une vitrine, une boîte ou une porte.", "papier autocollant imprimable A4"), ("Chevalets de table en plexiglas A6", "Un QR code de 4 à 5 cm y tient avec sa légende, lisible depuis une chaise.", "chevalet plexiglas A6")]),
title="Quelle taille pour un QR code imprimé ? Carte, flyer, affiche",
desc="La taille minimale d'un QR code, la règle de la distance de lecture, la marge blanche et la résolution du fichier. Des chiffres simples pour chaque support.",
h1="Quelle taille pour un QR code imprimé ?",
lead="Réponse courte : comptez au moins 2 cm de côté pour un code lu de près, et environ un dixième de la distance à laquelle les gens se tiendront. Mais la bonne taille dépend aussi de ce que contient le code, de la marge blanche autour et de la qualité du fichier. Voici comment ne pas vous tromper avant d'imprimer.",
body="""<h2>La règle simple : un dixième de la distance</h2>
<p>La règle la plus utilisée par les imprimeurs et les graphistes est facile à retenir : le côté du QR code doit faire environ <b>un dixième de la distance de lecture</b>. Ce n'est pas une norme officielle, c'est une règle pratique, mais elle marche bien pour un lien court.</p>
<ul><li>Lu en main, à 20 ou 30 cm (carte, étiquette, ticket) : <b>2 à 3 cm</b>.</li>
<li>Sur une table ou un comptoir, à 40 ou 50 cm : <b>4 à 5 cm</b>.</li>
<li>Sur une affiche lue à 1 m : <b>10 cm</b>.</li>
<li>Sur une vitrine ou un panneau lu à 2 m : <b>20 cm</b>.</li>
<li>Sur une grande bâche lue à 5 m : <b>50 cm</b>.</li></ul>
<p>Si vous hésitez entre deux tailles, prenez la plus grande. Un code trop gros ne gêne personne, un code trop petit oblige les gens à s'approcher, et beaucoup ne le feront pas.</p>
<h2>Les tailles conseillées par support</h2>
<ul><li><b>Carte de visite</b> : 2 à 2,5 cm. C'est le minimum, réservez-le à un lien court ou à une fiche contact simple. Notre page <a href="/qr-code-carte-de-visite/">QR code carte de visite</a> explique quoi mettre dedans.</li>
<li><b>Flyer A5 ou A6</b> : 3 à 4 cm, dans un coin bien dégagé.</li>
<li><b>Menu ou chevalet de table</b> : 4 à 5 cm. Le client est assis, le téléphone est à bout de bras. Voyez aussi notre page <a href="/qr-code-menu-restaurant/">QR code menu restaurant</a>.</li>
<li><b>Affiche A3 ou A2</b> : 10 à 15 cm si elle est lue à un ou deux mètres.</li>
<li><b>Étiquette de produit ou de colis</b> : 2 cm au moins, sur une surface plate.</li></ul>
<p>À titre de comparaison, Pinterest conseille dans son aide d'imprimer ses propres codes à au moins 3,5 cm environ, sur une surface plane. La surface compte autant que la taille : un code sur une bouteille ou un gobelet est déformé par la courbe et doit être plus grand.</p>
<h2>Pourquoi le contenu change la taille</h2>
<p>Un QR code est une grille de petits carrés appelés <b>modules</b>. D'après les standards de Denso Wave, l'inventeur du QR code, cette grille va de 21 sur 21 modules (version 1) à 177 sur 177 modules (version 40), avec 4 modules de plus par côté à chaque version. Plus vous mettez de texte dans le code, plus la grille est fine.</p>
<p>Quelques exemples avec le niveau de correction standard :</p>
<ul><li>un lien court comme une page d'accueil : environ <b>25 modules</b> de côté ;</li>
<li>un lien plus long ou un code Wi-Fi : environ <b>29 modules</b> ;</li>
<li>une fiche contact complète (nom, société, téléphone, e-mail, site, adresse) : environ <b>61 modules</b>.</li></ul>
<p>Sur un code de 2 cm, chaque module fait donc 0,8 mm avec un lien court, mais seulement 0,33 mm avec la fiche contact complète. Le premier se lit sans effort, le second demande un bon appareil, une bonne lumière et une main qui ne tremble pas.</p>
<p>Si votre code doit rester petit, raccourcissez ce qu'il contient : un lien court plutôt qu'une adresse avec de longs paramètres, une fiche contact réduite à l'essentiel. Un <a href="/qr-code-dynamique/">QR code dynamique</a> aide aussi : il contient seulement une adresse courte, quelle que soit la longueur de la page de destination. Un logo au centre, enfin, fait passer le code en correction d'erreur élevée, ce qui ajoute des modules : gardez un peu de marge sur la taille.</p>
<h2>La marge blanche autour du code</h2>
<p>Un téléphone repère le QR code grâce au contraste entre le code et ce qui l'entoure. La norme du QR code demande une <b>zone blanche de 4 modules</b> de chaque côté, qu'on appelle zone de silence. Avec un lien court de 25 modules imprimé à 2 cm, cela fait un peu plus de 3 mm de blanc tout autour.</p>
<p>Le fichier téléchargé sur notre générateur contient déjà une petite marge. Gardez quand même de l'espace libre en plus quand vous le placez : pas de texte, de bordure, de trait de coupe ou de photo collés au code. C'est l'une des premières causes de codes qui ne se lisent pas, comme nous l'expliquons dans le guide <a href="/guides/qr-code-ne-marche-plus/">QR code qui ne marche plus</a>.</p>
<h2>La qualité du fichier</h2>
<p>La taille sur le papier ne sert à rien si l'image est floue. Le PNG de notre générateur fait 1 024 pixels de côté : à 300 points par pouce, la résolution habituelle des imprimeurs, il s'imprime net jusqu'à environ 8,5 cm. Au-delà, téléchargez le <b>SVG</b>. C'est un fichier vectoriel : il reste parfaitement net à n'importe quelle taille, de la carte de visite à la bâche.</p>
<p>Évitez trois erreurs courantes :</p>
<ul><li>agrandir une capture d'écran ou un petit PNG, qui donne des bords flous ;</li>
<li>déformer le code en largeur ou en hauteur, il doit rester parfaitement carré ;</li>
<li>imprimer avec l'option « Ajuster à la page », qui change la taille prévue. Choisissez l'échelle 100 %.</li></ul>
<h2>Testez avant d'imprimer en série</h2>
<p>Imprimez une seule feuille, à la taille réelle, et scannez-la avec deux ou trois téléphones différents, dont un ancien. Faites le test à la vraie distance de lecture, dans la vraie lumière : une vitrine en plein soleil ou un bar un peu sombre ne donnent pas le même résultat qu'un bureau. Si un téléphone hésite, agrandissez le code ou raccourcissez son contenu. Une feuille de test coûte bien moins cher qu'un lot de flyers à refaire.</p>
<h2>Créer votre QR code à la bonne taille</h2>
<p>Collez votre lien dans le <a href="/">générateur de QR Code Panda</a>, ajoutez une légende si vous voulez, puis téléchargez le PNG pour un petit format ou le SVG pour tout le reste. Le code est gratuit, sans inscription, sans limite de scans et sans date d'expiration.</p>""",
faq=[("Quelle est la taille minimale d'un QR code ?","En pratique, 2 cm de côté pour un lien court lu de près, sans compter la marge blanche. En dessous, beaucoup de téléphones peinent, surtout si le code contient beaucoup de texte."),
("Quelle taille pour un QR code sur une affiche ?","Environ un dixième de la distance de lecture : 10 cm pour une affiche lue à 1 m, 20 cm à 2 m. Prenez plus grand en cas de doute."),
("PNG ou SVG pour imprimer un QR code ?","Le PNG de 1 024 pixels suffit jusqu'à environ 8,5 cm. Pour plus grand, ou pour un imprimeur, prenez le SVG, qui reste net à toutes les tailles."),
("Pourquoi mon QR code imprimé ne se scanne pas ?","Le plus souvent : code trop petit pour son contenu, marge blanche trop étroite, image floue ou contraste trop faible. Imprimez une feuille de test et scannez-la à la vraie distance.")]),
dict(slug="qr-code-cv", date="2026-12-14", nav="QR code sur un CV",
og="Vers votre LinkedIn ou votre portfolio, au bon endroit.",
title="Mettre un QR code sur un CV : vers quoi, où et à quelle taille",
desc="Un QR code sur votre CV vers LinkedIn, un portfolio ou une vidéo : bonne idée ou pas, où le placer, quelle taille et les erreurs qui font perdre un recruteur.",
h1="Mettre un QR code sur son CV : le guide",
lead="Un QR code sur un CV permet au recruteur d'ouvrir votre profil LinkedIn, votre portfolio ou une vidéo de présentation en une seconde, depuis la version papier. Mais il ne remplace rien : il complète un CV déjà clair. Voici quand il est utile, vers quoi le faire pointer, où le placer et comment éviter les erreurs.",
body="""<h2>Est-ce une bonne idée ?</h2>
<p>Oui, à une condition : que le code mène vers quelque chose qui ajoute une information au CV. Un recruteur qui lit votre CV imprimé, en entretien ou sur un salon, ne peut pas cliquer sur un lien. Le QR code comble ce manque : il scanne, et il voit tout de suite vos réalisations, votre profil complet ou votre travail.</p>
<p>En revanche, un QR code qui renvoie vers une page vide, un profil pas à jour ou un site lent fait plutôt mauvaise impression. Et il ne doit jamais contenir une information indispensable que le CV n'aurait pas : votre téléphone, votre e-mail et vos expériences principales restent écrits en clair sur la page.</p>
<h2>Vers quoi le faire pointer</h2>
<ul><li><b>Votre profil LinkedIn</b> : c'est le choix le plus courant. Il montre vos recommandations, votre parcours détaillé et votre réseau.</li>
<li><b>Un portfolio</b> : indispensable pour les métiers créatifs (graphisme, photo, architecture, développement web). Le recruteur voit vos réalisations au lieu de les imaginer.</li>
<li><b>Une vidéo de présentation</b> : une minute où vous vous présentez peut faire la différence pour un poste en contact avec le public. Hébergez-la sur une plateforme fiable et vérifiez qu'elle est bien visible par quelqu'un qui n'est pas connecté.</li>
<li><b>Un document en ligne</b> : un dossier de réalisations, des attestations ou un mémoire, partagé en lecture seule. Notre page <a href="/qr-code-pdf/">QR code PDF</a> explique comment s'y prendre.</li></ul>
<p>Un seul code suffit. Deux ou trois codes sur la même page encombrent le CV et le recruteur ne saura pas lequel scanner.</p>
<h2>Trouver le lien de votre profil LinkedIn</h2>
<p>D'après l'aide officielle de LinkedIn, votre adresse publique se trouve sur votre profil : cliquez sur <b>Vous</b> en haut de la page d'accueil, puis sur <b>Voir le profil</b>, et ouvrez <b>Modifier le profil public et l'URL</b> dans la colonne de droite. LinkedIn permet aussi de personnaliser cette adresse, du type linkedin.com/in/prenom-nom, dans la limite des noms encore libres. Une adresse propre rassure et se lit facilement si vous l'écrivez aussi en toutes lettres sous le code.</p>
<p>Vérifiez enfin ce que voit une personne qui n'est pas connectée : ouvrez le lien dans une fenêtre de navigation privée. Si la moitié de votre profil est masquée, réglez la visibilité de votre profil public avant d'imprimer.</p>
<h2>Où le placer sur le CV</h2>
<ul><li><b>Dans l'en-tête</b>, à côté de vos coordonnées : c'est là que le recruteur cherche vos liens. C'est l'emplacement le plus naturel.</li>
<li><b>Dans la colonne latérale</b>, si votre modèle en a une, sous le bloc contact.</li>
<li><b>En bas de page</b>, seulement si le code renvoie vers un complément (portfolio, vidéo) et que vous l'annoncez dans le texte.</li></ul>
<p>Ajoutez toujours une petite légende à côté : « Mon profil LinkedIn », « Voir mon portfolio » ou « Ma présentation en vidéo ». Un QR code sans explication laisse le recruteur deviner, et beaucoup ne prendront pas le risque de scanner un code inconnu.</p>
<h2>Quelle taille ?</h2>
<p>Sur un CV lu de près, à 20 ou 30 cm, un code d'environ <b>2 à 2,5 cm</b> de côté suffit, à condition que le lien soit court et que la marge blanche autour soit respectée. En dessous de 2 cm, certains téléphones ont du mal. Notre guide <a href="/guides/taille-qr-code/">quelle taille pour un QR code imprimé</a> détaille les règles.</p>
<p>Gardez un code noir sur fond blanc, ou une couleur foncée sur fond clair. Un code pâle ou posé sur un aplat de couleur risque de ne pas se lire, surtout après une photocopie.</p>
<h2>Les erreurs à éviter</h2>
<ul><li><b>Ne pas tester</b> : scannez le code sur le CV imprimé, avec deux téléphones différents, avant de l'envoyer.</li>
<li><b>Un lien qui change</b> : si vous modifiez l'adresse de votre profil ou de votre portfolio après l'envoi du CV, le code ne mène plus nulle part. Pour pouvoir changer la destination plus tard, utilisez un <a href="/qr-code-dynamique/">QR code dynamique</a>.</li>
<li><b>Oublier la version écrite</b> : dans un CV envoyé en PDF, le recruteur ne scannera pas son propre écran. Écrivez aussi le lien en toutes lettres, ou rendez-le cliquable.</li>
<li><b>Un code trop grand</b> : il prend la place de vos expériences. Le code est un complément, pas une décoration.</li></ul>
<h2>Faire votre CV et votre QR code</h2>
<p>Pas encore de CV propre ? Le site <a href="https://cvlibre.com/?src=qrcodegratuit">CVLibre</a> permet d'en faire un gratuitement, sans inscription, avec un export PDF sans filigrane. Ensuite, collez le lien de votre profil ou de votre portfolio dans le <a href="/">générateur de QR Code Panda</a>, ajoutez une légende, puis téléchargez le code en PNG ou en SVG pour l'insérer dans votre CV. Il est gratuit, sans inscription, sans limite de scans et sans date d'expiration.</p>""",
faq=[("Faut-il mettre un QR code sur son CV ?","C'est utile s'il mène vers un complément réel : profil LinkedIn, portfolio ou vidéo de présentation. Il ne remplace pas les coordonnées et les expériences écrites sur le CV."),
("Où placer le QR code sur un CV ?","Le plus souvent dans l'en-tête, à côté des coordonnées, ou dans la colonne latérale sous le bloc contact. Ajoutez une courte légende qui dit où il mène."),
("Quelle taille pour un QR code sur un CV ?","Environ 2 à 2,5 cm de côté pour un lien court, avec une marge blanche autour. En dessous de 2 cm, certains téléphones ont du mal à le lire."),
("Le QR code suffit-il dans un CV envoyé en PDF ?","Non. Le recruteur lit souvent le PDF sur son écran : écrivez aussi le lien en toutes lettres ou rendez-le cliquable.")]),
dict(slug="couleurs-qr-code", date="2026-12-15", nav="Couleurs d'un QR code",
og="Contraste, fond foncé, couleurs à éviter.",
title="Couleurs d'un QR code : le contraste qui marche, celles à éviter",
desc="Un QR code peut être en couleur, mais pas n'importe comment. Contraste, points foncés sur fond clair, rouge et orange, fond foncé : ce qui marche vraiment.",
h1="Couleurs d'un QR code : ce qui marche, ce qu'il faut éviter",
lead="Un QR code n'est pas obligé d'être noir et blanc. Vous pouvez le mettre aux couleurs de votre commerce ou de votre événement. Mais une mauvaise association de couleurs suffit pour qu'une partie des téléphones ne le lise plus. Voici les règles simples à suivre.",
body="""<h2>Ce que le téléphone cherche vraiment</h2>
<p>Un lecteur de QR code ne voit pas vraiment les couleurs. Il cherche une différence nette entre des carrés <b>foncés</b> et des carrés <b>clairs</b>. Plus cette différence est forte, plus le code se lit vite, de loin, sous une mauvaise lumière ou sur un écran qui brille.</p>
<p>C'est pour ça que le noir sur blanc reste la référence : c'est le contraste le plus fort possible. GS1, l'organisme qui gère les codes-barres des produits, le rappelle dans ses conseils sur les QR codes : des couleurs foncées sur un fond clair, et un contraste élevé avant tout.</p>
<p>Bonne nouvelle : la couleur elle-même compte beaucoup moins que le contraste. Un bleu marine, un vert sapin ou un bordeaux sur un fond blanc se lisent presque aussi bien qu'un noir.</p>
<h2>La règle d'or : points foncés sur fond clair</h2>
<ul><li><b>Les points</b> (les petits carrés et les trois grands coins) doivent être <b>foncés</b>.</li>
<li><b>Le fond</b> doit être <b>clair</b> : blanc, crème, gris très clair, pastel très léger.</li>
<li><b>La marge</b> autour du code doit avoir la même couleur claire que le fond. Si vous posez le code sur une photo ou un fond chargé, gardez un cadre clair autour.</li></ul>
<p>Pour vérifier d'un coup d'œil : plissez les yeux devant votre code. S'il ressemble encore à un damier bien net de foncé et de clair, c'est bon signe. S'il devient une tache uniforme, le contraste est trop faible.</p>
<h2>Les couleurs à éviter pour les points</h2>
<ul><li><b>Le rouge et l'orange</b> : GS1 déconseille ces couleurs pour les éléments foncés, car beaucoup de lecteurs professionnels éclairent le code avec une lumière rouge. Sous cette lumière, un rouge ressemble au blanc et les points disparaissent.</li>
<li><b>Les couleurs claires</b> : jaune, rose pâle, bleu ciel, gris clair. Sur un fond blanc, elles n'offrent presque aucun contraste.</li>
<li><b>Deux couleurs vives de même force</b> : un vert sur un rouge, un bleu sur un violet. Elles se distinguent à l'œil, mais une fois converties en gris par l'appareil photo, elles se ressemblent trop.</li>
<li><b>Les dégradés trop forts</b> : si un coin du code devient clair, cette partie ne se lit plus. Un léger dégradé entre deux couleurs foncées passe très bien.</li></ul>
<h2>Et un QR code clair sur fond foncé ?</h2>
<p>C'est ce qu'on appelle un code <b>inversé</b> : des points blancs sur un fond noir ou bleu nuit. C'est tentant sur une affiche sombre ou une carte de visite noire. Le souci, c'est qu'il ne se lit pas partout. GS1 le déconseille, en expliquant que les lecteurs traditionnels, comme ceux des caisses de magasin, ne savent souvent pas lire un code inversé.</p>
<p>Certaines applis récentes de téléphone y arrivent, mais pas toutes, et vous ne savez pas quel téléphone aura votre public. Notre conseil : sur un support foncé, posez plutôt le code normal (foncé sur clair) dans un carré blanc ou clair. C'est plus sûr, et un carré blanc bien placé fait aussi un joli effet.</p>
<h2>Couleurs de marque : comment les utiliser sans risque</h2>
<ul><li><b>Prenez la version la plus foncée</b> de votre couleur de marque pour les points. Gardez la version claire pour le fond ou le cadre autour du code.</li>
<li><b>Colorez les trois coins</b> d'une autre teinte foncée si vous voulez un effet plus original : c'est souvent là que la couleur se remarque le plus.</li>
<li><b>Ajoutez votre logo</b> au centre plutôt que de pousser les couleurs trop loin. Voyez notre page <a href="/qr-code-avec-logo/">QR code avec logo</a>.</li>
<li><b>Pensez à l'impression</b> : une couleur un peu foncée à l'écran peut sortir plus claire sur du papier recyclé ou une imprimante de bureau. Imprimez une épreuve avant de lancer tout un tirage.</li></ul>
<h2>Testez avant d'imprimer</h2>
<p>Un code coloré se teste toujours, comme le conseille GS1. Scannez-le avec au moins deux téléphones différents, dont un ancien si possible, à la distance où les gens le verront. Testez aussi sous la lumière du lieu : une vitrine en plein soleil ou une salle éclairée en jaune ne donnent pas le même résultat.</p>
<p>Si un téléphone hésite, foncez les points ou éclaircissez le fond avant de changer quoi que ce soit d'autre. La taille compte aussi beaucoup : notre guide <a href="/guides/taille-qr-code/">quelle taille pour un QR code imprimé</a> donne les chiffres par support.</p>
<h2>Créer un QR code en couleur sur QR Code Panda</h2>
<p>Dans le <a href="/">générateur</a>, ouvrez la partie Couleurs. Vous pouvez choisir une couleur pour les points, une autre pour les trois coins, et une pour le fond, ou partir d'une des couleurs rapides proposées. Le générateur vous prévient tout seul si le contraste devient trop faible ou si les points sont plus clairs que le fond. Le code est gratuit, sans inscription, et il ne s'arrête jamais.</p>""",
faq=[("Un QR code peut-il être en couleur ?","Oui. La couleur compte moins que le contraste : des points foncés sur un fond clair se lisent très bien, qu'ils soient noirs, bleu marine ou vert foncé."),
("Pourquoi éviter le rouge pour un QR code ?","Beaucoup de lecteurs professionnels utilisent une lumière rouge. Sous cette lumière, des points rouges ou orange ressemblent au fond et le code ne se lit plus."),
("Peut-on faire un QR code blanc sur fond noir ?","C'est possible, mais déconseillé : tous les lecteurs ne savent pas lire un code inversé. Sur un fond foncé, posez plutôt un code foncé dans un carré clair."),
("Comment savoir si mon QR code a assez de contraste ?","Scannez-le avec deux téléphones différents, à la bonne distance et sous la lumière du lieu. Sur QR Code Panda, le générateur vous prévient aussi quand le contraste est trop faible.")]),

]
