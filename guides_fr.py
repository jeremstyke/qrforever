# Guides (articles) de QR Code Gratuit. Faits vérifiés le 8 déc 2026 sur les pages d'aide officielles citées.
# Champs : slug, date (AAAA-MM-JJ), nav (titre court), title, desc, h1, lead, body (HTML), faq [(q, r)]

GUIDES = [
dict(slug="qr-code-ne-marche-plus", date="2026-12-08", nav="QR code qui ne marche plus",
title="QR code qui ne marche plus : pourquoi il a expiré et que faire",
desc="Votre QR code ne fonctionne plus ou mène vers une page « code désactivé » ? Les causes (abonnement, essai gratuit terminé, lien mort) et les solutions, sans repayer.",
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
<p>Sur QR Code Gratuit, le générateur crée des QR codes statiques : votre lien est écrit dans le code lui-même. Il n'y a ni essai, ni abonnement, ni compte, et le code est créé dans votre navigateur. Couleurs, logo, légende et téléchargement en haute définition sont gratuits. Même si notre site disparaissait, ces QR codes continueraient de marcher.</p>
<p>Et si vous avez vraiment besoin de changer le lien après l'impression, notre <a href="/qr-code-dynamique/">QR code dynamique</a> est gratuit lui aussi : 10 codes par compte, des statistiques de scans, et nous ne coupons jamais un code pour vous faire payer.</p>""",
faq=[("Un QR code peut-il expirer tout seul ?","Non. Un QR code statique contient directement l'information et marche tant que le lien existe. Seuls les QR codes dynamiques, qui passent par le serveur d'un générateur, peuvent être coupés."),
("Je n'ai rien payé, pourquoi mon QR code est-il désactivé ?","Vous avez probablement créé un QR code dynamique pendant un essai gratuit. À la fin de l'essai, le générateur coupe la redirection tant que vous ne prenez pas d'abonnement."),
("Puis-je réparer un QR code déjà imprimé sans payer ?","Pas s'il est dynamique et désactivé : la redirection dépend du générateur. La solution gratuite est de créer un QR code statique et de le coller par-dessus l'ancien."),
("Comment savoir si mon QR code est statique ou dynamique ?","Scannez-le et regardez l'adresse affichée. Si c'est directement l'adresse de votre site, il est statique. Si c'est une adresse courte du générateur, il est dynamique.")]),

dict(slug="alternative-qr-code-generator", date="2026-12-08", nav="Alternative à QR Code Generator",
title="Alternative gratuite à QR Code Generator : des QR codes sans essai ni abonnement",
desc="QR Code Generator PRO désactive les QR codes dynamiques à la fin de l'essai de 14 jours. Comparatif honnête et alternative gratuite, sans compte, qui n'expire jamais.",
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
<h2>QR Code Gratuit : l'alternative sans abonnement</h2>
<table class="compare"><thead><tr><th></th><th>QR Code Gratuit</th><th>QR Code Generator PRO</th></tr></thead><tbody>
<tr><td>Prix</td><td>Gratuit, sans limite de durée</td><td>Essai de 14 jours, puis abonnement</td></tr>
<tr><td>Compte</td><td>Aucun pour le statique, gratuit pour le dynamique</td><td>Obligatoire</td></tr>
<tr><td>Type de QR code</td><td>Statique, et dynamique gratuit</td><td>Dynamique (et statique)</td></tr>
<tr><td>Après 14 jours</td><td>Le code marche toujours</td><td>Les codes dynamiques sont désactivés sans abonnement</td></tr>
<tr><td>Couleurs, logo, légende</td><td>Gratuits</td><td>Inclus dans l'essai</td></tr>
<tr><td>Changer le lien après impression</td><td>Oui, avec le QR code dynamique gratuit (compte, 10 codes)</td><td>Oui, avec un abonnement actif</td></tr>
<tr><td>Statistiques de scans</td><td>Oui, avec le QR code dynamique gratuit</td><td>Oui, avec un abonnement actif</td></tr></tbody></table>
<p>Avec notre générateur classique, votre lien est écrit directement dans le QR code. Il ne passe par aucun serveur, ni le nôtre ni un autre, donc personne ne peut le désactiver. Si vous avez besoin de changer la destination ou de compter les scans, notre <a href="/qr-code-dynamique/">QR code dynamique</a> est gratuit : 10 codes, 5 000 scans détaillés par mois, et le code continue de marcher au-delà. Le code est créé dans votre navigateur : vos liens, mots de passe Wi-Fi et logos ne sont envoyés nulle part.</p>
<p>Pour suivre les visites quand même, cochez l'option UTM : le QR code ajoute des étiquettes à votre lien, et les visites venues du code apparaissent dans Google Analytics, Shopify, Wix ou les statistiques de votre site.</p>
<h2>Vous avez déjà des QR codes désactivés ?</h2>
<p>Si vos codes imprimés renvoient vers une page « QR code désactivé », vous pouvez soit reprendre un abonnement pour les réactiver, soit créer un QR code statique et le coller par-dessus l'ancien sur une étiquette. Nous expliquons les deux options en détail dans notre guide <a href="../qr-code-ne-marche-plus/">QR code qui ne marche plus</a>.</p>
<h2>Les autres alternatives gratuites</h2>
<p>D'autres sites proposent des QR codes statiques gratuits, et certains outils comme Canva permettent aussi de créer un code statique. Avant d'en choisir un, vérifiez trois choses : que le code soit bien statique (l'adresse affichée au scan doit être la vôtre), que le téléchargement ne demande pas de compte, et que le logo ou les couleurs ne soient pas réservés à une offre payante.</p>""",
faq=[("QR Code Generator est-il gratuit ?","Il propose un essai gratuit de 14 jours. À la fin de l'essai, les QR codes dynamiques sont désactivés si vous ne prenez pas d'abonnement ; les QR codes statiques continuent de marcher."),
("Mon compte passe-t-il automatiquement en payant ?","Non, d'après l'aide officielle : l'essai s'arrête simplement si vous ne faites rien. En revanche, vos codes dynamiques cessent de marcher."),
("Existe-t-il un générateur de QR code vraiment gratuit ?","Oui. Un QR code statique ne coûte rien à créer ni à garder. Sur QR Code Gratuit, les QR codes statiques sont gratuits et sans compte, et les QR codes dynamiques sont gratuits aussi (10 par compte)."),
("Que perd-on avec un QR code statique ?","La possibilité de changer la destination après l'impression et le comptage des scans. Si vous en avez besoin, le QR code dynamique gratuit de QR Code Gratuit les offre sans abonnement.")]),
]
