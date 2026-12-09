# Pages par usage (8 déc 2026). Chaque page : l'outil réglé pour l'usage + un texte utile + une FAQ.
# Champs : slug, type (onglet ouvert), cap (légende proposée), title, desc, h1, lead, nav (nom court), body (HTML), faq [(q, r)]

PAGES = [
dict(slug="qr-code-wifi", type="wifi", cap="Wi-Fi gratuit", nav="QR code Wi-Fi",
title="QR code Wi-Fi gratuit : partager son Wi-Fi sans mot de passe",
desc="Créez un QR code Wi-Fi gratuit : vos invités scannent et se connectent sans taper le mot de passe. Sans inscription, il marche à vie.",
h1="QR code Wi-Fi : vos invités se connectent en un scan",
lead="Entrez le nom de votre réseau et son mot de passe : vos invités, clients ou locataires scannent le code avec l'appareil photo et se connectent, sans rien taper.",
body="""<h2>Comment marche un QR code Wi-Fi</h2>
<p>Le QR code contient le nom du réseau (SSID), le type de sécurité et le mot de passe dans un format que les téléphones reconnaissent. Sur un iPhone récent comme sur Android, il suffit d'ouvrir l'appareil photo, de viser le code et d'appuyer sur la notification « Rejoindre le réseau ». Personne n'a besoin de lire ni de taper le mot de passe.</p>
<p>Le code est créé dans votre navigateur : votre mot de passe Wi-Fi n'est envoyé nulle part, ni à nous ni à un autre site.</p>
<h2>Où l'utiliser</h2>
<ul><li><b>À la maison</b> : sur le frigo ou dans l'entrée, pour les amis et la famille.</li>
<li><b>Gîte, chambre d'hôtes, location saisonnière</b> : dans le livret d'accueil, pour éviter les messages « c'est quoi le code Wi-Fi ? ».</li>
<li><b>Café, restaurant, salon d'attente</b> : sur les tables ou au comptoir, avec une légende « Wi-Fi gratuit ».</li>
<li><b>Bureau ou salle de réunion</b> : pour le réseau invités.</li></ul>
<h2>Bon à savoir</h2>
<p>Si vous changez le mot de passe de votre box, il faut créer un nouveau QR code : l'ancien contiendra toujours l'ancien mot de passe. Choisissez « WPA / WPA2 / WPA3 » pour la quasi-totalité des box actuelles. Pour un réseau ouvert sans mot de passe, choisissez « Aucune ». Si votre réseau est masqué, cochez « Réseau masqué ».</p>
<p>Pour un lieu ouvert au public, préférez un réseau invités séparé de votre réseau principal : c'est plus sûr, et la plupart des box permettent d'en créer un.</p>
[[AMZ:wifi]]""",
faq=[("Le QR code Wi-Fi marche-t-il sur iPhone ?","Oui. L'appareil photo de l'iPhone reconnaît les QR codes Wi-Fi et propose de rejoindre le réseau. Sur Android, l'appareil photo ou Google Lens font de même."),
("Mon mot de passe est-il envoyé quelque part ?","Non. Le code est calculé dans votre navigateur, rien n'est transmis à un serveur."),
("Le QR code Wi-Fi expire-t-il ?","Non. Il marche tant que le nom du réseau et le mot de passe ne changent pas.")]),

dict(slug="qr-code-menu-restaurant", type="url", cap="Notre menu", nav="QR code menu restaurant",
title="QR code menu restaurant gratuit pour vos tables",
desc="Créez gratuitement le QR code de votre menu de restaurant, à vos couleurs et avec votre logo. Sans abonnement, il ne s'arrête jamais.",
h1="QR code pour le menu de votre restaurant",
lead="Mettez votre carte en ligne (site, PDF ou page Google), collez le lien ici et imprimez le QR code sur vos tables, votre vitrine ou vos sets de table.",
body="""<h2>En 3 étapes</h2>
<ol><li><b>Mettez votre menu en ligne.</b> Une page de votre site, un PDF partagé (Google Drive, Dropbox) ou votre fiche Google avec la carte.</li>
<li><b>Collez le lien</b> dans l'outil ci-dessus, ajoutez votre logo et vos couleurs, et la légende « Notre menu ».</li>
<li><b>Téléchargez en SVG</b> pour l'imprimeur, ou en PNG pour vos documents, et testez le code avec plusieurs téléphones avant d'imprimer.</li></ol>
<h2>Astuce : un lien qui ne change jamais</h2>
<p>Notre QR code est statique : il contient directement le lien et ne passe par aucun serveur, donc il ne s'arrête jamais, même sans abonnement. La contrepartie : on ne peut pas modifier le lien après impression. La solution simple est de pointer vers une adresse qui reste la même (par exemple « votresite.fr/menu ») et de changer le contenu de cette page quand votre carte évolue. Avec un PDF sur Google Drive, remplacez le fichier par une nouvelle version au lieu d'en créer un nouveau, pour garder le même lien.</p>
<h2>Conseils d'impression</h2>
<ul><li>Au moins 2,5 cm de large sur une table, plus sur une vitrine lue de loin.</li>
<li>Points foncés sur fond clair, avec une marge blanche autour du code.</li>
<li>Évitez le papier très brillant sous une lumière forte : les reflets gênent le scan.</li>
<li>Gardez un menu papier pour les clients qui n'ont pas de téléphone.</li></ul>
[[AMZ:menu]]""",
faq=[("Faut-il payer un abonnement pour un QR code menu ?","Non. Ici le code est gratuit et ne s'arrête jamais. Méfiez-vous des sites qui offrent un essai : leur code cesse souvent de marcher à la fin de la période gratuite."),
("Puis-je changer mon menu sans réimprimer ?","Oui, si le QR code pointe vers une page ou un fichier dont vous changez le contenu sans changer l'adresse."),
("Quel format pour l'imprimeur ?","Le SVG : il reste net à n'importe quelle taille.")]),

dict(slug="qr-code-avis-google", type="url", cap="Votre avis compte", nav="QR code avis Google",
title="QR code avis Google gratuit : récoltez plus d'avis",
desc="Créez un QR code qui ouvre directement la page pour laisser un avis Google sur votre commerce. Gratuit, sans inscription, il marche à vie.",
h1="QR code pour récolter des avis Google",
lead="Récupérez le lien « Demander des avis » de votre fiche Google, collez-le ici et affichez le code en caisse, sur vos factures ou vos cartes de visite.",
body="""<h2>Trouver le lien de votre fiche Google</h2>
<p>Connectez-vous au compte Google qui gère votre établissement, puis cherchez le nom de votre commerce sur Google ou ouvrez Google Business Profile. Dans les outils de votre fiche, choisissez <b>« Demander des avis »</b> : Google vous donne un lien court à partager. C'est ce lien qu'il faut coller dans l'outil ci-dessus.</p>
<h2>Où placer le QR code</h2>
<ul><li>Sur un petit chevalet en caisse ou sur le comptoir.</li>
<li>Au dos des tickets, factures ou cartes de fidélité.</li>
<li>Dans les colis, sur une carte de remerciement.</li>
<li>Sur la porte ou la vitrine, côté intérieur, pour les clients qui sortent.</li></ul>
<h2>Ce qui marche (et ce qu'il faut éviter)</h2>
<p>Demandez simplement, au bon moment : quand le client vient de vous remercier. Une légende courte aide, comme « Votre avis compte ». En revanche, les règles de Google interdisent d'offrir une récompense en échange d'un avis ou de ne solliciter que les clients satisfaits : restez sur une demande ouverte à tous.</p>
[[AMZ:avis]]""",
faq=[("Le QR code avis Google est-il gratuit ?","Oui, ici il est gratuit et sans limite de durée. Google ne fait pas payer non plus le lien pour demander des avis."),
("Le client doit-il avoir un compte Google ?","Oui, Google demande d'être connecté pour publier un avis."),
("Et si mon lien change ?","Le lien « Demander des avis » de votre fiche reste en principe le même. S'il changeait, il suffirait de créer un nouveau code.")]),

dict(slug="qr-code-carte-de-visite", type="vcard", cap="Mes coordonnées", nav="QR code carte de visite",
title="QR code carte de visite gratuit (vCard)",
desc="Créez un QR code vCard gratuit : on scanne et vos nom, téléphone, e-mail et site s'ajoutent aux contacts. Sans inscription, à vie.",
h1="QR code carte de visite : vos coordonnées en un scan",
lead="Remplissez vos nom, entreprise, téléphone, e-mail et site : la personne qui scanne peut ajouter votre fiche à ses contacts en un appui.",
body="""<h2>Comment ça marche</h2>
<p>Le QR code contient une fiche contact au format vCard, reconnue par l'iPhone et Android. Au scan, le téléphone propose de créer le contact avec tous les champs déjà remplis : plus besoin de recopier un numéro à la main.</p>
<h2>Où le mettre</h2>
<ul><li>Au dos de votre carte de visite papier.</li>
<li>Sur votre badge de salon, votre stand ou votre kakémono.</li>
<li>En bas d'une plaquette, d'un devis ou d'une signature imprimée.</li>
<li>Sur l'écran de votre téléphone, à montrer en rendez-vous.</li></ul>
<h2>Conseils</h2>
<p>Restez sur l'essentiel : plus il y a d'informations, plus le code est dense et plus il doit être imprimé grand. Sur une carte de visite standard, un code de 2 cm suffit si vous gardez nom, téléphone, e-mail et site. Écrivez le numéro au format international (+33 6...) pour qu'il marche aussi pour vos contacts à l'étranger.</p>
<p>Si vous changez de numéro ou d'e-mail, il faudra un nouveau code : les informations sont dans le code lui-même. C'est aussi ce qui garantit qu'il marche sans dépendre d'aucun site.</p>
[[AMZ:carte]]""",
faq=[("Le QR code vCard marche-t-il sur iPhone et Android ?","Oui, les deux reconnaissent les fiches vCard et proposent d'ajouter le contact."),
("Mes coordonnées sont-elles enregistrées sur votre site ?","Non, tout est calculé dans votre navigateur."),
("Quelle taille sur une carte de visite ?","Environ 2 cm de côté avec les champs essentiels. Testez toujours avant d'imprimer.")]),

dict(slug="qr-code-gratuit-sans-inscription", type="url", cap="", nav="QR code sans inscription",
title="QR code gratuit sans inscription et sans limite",
desc="Créez un QR code 100 % gratuit, sans inscription, sans abonnement et sans date d'expiration. Logo, couleurs, PNG et SVG offerts.",
h1="QR code gratuit, sans inscription, sans limite de temps",
lead="Pas de compte, pas d'e-mail, pas de carte bancaire : vous créez votre QR code, vous le téléchargez, il est à vous et il marche pour toujours.",
body="""<h2>Pourquoi tant de QR codes « gratuits » s'arrêtent</h2>
<p>Beaucoup de sites créent par défaut un QR code « dynamique » : le code renvoie d'abord vers leur serveur, qui redirige ensuite vers votre lien. Cela leur permet de couper le code quand l'essai gratuit se termine, souvent après 14 jours, pour vous pousser vers un abonnement. Les menus, flyers et cartes déjà imprimés ne marchent plus.</p>
<p>Ici, le code est <b>statique</b> : votre lien est écrit dans le code lui-même. Il ne passe par aucun serveur, pas même le nôtre, et ne peut donc pas être coupé.</p>
<h2>Ce qui est gratuit ici</h2>
<ul><li>Tous les types : lien, texte, Wi-Fi, contact, e-mail, SMS, téléphone.</li>
<li>Toute la personnalisation : couleurs, dégradé, formes, logo, légende.</li>
<li>Les téléchargements en PNG haute définition et en SVG pour l'impression.</li>
<li>Un usage commercial, sans mention obligatoire.</li></ul>
<p>Le site se finance par la publicité, pas en bloquant vos codes.</p>
<h2>La seule contrepartie</h2>
<p>Un code statique ne se modifie pas après impression. Si vous voulez pouvoir changer la destination, faites pointer le code vers une page que vous gérez et dont vous pourrez changer le contenu.</p>""",
faq=[("Y a-t-il une limite de QR codes ?","Non, créez-en autant que vous voulez."),
("Pourquoi c'est gratuit ?","Le site est financé par la publicité. Les codes ne dépendent d'aucun serveur, ils ne nous coûtent donc rien à faire marcher."),
("Puis-je l'utiliser pour mon entreprise ?","Oui, sans restriction et sans mention obligatoire.")]),

dict(slug="qr-code-avec-logo", type="url", cap="", nav="QR code avec logo",
title="QR code avec logo gratuit : ajoutez votre logo au centre",
desc="Créez gratuitement un QR code avec votre logo au centre, vos couleurs et vos formes. Sans inscription, sans filigrane, il marche à vie.",
h1="QR code avec logo, gratuit",
lead="Importez votre logo dans « Logo au centre » : il se place au milieu du code, et nous augmentons automatiquement la correction d'erreurs pour que le code reste lisible.",
body="""<h2>Pourquoi le code reste lisible avec un logo</h2>
<p>Un QR code contient des informations en double, pour rester lisible même s'il est un peu abîmé. Quand vous ajoutez un logo, nous passons au niveau de correction le plus élevé : le code peut perdre une partie de ses points sous le logo et se lire quand même. Votre logo n'est jamais envoyé sur un serveur, il reste dans votre navigateur.</p>
<h2>Les bons réglages</h2>
<ul><li><b>Logo simple et contrasté</b> : une icône ou des initiales passent mieux qu'un logo long avec du texte fin.</li>
<li><b>Format PNG transparent ou SVG</b> pour un rendu propre.</li>
<li><b>Couleurs</b> : gardez des points foncés sur fond clair, même si vous utilisez vos couleurs de marque.</li>
<li><b>Testez</b> le code avec deux ou trois téléphones différents avant d'imprimer en quantité.</li></ul>
<h2>Pour aller plus loin</h2>
<p>Choisissez la forme des points (ronds, arrondis, élégants), la forme des coins et une légende sous le code, comme « Scannez-moi ». Téléchargez en SVG pour l'impression : le logo et le code restent nets à toutes les tailles.</p>""",
faq=[("Le logo est-il payant ?","Non, c'est gratuit, sans filigrane."),
("Mon logo est-il enregistré sur votre site ?","Non, il reste dans votre navigateur."),
("Quelle taille de logo ?","Nous le dimensionnons automatiquement pour ne pas gêner la lecture du code.")]),

dict(slug="qr-code-ia", type="url", cap="", nav="QR code IA",
title="QR code IA gratuit : votre QR code fondu dans une image créée par l'IA",
desc="Créez un QR code IA : décrivez une image, l'IA y fond votre QR code et on vérifie qu'il se scanne. 1 image offerte par jour, sans inscription.",
h1="QR code IA : votre QR code fondu dans une image",
lead="Entrez votre lien, décrivez une image (une pizza sur une table en bois, un coucher de soleil sur la mer), et l'IA crée une vraie image dans laquelle votre QR code est intégré. Chaque image est vérifiée : on ne vous la donne que si elle se scanne.",
body="""<h2>Comment ça marche</h2>
<p>Le bloc « QR code avec l'IA » est déjà ouvert sur cette page. Trois étapes :</p>
<ol><li><b>Votre lien</b> : le site, la page ou le document vers lequel le QR code doit mener.</li>
<li><b>Votre image</b> : décrivez en quelques mots ce que vous voulez voir.</li>
<li><b>Créer</b> : en quelques secondes, l'IA dessine l'image et y fond les carrés du QR code.</li></ol>
<p>Le résultat s'affiche juste en dessous, prêt à télécharger ou à copier. La page remonte aussi toute seule sur l'aperçu du QR code.</p>
<h2>On vérifie que chaque image se scanne</h2>
<p>Une belle image qui ne se lit pas ne sert à rien. Avant de vous montrer le résultat, notre serveur essaie de lire le QR code dans l'image, comme le ferait un téléphone. S'il n'y arrive pas, vous ne la recevez pas, et elle ne compte pas : vous pouvez réessayer avec une autre description. Testez quand même avec l'appareil photo de votre téléphone avant d'imprimer, surtout en petit format.</p>
<h2>Bien décrire son image</h2>
<ul><li><b>Un sujet simple</b> : « une tasse de café fumante » marche mieux que « un café avec des croissants, une vitrine et un chat ».</li>
<li><b>Un décor</b> : sur une table en bois, au bord de la mer, dans une forêt.</li>
<li><b>Une ambiance ou une couleur</b> : coucher de soleil, tons pastel, lumière douce.</li>
<li><b>Votre activité</b> : pizzeria, fleuriste, salle de sport, mariage champêtre.</li></ul>
<p>Les images très sombres ou très chargées se scannent moins bien. Si le résultat ne vous plaît pas, changez un ou deux mots et recommencez.</p>
<h2>Gratuit : 1 image IA offerte par jour, plus 1 image bonus</h2>
<p>Chaque personne a droit à <b>une image IA offerte par jour</b>, sans inscription. Ensuite, vous pouvez obtenir <b>une image bonus</b> : une offre de notre partenaire s'affiche pendant 10 secondes, c'est ce qui finance cette image. Vous n'êtes pas obligé de cliquer dessus. Une jauge dans le bloc IA vous montre ce qu'il vous reste, et un compte à rebours indique quand les images reviennent (à minuit, heure de Paris).</p>
<p>Pourquoi une limite ? Contrairement à un QR code classique, qui est calculé gratuitement dans votre navigateur, chaque image IA est créée sur des serveurs spécialisés, et chacune nous coûte de l'argent. Pour garder le service gratuit pour tout le monde, le site est aussi limité à un certain nombre d'images IA par jour au total.</p>
<h2>Besoin de plus ? Le pack de 20 images</h2>
<p>Si vous voulez tester plusieurs idées, ou créer des QR codes IA pour plusieurs supports, vous pouvez prendre un <b>pack de 20 images IA pour 2,99 € TTC</b> :</p>
<ul><li><b>Paiement unique</b>, sans abonnement : rien ne se renouvelle tout seul.</li>
<li><b>Sans date limite</b> : vos 20 images restent sur votre compte jusqu'à ce que vous les utilisiez.</li>
<li><b>Une image qui ne se scanne pas ne vous coûte rien.</b></li>
<li><b>5 images ratées à refaire par pack</b> : si une image ne vous plaît pas, un bouton vous permet de la refaire sans perdre d'image, dans l'heure qui suit.</li>
<li>Les images du pack passent même quand la limite du site est atteinte pour la journée.</li></ul>
<p>Pourquoi payant ? Parce que ces images coûtent cher à produire. Le pack paie vos images et soutient le site : c'est ce qui permet de laisser tout le reste gratuit, pour tout le monde.</p>
<h2>Comment utiliser le pack</h2>
<p>Le pack est lié à une adresse e-mail. Payez avec votre e-mail : les 20 images sont ajoutées automatiquement au compte QR Code Panda de cette adresse, qui est créé s'il n'existe pas. Connectez-vous ensuite dans <a href="/qr-code-dynamique/">Mes QR codes</a> avec ce même e-mail : vous recevez un code par e-mail, pas besoin de mot de passe. Une fois connecté, la jauge du bloc IA affiche le nombre d'images restantes dans votre pack.</p>
<h2>Ce qui reste gratuit, sans limite</h2>
<p>L'IA est une option. Tout le reste du site est gratuit, sans inscription et sans date de fin : QR codes classiques (lien, Wi-Fi, contact, PDF...), couleurs, formes, logo au centre, téléchargement en HD et en SVG, et les <a href="/qr-code-dynamique/">QR codes dynamiques</a>. Pour un QR code sobre à imprimer en grand nombre, un QR code classique avec votre logo reste souvent le choix le plus sûr.</p>
<h2>Garder son QR code IA modifiable</h2>
<p>Si le lien risque de changer un jour, créez d'abord un QR code dynamique gratuit dans « Mes QR codes », puis faites sa version IA : l'image est gardée dans votre compte, et vous pourrez changer le lien plus tard sans réimprimer.</p>""",
faq=[("Le QR code IA est-il gratuit ?","Oui : une image IA offerte par jour et par personne, sans inscription, plus une image bonus après 10 secondes d'offre partenaire. Au-delà, un pack de 20 images coûte 2,99 € TTC en paiement unique."),
("Pourquoi l'IA est-elle limitée alors que le reste est gratuit ?","Un QR code classique est calculé dans votre navigateur et ne nous coûte rien. Chaque image IA est créée sur des serveurs spécialisés et nous coûte de l'argent. La limite et le pack servent à couvrir ces frais et à soutenir le site."),
("Le pack est-il un abonnement ?","Non. C'est un paiement unique de 2,99 € TTC, et vos 20 images n'expirent pas."),
("Et si l'image ne me plaît pas ?","Une image qui ne se scanne pas ne compte pas. Avec le pack, vous pouvez en plus refaire 5 images ratées par pack sans perdre d'image."),
("Le QR code IA se scanne-t-il vraiment ?","Chaque image est vérifiée avant de vous être donnée. Testez quand même avec votre téléphone avant d'imprimer, surtout en petit format.")]),

dict(slug="qr-code-instagram", type="url", cap="Suivez-nous sur Instagram", nav="QR code Instagram",
title="QR code Instagram gratuit pour votre profil",
desc="Créez un QR code vers votre profil Instagram, aux couleurs d'Instagram ou aux vôtres, avec une légende. Gratuit, sans inscription, à vie.",
h1="QR code Instagram : gagnez des abonnés en boutique et sur vos supports",
lead="Collez le lien de votre profil (instagram.com/votrenom) : le site reconnaît Instagram et vous propose les couleurs et la légende « Suivez-nous sur Instagram ».",
body="""<h2>Trouver le lien de votre profil</h2>
<p>Votre lien est simplement instagram.com/ suivi de votre nom d'utilisateur, par exemple instagram.com/maboulangerie. Dans l'application, vous le retrouvez aussi via « Partager le profil » puis « Copier le lien ».</p>
<h2>Où l'afficher</h2>
<ul><li>En caisse, sur la vitrine, sur les sacs et emballages.</li>
<li>Sur vos flyers, cartes de visite et cartes de fidélité.</li>
<li>Lors d'un événement, d'un salon ou d'un marché.</li></ul>
<h2>Conseils</h2>
<p>Appuyez sur « Appliquer le style » pour reprendre les couleurs d'Instagram, ou gardez les vôtres. Ajoutez une raison de vous suivre dans la légende ou à côté du code (nouveautés, coulisses, offres). Vous pouvez aussi importer votre logo au centre. Pour savoir combien de visites viennent du code, l'option UTM ne sert pas ici : Instagram ne vous montre pas ces étiquettes. Comptez plutôt vos nouveaux abonnés après chaque campagne.</p>""",
faq=[("Instagram a déjà un QR code, pourquoi en créer un ici ?","Celui d'Instagram a un design imposé. Ici vous choisissez vos couleurs, vos formes, votre logo, et vous téléchargez en haute définition ou en SVG pour l'impression."),
("Le code marchera-t-il si je change de nom d'utilisateur ?","Non, le lien contient votre nom. Si vous le changez, créez un nouveau code."),
("Est-ce gratuit ?","Oui, sans inscription et sans limite de temps.")]),

dict(slug="qr-code-facebook", type="url", cap="Suivez-nous sur Facebook", nav="QR code Facebook",
title="QR code Facebook gratuit pour votre page ou groupe",
desc="Créez un QR code vers votre page Facebook, votre groupe ou un événement, avec vos couleurs ou celles de Facebook. Gratuit, à vie.",
h1="QR code Facebook : page, groupe ou événement",
lead="Collez le lien de votre page, groupe ou événement Facebook : le site le reconnaît et propose les couleurs de Facebook et une légende adaptée.",
body="""<h2>Quel lien utiliser</h2>
<p>Ouvrez votre page, votre groupe ou votre événement dans un navigateur et copiez l'adresse (facebook.com/...). Sur l'application, utilisez « Partager » puis « Copier le lien ». Pour une page, l'adresse courte avec votre nom de page est la plus propre.</p>
<h2>Idées d'utilisation</h2>
<ul><li>Association, club, école : sur les affiches et les invitations, vers le groupe.</li>
<li>Commerce : sur la vitrine et les flyers, vers la page.</li>
<li>Événement : sur l'affiche, vers l'événement Facebook pour que les gens indiquent leur participation.</li></ul>
<h2>Conseils</h2>
<p>Vérifiez que la page ou le groupe est visible par tout le monde, sinon les personnes qui scannent tomberont sur un message d'accès refusé. Testez le code avec un téléphone non connecté à votre compte pour voir ce que voient vos visiteurs.</p>""",
faq=[("Le QR code Facebook est-il gratuit ?","Oui, sans inscription, et il ne s'arrête jamais."),
("Puis-je mettre le logo de Facebook au centre ?","Vous pouvez importer un logo dans « Logo au centre ». Pour le logo Facebook, utilisez celui fourni par Meta sur sa page dédiée et respectez ses règles d'utilisation."),
("Et pour un groupe privé ?","Le code marchera, mais les personnes non membres devront demander à rejoindre le groupe.")]),

dict(slug="qr-code-whatsapp", type="url", cap="Écrivez-nous sur WhatsApp", nav="QR code WhatsApp",
title="QR code WhatsApp gratuit : discussion en un scan",
desc="Créez un QR code qui ouvre une conversation WhatsApp avec vous, avec un message déjà écrit si vous voulez. Gratuit, sans inscription.",
h1="QR code WhatsApp : vos clients vous écrivent en un scan",
lead="Utilisez un lien wa.me avec votre numéro : le scan ouvre directement une conversation WhatsApp avec vous.",
body="""<h2>Créer le bon lien</h2>
<p>Le lien a cette forme : <b>wa.me/33612345678</b>, c'est-à-dire wa.me/ suivi de votre numéro au format international, sans le 0 du début, sans espace ni « + ». Pour ajouter un message déjà écrit, ajoutez <b>?text=</b> suivi du message, par exemple wa.me/33612345678?text=Bonjour, je voudrais réserver.</p>
<p>Collez ce lien dans l'outil : le site reconnaît WhatsApp et propose ses couleurs et la légende « Écrivez-nous sur WhatsApp ».</p>
<h2>Pour qui</h2>
<ul><li>Artisans et dépanneurs : sur le véhicule ou les devis, pour être contacté vite.</li>
<li>Restaurants et traiteurs : pour les commandes et réservations.</li>
<li>Locations et gîtes : dans le livret d'accueil, pour joindre l'hôte.</li></ul>
<h2>Bon à savoir</h2>
<p>Le numéro est visible dans le code : n'utilisez qu'un numéro que vous êtes prêt à donner. Avec WhatsApp Business, vous pouvez prévoir des réponses automatiques pour les messages reçus hors horaires.</p>""",
faq=[("Faut-il un compte WhatsApp Business ?","Non, un compte WhatsApp normal suffit. WhatsApp Business ajoute des réponses automatiques et une fiche entreprise."),
("Le message pré-rempli est-il obligatoire ?","Non, c'est une option. Il aide la personne à savoir quoi écrire."),
("Le QR code expire-t-il ?","Non, il marche tant que votre numéro reste le même.")]),

dict(slug="qr-code-youtube", type="url", cap="Abonnez-vous", nav="QR code YouTube",
title="QR code YouTube gratuit vers une vidéo ou une chaîne",
desc="Créez un QR code vers une vidéo ou une chaîne YouTube, avec vos couleurs ou celles de YouTube. Gratuit, sans inscription, il marche à vie.",
h1="QR code YouTube : faites regarder une vidéo en un scan",
lead="Collez le lien d'une vidéo, d'une playlist ou de votre chaîne : idéal pour un tutoriel, une notice de montage ou une présentation produit.",
body="""<h2>Quel lien choisir</h2>
<p>Pour une vidéo, utilisez le bouton « Partager » sous la vidéo et copiez le lien court (youtu.be/...). Pour votre chaîne, utilisez l'adresse avec votre identifiant (youtube.com/@votrenom). Pour plusieurs vidéos, créez une playlist et partagez son lien.</p>
<h2>Idées d'utilisation</h2>
<ul><li>Notice ou mode d'emploi : un code sur l'emballage vers la vidéo de montage.</li>
<li>Recette : un code sur la fiche vers la vidéo pas à pas.</li>
<li>Cours et formations : un code sur le support papier vers la vidéo du chapitre.</li>
<li>Artistes et vidéastes : sur les affiches et cartes, vers la chaîne.</li></ul>
<h2>Conseil</h2>
<p>Une vidéo publiée en « non répertoriée » reste accessible avec le lien sans apparaître dans les recherches : pratique pour un contenu réservé à vos clients. Évitez « privée », qui bloque l'accès.</p>""",
faq=[("Le QR code YouTube est-il gratuit ?","Oui, sans inscription et sans date d'expiration."),
("Peut-on faire démarrer la vidéo à un moment précis ?","Oui : utilisez « Partager », cochez « Démarrer à », et copiez le lien obtenu."),
("Que se passe-t-il si je supprime la vidéo ?","Le code mènera à une vidéo indisponible. Créez un nouveau code vers le nouveau lien.")]),

dict(slug="qr-code-pdf", type="url", cap="Télécharger le document", nav="QR code PDF",
title="QR code PDF gratuit : ouvrir un document en un scan",
desc="Faites ouvrir un PDF (menu, catalogue, notice, plaquette) avec un QR code gratuit. La méthode pour héberger le fichier et garder le même lien.",
h1="QR code vers un PDF",
lead="Un QR code ne contient pas le fichier lui-même, mais un lien vers lui. Mettez votre PDF en ligne, collez son lien de partage ici, c'est prêt.",
body="""<h2>Mettre votre PDF en ligne</h2>
<ol><li><b>Google Drive</b> : importez le PDF, faites « Partager », choisissez « Tous les utilisateurs disposant du lien », puis copiez le lien.</li>
<li><b>Dropbox ou OneDrive</b> : même principe, créez un lien de partage en lecture.</li>
<li><b>Votre site</b> : déposez le fichier sur votre site et copiez son adresse.</li></ol>
<p>Collez ensuite ce lien dans l'outil ci-dessus, et testez avec un téléphone qui n'est pas connecté à votre compte.</p>
<h2>Garder le même QR code quand le PDF change</h2>
<p>Le code contient le lien, pas le fichier. Pour mettre à jour votre document sans réimprimer, remplacez le fichier en gardant le même lien : sur Google Drive, utilisez « Gérer les versions » pour importer une nouvelle version au lieu d'un nouveau fichier.</p>
<h2>Votre PDF est trop lourd ?</h2>
<p>Un PDF léger s'ouvre plus vite sur téléphone. Vous pouvez le compresser gratuitement sur <a href="https://pdfdemarches.fr/compresser-pdf/">PDF Démarches</a>, sans inscription.</p>""",
faq=[("Le QR code peut-il contenir le PDF directement ?","Non, un QR code ne peut contenir que peu de données. Il contient le lien vers le fichier."),
("Le code expire-t-il ?","Non. Il marche tant que le lien de votre fichier reste valable."),
("Pourquoi le PDF ne s'ouvre pas ?","Le plus souvent, le partage n'est pas ouvert à « tous les utilisateurs disposant du lien ».")]),

dict(slug="qr-code-mariage", type="url", cap="Partagez vos photos", nav="QR code mariage",
title="QR code mariage gratuit : photos, liste, programme",
desc="Créez gratuitement les QR codes de votre mariage : album photo partagé, liste de mariage, programme, plan d'accès. À vos couleurs, avec légende.",
h1="QR codes pour votre mariage",
lead="Un QR code sur le faire-part ou les tables guide vos invités : album photo partagé, liste de mariage, programme du jour ou plan d'accès.",
body="""<h2>Les idées qui servent vraiment</h2>
<ul><li><b>Album photo partagé</b> : créez un album partagé (Google Photos, iCloud) et mettez son lien sur les tables, avec la légende « Partagez vos photos ».</li>
<li><b>Liste de mariage</b> : un code sur le faire-part vers votre liste en ligne.</li>
<li><b>Plan d'accès</b> : un code vers l'adresse sur Google Maps, pour la cérémonie et la salle.</li>
<li><b>Programme et plan de table</b> : une page simple ou un PDF partagé.</li>
<li><b>Wi-Fi de la salle</b> : utilisez notre <a href="../qr-code-wifi/">QR code Wi-Fi</a>.</li></ul>
<h2>Des codes assortis à votre décoration</h2>
<p>Choisissez la couleur de votre thème pour les points et les coins, une forme arrondie ou élégante, et une légende. Le fond transparent permet de poser le code sur un faire-part coloré, à condition que la couleur du fond reste claire.</p>
<h2>Avant d'imprimer</h2>
<p>Testez chaque code avec plusieurs téléphones, surtout s'il est en couleur ou très petit. Sur un faire-part, comptez au moins 2 cm de large.</p>
[[AMZ:mariage]]""",
faq=[("Les QR codes de mariage sont-ils gratuits ?","Oui, tous les codes et toutes les options sont gratuits."),
("Les codes marcheront-ils après le mariage ?","Oui, ils ne s'arrêtent jamais : l'album photo restera accessible tant que vous le partagez."),
("Puis-je mettre nos initiales au centre ?","Oui, importez une image de vos initiales dans « Logo au centre ».")]),

dict(slug="qr-code-google-maps", type="url", cap="Venir nous voir", nav="QR code Google Maps",
title="QR code Google Maps gratuit vers une adresse",
desc="Créez un QR code qui ouvre votre adresse dans Google Maps pour guider vos clients ou invités. Gratuit, sans inscription, il marche à vie.",
h1="QR code Google Maps : guidez vers votre adresse",
lead="Cherchez votre adresse ou votre établissement dans Google Maps, appuyez sur « Partager », copiez le lien et collez-le ici.",
body="""<h2>Récupérer le lien</h2>
<p>Dans Google Maps, cherchez l'adresse ou le nom de votre établissement, ouvrez la fiche et appuyez sur <b>« Partager »</b>, puis « Copier le lien ». Le lien court obtenu (maps.app.goo.gl/...) s'ouvre dans l'application Google Maps sur Android et iPhone, ou dans le navigateur.</p>
<h2>Utilisations</h2>
<ul><li>Invitations et faire-part : vers le lieu de la fête ou de la cérémonie.</li>
<li>Commerces : sur les flyers et cartes de visite.</li>
<li>Locations : dans le livret d'accueil, vers le parking ou le point de remise des clés.</li>
<li>Événements : sur les affiches, vers l'entrée exacte.</li></ul>
<h2>Bon à savoir</h2>
<p>Pour un lieu sans adresse précise (entrée de parc, parking), posez une épingle sur la carte, puis partagez-la : le lien pointera exactement à cet endroit. Pour récolter des avis, utilisez plutôt notre <a href="../qr-code-avis-google/">QR code avis Google</a>.</p>""",
faq=[("Le QR code ouvre-t-il l'application Google Maps ?","Oui, si elle est installée. Sinon, la carte s'ouvre dans le navigateur."),
("Est-ce gratuit ?","Oui, sans inscription et sans limite de temps."),
("Et pour Apple Plans ?","Vous pouvez aussi partager un lieu depuis Plans sur iPhone et coller ce lien.")]),

dict(slug="qr-code-arnaque", outil="verif", type="url", cap="", nav="QR code arnaque",
title="QR code arnaque : comment repérer un faux QR code",
desc="Faux QR code sur un parcmètre ou dans un mail : comment marche l'arnaque au QR code (quishing), les signes qui alertent et que faire après.",
h1="QR code arnaque : repérer un faux QR code avant de scanner",
lead="Un QR code n'est qu'un lien caché dans une image. Les escrocs en profitent pour vous envoyer vers un faux site. Voici comment le repérer, et que faire si c'est trop tard.",
body="""<h2>Qu'est-ce que le quishing ?</h2>
<p>Le mot vient de « QR code » et « phishing » (hameçonnage). L'escroc crée un QR code qui mène vers un site frauduleux, puis le place là où vous avez une bonne raison de le scanner : collé par-dessus le vrai code d'un parcmètre ou d'une borne de recharge, glissé dans un faux avis de stationnement sur un pare-brise, ou envoyé par e-mail avec un message pressant. Le dispositif public Cybermalveillance.gouv.fr signale ce type d'arnaque régulièrement depuis 2023.</p>
<p>Le piège marche parce qu'on ne voit pas l'adresse avant de scanner. Avec un lien classique, on peut lire « ameli-remboursement.info » et se méfier. Avec un QR code, on ne voit qu'un carré noir et blanc.</p>
<h2>Les arnaques les plus courantes</h2>
<ul><li><b>Parcmètres et bornes de recharge</b> : un autocollant recouvre le QR code officiel et mène vers une fausse page de paiement qui récupère votre carte bancaire.</li>
<li><b>Fausses amendes</b> : un papier sur le pare-brise vous invite à payer une amende de stationnement en scannant un code.</li>
<li><b>E-mails « urgents »</b> : colis bloqué, compte de messagerie à confirmer, facture impayée, remboursement en attente. Le QR code est mis dans le mail pour passer à travers les filtres anti-spam, qui lisent mal les images.</li>
<li><b>Affiches et prospectus</b> : jeu concours, offre trop belle, faux menu collé sur une table de restaurant.</li></ul>
<h2>Les signes qui doivent vous alerter</h2>
<ul><li><b>Un autocollant</b> : un QR code collé par-dessus un autre, mal aligné, ou qui se décolle, est suspect. Passez le doigt dessus.</li>
<li><b>L'adresse affichée</b> : avant d'ouvrir, votre téléphone montre l'adresse du site. Lisez-la en entier. Une lettre changée, un tiret en trop ou une extension inhabituelle (.info, .top, .xyz au lieu de .fr ou .gouv.fr) doit vous arrêter.</li>
<li><b>Le cadenas ne prouve rien</b> : un site frauduleux peut afficher « https » et un cadenas, ce certificat s'obtient gratuitement.</li>
<li><b>L'urgence</b> : « payez sous 24 h », « dernier avis », « votre compte sera fermé ». Les vrais organismes laissent du temps.</li>
<li><b>Ce que la page demande</b> : carte bancaire, mot de passe, code reçu par SMS. Une page ouverte par un QR code de parking n'a aucune raison de demander votre mot de passe de messagerie.</li></ul>
<h2>Les bons réflexes</h2>
<p>Un QR code n'est presque jamais obligatoire. Pour payer un stationnement, vous pouvez passer par l'application officielle de la ville ou de l'opérateur, ou par l'horodateur lui-même. Pour une amende, la seule adresse officielle en France est antai.gouv.fr : tapez-la vous-même. Pour un colis ou une banque, ouvrez l'application ou le site que vous connaissez déjà plutôt que le lien du QR code.</p>
<p>Gardez votre téléphone à jour : les mises à jour corrigent des failles que les sites malveillants exploitent. Et n'installez jamais une application proposée par un QR code en dehors de l'App Store ou de Google Play.</p>
<h2>Vous avez scanné et donné vos informations ?</h2>
<ul><li><b>Carte bancaire</b> : faites opposition tout de suite auprès de votre banque, puis signalez la fraude sur Perceval, le service en ligne accessible depuis service-public.gouv.fr.</li>
<li><b>Mot de passe</b> : changez-le immédiatement, partout où vous l'utilisez, et activez la double authentification.</li>
<li><b>Aide et plainte</b> : faites un diagnostic sur 17Cyber ou Cybermalveillance.gouv.fr, et déposez plainte en gardant une photo du QR code et une capture de la page.</li></ul>
<h2>Et les QR codes créés ici ?</h2>
<p>Les QR codes de ce site sont statiques : l'adresse est écrite directement dans le code, sans passer par un lien intermédiaire. Personne, pas même nous, ne peut changer plus tard l'endroit où ils mènent. Si vous affichez un QR code dans un lieu public, vérifiez de temps en temps que personne n'a collé un autre code par-dessus, et écrivez l'adresse en clair à côté (avec l'option légende) pour que vos clients puissent comparer.</p>
[[PROMO:vpnmenace:arnaque]]""",
faq=[("Comment savoir si un QR code est une arnaque ?","Regardez s'il est collé par-dessus un autre, puis lisez l'adresse que le téléphone affiche avant d'ouvrir le lien. Une adresse étrange, une demande urgente de paiement ou de mot de passe sont les signes les plus fréquents."),
("Scanner un QR code suffit-il à pirater mon téléphone ?","Le scan seul ouvre seulement une adresse. Le danger vient de ce que vous faites ensuite : saisir vos informations, payer ou installer une application. Un téléphone à jour limite fortement les autres risques."),
("Que faire après avoir payé sur un faux site ?","Appelez votre banque pour faire opposition, signalez la fraude sur Perceval (service-public.gouv.fr) et déposez plainte en gardant des preuves."),
("Un VPN protège-t-il des QR codes piégés ?","Pas complètement. Il chiffre votre connexion et certains bloquent des sites malveillants déjà connus, mais il ne vous empêche pas de taper vos informations sur un faux site récent. La vigilance reste la vraie protection.")]),

dict(slug="qr-code-sms", type="sms", cap="Envoyez-nous un SMS", nav="QR code SMS",
title="QR code SMS gratuit : un message prêt à envoyer",
desc="Créez un QR code qui prépare un SMS vers votre numéro, avec un texte déjà écrit. Gratuit, sans inscription, il marche à vie.",
h1="QR code SMS : un message prêt à envoyer",
lead="Entrez votre numéro et le message : au scan, le téléphone ouvre l'application SMS avec tout déjà rempli, il ne reste qu'à appuyer sur Envoyer.",
body="""<h2>À quoi ça sert</h2>
<ul><li><b>Inscriptions</b> : « INSCRIPTION » envoyé à votre numéro pour un événement ou une liste d'attente.</li>
<li><b>Rappel</b> : « Rappelez-moi » sur une affiche ou un véhicule d'artisan.</li>
<li><b>Jeux et votes</b> lors d'un événement.</li></ul>
<h2>Conseils</h2>
<p>Gardez un message court et clair. Écrivez le numéro au format international (+33 6...) s'il peut être scanné par des téléphones étrangers. La personne garde toujours la main : rien n'est envoyé tant qu'elle n'appuie pas sur Envoyer.</p>""",
faq=[("Le SMS part-il tout seul ?","Non, la personne doit appuyer sur Envoyer."),
("Est-ce gratuit ?","Oui. Seul le SMS lui-même dépend du forfait de la personne qui l'envoie."),
("Le QR code SMS marche-t-il sur iPhone ?","Oui, sur iPhone comme sur Android.")]),

dict(slug="scanner-qr-code", outil="verif", type="url", cap="", nav="Scanner un QR code en ligne",
verif=dict(titre="Scanner un QR code en ligne", intro="Avec la caméra de votre téléphone ou de votre ordinateur, ou à partir d'une image ou d'une capture d'écran. Vous voyez ce que contient le code avant de l'ouvrir.", scan="Scanner avec la caméra", photo="Lire une image ou une capture d'écran", ou="ou collez un lien pour l'analyser"),
title="Scanner un QR code en ligne gratuitement, sans application",
desc="Lecteur de QR code en ligne et gratuit : scannez avec la caméra ou lisez une image ou une capture d'écran, sans appli. Rien n'est envoyé.",
h1="Scanner un QR code en ligne, sans application",
lead="Un lecteur de QR code gratuit qui marche dans le navigateur, sur téléphone comme sur ordinateur. Utilisez la caméra, ou importez une image : pratique pour un code reçu par e-mail, sur une capture d'écran ou dans un PDF.",
body="""<h2>Comment ça marche</h2>
<p>Deux façons de lire un QR code avec cet outil :</p>
<ul><li><b>Avec la caméra</b> : touchez « Scanner avec la caméra », autorisez l'accès à la caméra quand le navigateur le demande, puis visez le code. Sur ordinateur, la webcam fait l'affaire.</li>
<li><b>Avec une image</b> : touchez « Lire une image » et choisissez une photo, une capture d'écran ou une image enregistrée. C'est la solution quand le QR code est affiché sur l'écran même que vous utilisez.</li></ul>
<p>Le contenu du code s'affiche aussitôt : un lien, un réseau Wi-Fi, une fiche contact, un e-mail, un numéro ou un simple texte. Pour un lien, vous voyez l'adresse complète et les signes qui doivent alerter, <b>avant</b> d'ouvrir quoi que ce soit.</p>
<h2>Rien n'est envoyé</h2>
<p>La lecture se fait dans votre navigateur. L'image de la caméra et les photos que vous importez ne quittent pas votre appareil : elles ne nous sont jamais envoyées et ne sont pas enregistrées. Vous pouvez donc lire sans crainte un QR code de billet, de facture ou de document personnel.</p>
<h2>Quand un lecteur en ligne est utile</h2>
<ul><li><b>Le QR code est sur votre propre écran</b> : reçu par e-mail, dans un SMS, sur un site ou dans un PDF. Faites une capture d'écran et importez-la ici.</li>
<li><b>Vous êtes sur ordinateur</b> : la plupart des ordinateurs n'ont pas de lecteur de QR code intégré. Avec la webcam ou une image, cet outil le remplace.</li>
<li><b>Votre téléphone n'y arrive pas</b> : un vieux modèle, une appli photo qui ne reconnaît pas les codes, ou un code affiché sur un écran qui scintille.</li>
<li><b>Vous voulez vérifier avant d'ouvrir</b> : un QR code collé sur un parcmètre, une affiche ou reçu d'un inconnu. Notre page <a href="/qr-code-arnaque/">QR code arnaque</a> explique les pièges les plus courants.</li></ul>
<h2>Le code ne se lit pas ?</h2>
<ul><li><b>Avec la caméra</b> : reculez un peu pour que le code entier soit visible avec une marge autour, évitez les reflets, et attendez une à deux secondes sans bouger.</li>
<li><b>Avec une image</b> : recadrez autour du code si l'image est très grande ou si plusieurs codes y figurent. Une capture d'écran nette marche mieux qu'une photo d'écran.</li>
<li><b>La caméra ne s'ouvre pas</b> : le navigateur a peut-être refusé l'accès. Autorisez la caméra pour ce site dans les réglages du navigateur, ou passez par l'import d'image.</li>
<li><b>Le code est abîmé</b> : un QR code supporte qu'une partie soit cachée ou effacée, mais pas trop. Si rien ne marche, demandez le lien à la personne qui l'a partagé.</li></ul>
<h2>Sur téléphone, l'appareil photo suffit souvent</h2>
<p>Sur iPhone et sur la plupart des téléphones Android récents, l'appareil photo lit les QR codes sans application. Nous expliquons les réglages et les raccourcis dans le guide <a href="/guides/comment-scanner-un-qr-code/">Comment scanner un QR code</a>. Ce lecteur en ligne reste utile pour tout ce que l'appareil photo ne peut pas viser.</p>
<h2>Et pour créer un QR code ?</h2>
<p>Notre <a href="/">générateur de QR code gratuit</a> crée des codes statiques qui n'expirent jamais, sans compte : lien, Wi-Fi, contact, PDF, avec vos couleurs, votre logo et une légende. Testez toujours votre code avec ce lecteur et avec deux téléphones avant de l'imprimer.</p>""",
faq=[("Comment scanner un QR code sans application ?","Utilisez l'appareil photo de votre téléphone, ou ce lecteur en ligne : il marche dans le navigateur avec la caméra ou à partir d'une image."),
("Comment lire un QR code sur une capture d'écran ?","Importez la capture d'écran dans le lecteur avec « Lire une image ». Le contenu du code s'affiche aussitôt."),
("Peut-on scanner un QR code sur ordinateur ?","Oui : avec la webcam, ou en important une image du code. La lecture se fait dans le navigateur, sans logiciel à installer."),
("Mes images sont-elles envoyées sur un serveur ?","Non. La lecture se fait dans votre navigateur : l'image ne quitte pas votre appareil et n'est pas enregistrée.")]),
]
