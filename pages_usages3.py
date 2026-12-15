# Pages par usage, lot du 10 déc 2026 (soir) : texte, Telegram, Discord.

PAGES_U3 = [

dict(slug="qr-code-texte", type="text", cap="Scannez pour lire", nav="QR code texte",
title="QR code texte gratuit : un message lisible sans Internet",
desc="Créez un QR code qui affiche un texte au scan : message, consigne, code, poème. Lisible même sans Internet. Gratuit, sans inscription, sans expiration.",
h1="QR code texte : un message qui s'affiche au scan",
lead="Tapez votre texte dans l'onglet Texte du générateur : le message est enregistré dans le QR code lui-même. Au scan, il s'affiche sur le téléphone, sans site à ouvrir et même sans connexion Internet.",
body="""<h2>Comment fonctionne un QR code texte</h2>
<p>La plupart des QR codes contiennent un lien : le scan ouvre une page web. Un QR code texte est différent. Il contient directement les mots que vous avez écrits. Quand on le scanne, le téléphone affiche simplement le message, sans rien charger.</p>
<p>Conséquence pratique : le code fonctionne sans Internet, sans serveur et sans date limite. Tant que le code imprimé reste lisible, le message est là. Personne ne peut le modifier après coup, et personne ne sait qui l'a scanné.</p>
<h2>Combien de texte peut-on mettre ?</h2>
<p>Un QR code peut contenir beaucoup de caractères en théorie. Selon Denso Wave, l'entreprise japonaise qui a inventé le QR code en 1994, la plus grande version du code peut contenir jusqu'à 4 296 caractères alphanumériques ou 2 953 octets de données. Les lettres accentuées et les émojis prennent plus de place qu'une lettre simple.</p>
<p>En pratique, restez court. Plus il y a de texte, plus le code est dense, avec des petits carrés serrés qui se lisent mal une fois imprimés petits ou de loin. Quelques lignes passent très bien sur une carte ou une étiquette. Pour un long texte, mieux vaut un lien vers une page ou un <a href="/qr-code-pdf/">QR code PDF</a>.</p>
<h2>Les usages qui marchent</h2>
<ul><li><b>Un message caché</b> : une déclaration, un mot doux dans une carte, une énigme pour une chasse au trésor ou un jeu d'évasion.</li>
<li><b>Des consignes</b> : le mode d'emploi d'une machine, les règles d'une salle, la marche à suivre en cas de panne, affichés à côté de l'appareil.</li>
<li><b>Un code ou une référence</b> : un numéro de série, un code promo, une référence de colis, à recopier sans faute de frappe.</li>
<li><b>En classe</b> : la réponse d'un exercice, une question bonus, une citation à découvrir. Le texte s'affiche même dans une salle sans Wi-Fi.</li>
<li><b>Sur un objet</b> : le nom du propriétaire et un numéro à appeler, sur une étiquette de bagage ou de matériel.</li></ul>
<h2>Texte ou lien : que choisir ?</h2>
<p>Choisissez le texte quand le message est court, qu'il ne changera pas et qu'il doit marcher partout, même sans réseau. Choisissez un lien quand le contenu est long, qu'il contient des images, ou que vous voudrez le modifier plus tard. Avec un lien, vous pouvez changer la page sans réimprimer le code. Avec un <a href="/qr-code-dynamique/">QR code dynamique</a>, vous pouvez même changer la destination.</p>
<p>Pour une adresse e-mail, un numéro de téléphone ou un réseau Wi-Fi, utilisez plutôt l'onglet prévu : le téléphone proposera directement d'écrire, d'appeler ou de se connecter, au lieu d'afficher un texte à recopier. Voyez nos pages <a href="/qr-code-wifi/">QR code Wi-Fi</a> et <a href="/qr-code-sms/">QR code SMS</a>.</p>
<h2>Ce que voit la personne qui scanne</h2>
<p>Sur iPhone comme sur Android, l'appareil photo reconnaît le code et affiche le texte, ou propose de le voir, selon le modèle et la version du système. La personne peut souvent copier le texte ou faire une recherche avec. L'affichage varie un peu d'un téléphone à l'autre : testez le code sur deux appareils différents avant de l'imprimer.</p>
<h2>Bien le préparer</h2>
<ul><li><b>Relisez avant de créer le code</b> : une faute imprimée ne se corrige plus.</li>
<li><b>Gardez un bon contraste</b> : des points foncés sur un fond clair. Les couleurs pâles se lisent mal.</li>
<li><b>Laissez une marge blanche</b> autour du code, et ne l'imprimez pas trop petit, surtout si le texte est long.</li>
<li><b>Dites quoi faire</b> : une phrase comme « Scannez pour lire le message » à côté du code donne envie de le scanner.</li>
<li><b>Pour l'impression</b>, téléchargez le code en SVG : il reste net à toutes les tailles.</li></ul>
<h2>Bon à savoir</h2>
<p>Le QR code texte créé ici est gratuit, sans inscription, sans limite de scans et sans date d'expiration. Le texte est enregistré dans le code lui-même : il ne passe pas par nos serveurs et nous ne le voyons pas. N'y mettez quand même pas d'information secrète, comme un mot de passe important : n'importe qui peut lire un QR code en le scannant.</p>""",
faq=[("Un QR code texte fonctionne-t-il sans Internet ?","Oui. Le texte est enregistré dans le code lui-même, le téléphone l'affiche sans rien charger."),
("Combien de caractères peut-on mettre ?","Jusqu'à plusieurs milliers en théorie, mais un texte court reste bien plus facile à scanner, surtout imprimé petit."),
("Peut-on modifier le texte après l'impression ?","Non. Pour un contenu qui changera, utilisez plutôt un lien vers une page que vous pouvez mettre à jour."),
("Le QR code texte est-il gratuit ?","Oui, sans inscription, sans limite de scans et sans date d'expiration.")]),

dict(slug="qr-code-telegram", type="url", cap="Rejoignez-nous sur Telegram", nav="QR code Telegram",
title="QR code Telegram gratuit : profil, groupe ou chaîne en un scan",
desc="Créez un QR code vers votre profil, votre groupe ou votre chaîne Telegram (lien t.me), lisible par n'importe quel téléphone. Gratuit, sans inscription.",
h1="QR code Telegram : profil, groupe ou chaîne en un scan",
lead="Collez le lien t.me de votre profil, de votre groupe ou de votre chaîne Telegram. Un scan, et la personne arrive directement dans Telegram, prête à vous écrire ou à rejoindre.",
body="""<h2>Pourquoi un QR code vers Telegram</h2>
<p>Un nom d'utilisateur Telegram se dicte mal, et un lien d'invitation encore moins. Un QR code règle le problème : la personne scanne et arrive au bon endroit, sans rien taper. C'est pratique sur une affiche, une carte de visite, un comptoir ou une diapositive de présentation.</p>
<h2>Les trois types de liens Telegram</h2>
<ul><li><b>Votre profil</b> : le lien a la forme t.me/ suivi de votre nom d'utilisateur. Il faut avoir choisi un nom d'utilisateur dans les réglages de Telegram, sinon il n'y a pas de lien public.</li>
<li><b>Une chaîne ou un groupe public</b> : même forme, t.me/ suivi du nom public de la chaîne ou du groupe. Vous le trouvez sur la page d'informations de la chaîne ou du groupe.</li>
<li><b>Un groupe ou une chaîne privés</b> : on passe par un lien d'invitation, qui commence lui aussi par t.me/. Les administrateurs le trouvent dans les réglages du groupe, à la rubrique des liens d'invitation.</li></ul>
<p>Copiez le lien, collez-le dans l'outil en haut de cette page, choisissez vos couleurs et téléchargez le code.</p>
<h2>Et le QR code intégré à Telegram ?</h2>
<p>Telegram sait aussi afficher un QR code pour votre profil, depuis l'icône de QR code de votre profil ou des réglages, selon la version de l'application. C'est très bien pour se faire ajouter en face à face, téléphone contre téléphone.</p>
<p>Un QR code créé ici a d'autres avantages : vous choisissez les couleurs, vous pouvez ajouter votre logo, vous le téléchargez en haute définition ou en SVG pour l'imprimer, et il marche aussi pour une chaîne ou un groupe. Il contient un lien t.me classique : si Telegram est installé, il s'ouvre dans l'application, sinon le navigateur propose d'ouvrir ou d'installer Telegram.</p>
<h2>Les usages qui marchent</h2>
<ul><li><b>Commerces et artisans</b> : une chaîne pour annoncer les arrivages, les horaires et les offres, avec le code en vitrine ou sur le ticket.</li>
<li><b>Associations et clubs</b> : un groupe pour les membres, avec le code sur l'affiche ou la fiche d'inscription.</li>
<li><b>Créateurs et médias</b> : un code sur les cartes, les vidéos ou les supports imprimés pour faire grandir la chaîne.</li>
<li><b>Événements</b> : un groupe pour les participants, avec le code sur le badge ou à l'entrée.</li>
<li><b>Service client</b> : un lien vers le profil ou le compte de support, pour écrire en un scan.</li></ul>
<h2>Attention aux liens d'invitation</h2>
<p>Un lien d'invitation privé imprimé sur une affiche devient public : n'importe qui peut le scanner et entrer. Pour un groupe que vous voulez garder fermé, activez la validation des nouveaux membres si votre version de Telegram le propose, ou créez un lien d'invitation dédié que vous pourrez révoquer. Attention : si vous révoquez ou remplacez le lien, le code déjà imprimé ne marche plus. Avec un <a href="/qr-code-dynamique/">QR code dynamique</a>, vous gardez le même code et vous changez seulement le lien.</p>
<h2>Vérifier avant d'imprimer</h2>
<p>Scannez le code avec un téléphone où Telegram est installé, puis avec un autre où il ne l'est pas. Vérifiez que c'est le bon profil, le bon groupe ou la bonne chaîne qui s'ouvre. Gardez un bon contraste, des points foncés sur un fond clair, et ajoutez une phrase qui dit ce qu'on va trouver, par exemple « Rejoignez notre chaîne pour les nouveautés ». Pour un code à vos couleurs, voyez <a href="/qr-code-avec-logo/">QR code avec logo</a>.</p>
<h2>Bon à savoir</h2>
<p>Le QR code Telegram créé ici est gratuit, sans inscription, sans limite de scans et sans date d'expiration. Il contient directement votre lien, sans passer par nos serveurs. Il marche tant que le nom d'utilisateur ou le lien d'invitation existe. Si vous êtes aussi sur WhatsApp, voyez notre page <a href="/qr-code-whatsapp/">QR code WhatsApp</a>.</p>""",
faq=[("Quel lien mettre dans un QR code Telegram ?","Le lien t.me de votre profil, de votre chaîne ou de votre groupe, ou un lien d'invitation pour un groupe privé."),
("Faut-il un nom d'utilisateur Telegram ?","Oui pour un lien vers votre profil : sans nom d'utilisateur, il n'y a pas de lien public t.me."),
("Faut-il avoir Telegram pour scanner le code ?","Non. Sans l'application, le lien s'ouvre dans le navigateur, qui propose d'ouvrir ou d'installer Telegram."),
("Le QR code Telegram est-il gratuit ?","Oui, sans inscription et sans date d'expiration.")]),

dict(slug="qr-code-discord", type="url", cap="Rejoignez notre serveur Discord", nav="QR code Discord",
title="QR code Discord gratuit : invitez sur votre serveur en un scan",
desc="Créez un QR code vers votre invitation Discord. Comment éviter un lien qui expire, à qui le montrer, comment le tester. Gratuit, sans inscription.",
h1="QR code Discord : invitez sur votre serveur en un scan",
lead="Collez le lien d'invitation de votre serveur Discord. Un scan, et la personne arrive sur l'invitation, prête à rejoindre. Avant d'imprimer, vérifiez surtout que votre lien n'expire pas.",
body="""<h2>Pourquoi un QR code vers Discord</h2>
<p>Un lien d'invitation Discord est une suite de lettres et de chiffres impossible à retenir. Un QR code permet de faire rejoindre un serveur en un scan, depuis une affiche, un stand, une carte, la fin d'une vidéo ou une diapositive de présentation.</p>
<h2>Le piège : les invitations qui expirent</h2>
<p>C'est l'erreur la plus fréquente. Selon l'aide officielle de Discord, une invitation créée sans changer les réglages dure 7 jours par défaut. Si vous imprimez un QR code vers ce lien, il ne marchera plus au bout d'une semaine.</p>
<p>Avant de créer votre code, ouvrez l'invitation, choisissez de modifier le lien, puis réglez la durée d'expiration sur « Jamais » si votre serveur le permet, et laissez le nombre d'utilisations sans limite. Discord rappelle aussi qu'une invitation supprimée ne peut pas être recréée avec le même code : un code imprimé vers un lien supprimé est perdu.</p>
<p>Si votre serveur a un lien d'invitation personnalisé, c'est la solution la plus stable : il garde la même adresse tant que le serveur y a droit. Sinon, un <a href="/qr-code-dynamique/">QR code dynamique</a> vous laisse changer le lien sans réimprimer le code.</p>
<h2>Créer le code en trois étapes</h2>
<ol><li><b>Créez une invitation</b> depuis le menu du serveur, option pour inviter des gens, et réglez-la pour qu'elle n'expire pas.</li>
<li><b>Copiez le lien</b> et collez-le dans l'outil en haut de cette page.</li>
<li><b>Choisissez vos couleurs</b>, ajoutez votre logo si vous voulez, puis téléchargez le code en PNG pour l'écran ou en SVG pour l'impression.</li></ol>
<h2>Les usages qui marchent</h2>
<ul><li><b>Communautés de jeu</b> : sur un stand de salon, un tournoi, une soirée LAN ou un stream.</li>
<li><b>Associations et clubs</b> : sur l'affiche de rentrée ou la fiche d'inscription, pour rassembler les membres.</li>
<li><b>Écoles et étudiants</b> : un serveur de classe ou de promo, avec le code sur la première diapositive.</li>
<li><b>Créateurs</b> : sur les cartes, le merchandising, les supports imprimés pour faire grandir la communauté.</li>
<li><b>Projets et entreprises</b> : un serveur de support ou d'entraide pour les utilisateurs d'un produit.</li></ul>
<h2>Pensez à l'arrivée sur le serveur</h2>
<p>Un code scanné par des inconnus fait venir des inconnus. Préparez un salon d'accueil avec les règles, et utilisez les réglages de sécurité de Discord adaptés à votre communauté. Si vous ne voulez pas d'entrée libre, ne mettez pas l'invitation sur un support public : partagez le code à la main, ou gardez une invitation limitée.</p>
<h2>Vérifier avant d'imprimer</h2>
<p>Scannez le code avec un téléphone où Discord est installé, puis avec un autre où il ne l'est pas. Vérifiez que l'invitation s'ouvre bien, que c'est le bon serveur, et rouvrez les réglages de l'invitation pour confirmer qu'elle n'expire pas. Gardez des points foncés sur un fond clair : le violet clair de Discord se lit mal en couleur de code, utilisez-le plutôt autour. Pour un code à vos couleurs, voyez <a href="/qr-code-avec-logo/">QR code avec logo</a>.</p>
<h2>Bon à savoir</h2>
<p>Le QR code Discord créé ici est gratuit, sans inscription, sans limite de scans et sans date d'expiration de notre côté. Il contient directement votre lien, sans passer par nos serveurs. Il marche tant que votre invitation existe. Si votre communauté est aussi sur Telegram, voyez notre page <a href="/qr-code-telegram/">QR code Telegram</a>.</p>""",
faq=[("Pourquoi mon QR code Discord ne marche plus ?","Le plus souvent, l'invitation a expiré : par défaut, elle dure 7 jours. Créez une invitation qui n'expire pas, puis refaites le code."),
("Comment faire une invitation Discord qui n'expire pas ?","Dans les réglages du lien d'invitation, choisissez la durée « Jamais » si votre serveur le permet, et aucune limite d'utilisations."),
("Faut-il avoir Discord pour scanner le code ?","Non. Sans l'application, l'invitation s'ouvre dans le navigateur, qui propose de rejoindre ou d'installer Discord."),
("Le QR code Discord est-il gratuit ?","Oui, sans inscription et sans date d'expiration de notre côté.")]),

dict(slug="qr-code-google-drive", type="url", cap="Scannez pour ouvrir le document", nav="QR code Google Drive",
title="QR code Google Drive gratuit : un fichier ou un dossier en un scan",
desc="Créez un QR code vers un fichier ou un dossier Google Drive. Le bon réglage de partage pour qu'il s'ouvre chez tout le monde. Gratuit, sans inscription.",
h1="QR code Google Drive : partagez un fichier ou un dossier en un scan",
lead="Copiez le lien de partage de votre fichier ou de votre dossier Google Drive, puis collez-le dans le générateur. Le point qui compte vraiment se règle dans Drive : le partage doit être ouvert, sinon les gens qui scannent tomberont sur une demande d'accès.",
body="""<h2>Étape 1 : ouvrir le partage dans Google Drive</h2>
<p>C'est l'étape que tout le monde oublie. Par défaut, un fichier Drive est privé : un QR code vers ce fichier affichera seulement une page « Vous avez besoin d'une autorisation ». D'après l'aide officielle de Google Drive, voici comment l'ouvrir :</p>
<ul><li><b>Sur ordinateur</b> : sur drive.google.com, sélectionnez le fichier ou le dossier, cliquez sur <b>Partager</b>, puis dans l'accès général choisissez <b>Tous les utilisateurs disposant du lien</b>. Cliquez ensuite sur <b>Copier le lien</b>.</li>
<li><b>Sur téléphone</b> : dans l'application Google Drive, touchez les trois points à côté du fichier, puis <b>Partager</b>. Sous « Accès général », touchez <b>Modifier</b> et sélectionnez <b>Tous les utilisateurs disposant du lien</b>.</li></ul>
<p>Avec ce réglage, Google précise que toute personne qui a le lien peut ouvrir le fichier sans se connecter à un compte Google. C'est exactement ce qu'il faut pour un QR code affiché en public.</p>
<h2>Étape 2 : choisir le bon rôle</h2>
<p>Au moment d'ouvrir le partage, Drive vous demande quel rôle donner aux personnes qui ont le lien : <b>Lecteur</b>, <b>Commentateur</b> ou <b>Éditeur</b>.</p>
<p>Pour un QR code, choisissez presque toujours <b>Lecteur</b>. Le code peut être scanné par n'importe qui, photographié et partagé. En Éditeur, un inconnu pourrait modifier ou effacer le contenu. Gardez ce rôle pour un document de travail partagé avec une équipe que vous connaissez.</p>
<h2>Étape 3 : créer le QR code</h2>
<p>Collez le lien copié dans le générateur, en haut de cette page. Le code apparaît tout de suite. Ajoutez une légende comme « Scannez pour ouvrir le document », choisissez vos couleurs, puis téléchargez-le en PNG pour l'écran ou en SVG pour l'impression.</p>
<h2>Fichier ou dossier : que mettre dans le code ?</h2>
<p><b>Un fichier</b> (un PDF, une présentation, une feuille de calcul) s'ouvre directement au scan. C'est le plus simple pour un document unique : programme, règlement, fiche technique, menu.</p>
<p><b>Un dossier</b> est plus souple. Vous mettez son lien dans le QR code une fois, puis vous ajoutez, remplacez ou retirez des fichiers dedans quand vous voulez. Le code reste le même et montre toujours le contenu à jour. L'aide Google rappelle d'ailleurs que l'accès donné à un dossier s'applique aux fichiers qu'il contient.</p>
<p>Si vous remplacez souvent un fichier unique, préférez le dossier : un nouveau fichier a un nouveau lien, alors que le dossier garde le sien.</p>
<h2>Les usages qui marchent</h2>
<ul><li><b>Photos d'un événement</b> : un dossier partagé pour un mariage, une fête ou un tournoi, où chacun retrouve les photos. Voyez aussi notre page <a href="/qr-code-mariage/">QR code mariage</a>.</li>
<li><b>Documents d'une association ou d'un club</b> : statuts, planning, fiche d'inscription, sur l'affichage de la salle.</li>
<li><b>En classe</b> : un dossier de ressources ou d'exercices au tableau ou sur une feuille.</li>
<li><b>Au travail</b> : une notice, un plan ou une fiche de sécurité accessible depuis l'atelier.</li>
<li><b>Un portfolio</b> : vos réalisations sur un CV ou une carte de visite.</li></ul>
<h2>Si le code ne s'ouvre pas</h2>
<ul><li><b>« Vous avez besoin d'une autorisation »</b> : le partage n'est pas réglé sur « Tous les utilisateurs disposant du lien ». Changez-le dans Drive : inutile de refaire le QR code, le lien reste le même.</li>
<li><b>Compte professionnel ou scolaire</b> : l'aide Google indique que les règles de l'administrateur peuvent empêcher le partage hors de l'organisation. Dans ce cas, utilisez un compte personnel ou demandez à votre administrateur.</li>
<li><b>Fichier supprimé ou déplacé dans la corbeille</b> : le lien ne mène plus nulle part.</li></ul>
<p>Testez toujours le code avec un téléphone qui n'est <b>pas connecté à votre compte Google</b>, par exemple celui d'un proche, ou en navigation privée. C'est le seul moyen de voir ce que verront vraiment les autres.</p>
<h2>Bon à savoir</h2>
<p>Le QR code créé ici est gratuit, sans inscription, sans limite de scans et sans date d'expiration. Il contient simplement le lien Google Drive : le fichier reste chez Google et vous gardez la main sur le partage. Si vous coupez le partage, le code ne donne plus accès au contenu. Pour pouvoir changer de fichier ou de dossier sans réimprimer, utilisez un <a href="/qr-code-dynamique/">QR code dynamique</a>, gratuit avec un compte. Pour un document unique, notre page <a href="/qr-code-pdf/">QR code PDF</a> donne d'autres solutions.</p>""",
faq=[("Pourquoi mon QR code Google Drive demande une autorisation ?","Le fichier n'est pas partagé publiquement. Dans Drive, ouvrez Partager et choisissez « Tous les utilisateurs disposant du lien ». Le QR code n'a pas besoin d'être refait."),
("Faut-il un compte Google pour ouvrir le fichier ?","Non, si le partage est réglé sur « Tous les utilisateurs disposant du lien » : d'après l'aide Google, le fichier s'ouvre alors sans se connecter."),
("Peut-on changer le fichier sans changer le QR code ?","Oui, en mettant le lien d'un dossier dans le code : vous changez les fichiers du dossier quand vous voulez. Sinon, utilisez un QR code dynamique."),
("Le QR code Google Drive est-il gratuit ?","Oui, sans inscription et sans date d'expiration de notre côté.")]),

dict(slug="qr-code-pinterest", type="url", cap="Retrouvez-moi sur Pinterest", nav="QR code Pinterest",
title="QR code Pinterest gratuit : votre profil ou un tableau en un scan",
desc="Créez un QR code vers votre profil ou un tableau Pinterest, lisible avec l'appareil photo de n'importe quel téléphone. Gratuit, sans inscription.",
h1="QR code Pinterest : votre profil ou un tableau en un scan",
lead="Copiez le lien de votre profil ou d'un tableau Pinterest, collez-le dans le générateur, et votre QR code est prêt. Il s'ouvre avec l'appareil photo de n'importe quel téléphone, sans application à installer.",
body="""<h2>Étape 1 : copier le lien de votre profil</h2>
<p>D'après l'aide officielle de Pinterest, voici où trouver le lien :</p>
<ul><li><b>Dans l'application</b> : ouvrez votre profil et touchez l'icône de partage sous votre nom. Touchez ensuite <b>Copier le lien</b>.</li>
<li><b>Sur ordinateur</b> : ouvrez votre profil sur pinterest.fr et copiez l'adresse affichée dans la barre du navigateur. Elle ressemble à pinterest.fr/votrenom/.</li></ul>
<p>Choisissez bien votre nom d'utilisateur avant d'imprimer : il fait partie de l'adresse, et si vous le changez plus tard, le lien du code ne mènera plus à votre profil.</p>
<h2>Étape 2 : ou le lien d'un tableau</h2>
<p>Un tableau est souvent plus utile qu'un profil entier : il montre directement une sélection précise, comme vos idées de décoration, vos recettes de saison ou votre collection du moment. L'aide Pinterest indique que, dans l'application, il suffit d'ouvrir le tableau, de toucher l'icône de partage au-dessus des Épingles, puis <b>Copier le lien</b>. Sur ordinateur, ouvrez le tableau et copiez l'adresse de la page.</p>
<p>Le tableau doit être <b>public</b>. Un tableau secret ne s'affichera pas pour les personnes qui scannent le code.</p>
<h2>Étape 3 : créer le QR code</h2>
<p>Collez le lien dans le générateur, en haut de cette page. Le code apparaît tout de suite. Ajoutez une légende claire, par exemple « Retrouvez-moi sur Pinterest » ou « Toutes nos idées sur Pinterest », choisissez vos couleurs, puis téléchargez-le en PNG ou en SVG pour l'impression.</p>
<h2>Et les Pincodes de Pinterest ?</h2>
<p>Pinterest propose aussi ses propres codes, les Pincodes. Ils renvoient vers un profil ou un tableau, mais d'après l'aide de Pinterest, ils se scannent avec <b>Pinterest Lens</b>, donc dans l'application Pinterest. L'aide précise aussi que les Pincodes de tableaux sont réservés aux comptes professionnels.</p>
<p>Un QR code classique a un avantage simple : il s'ouvre avec l'appareil photo de n'importe quel téléphone, même chez quelqu'un qui n'a pas l'application. Le lien s'ouvre alors dans le navigateur, ou dans Pinterest si l'appli est installée. Vous pouvez aussi lui donner vos couleurs et ajouter une légende.</p>
<h2>Où l'afficher</h2>
<ul><li><b>Boutique ou atelier</b> : sur le comptoir ou en vitrine, vers le tableau de vos réalisations.</li>
<li><b>Salon, marché de créateurs</b> : sur votre stand, pour que les visiteurs retrouvent vos créations après coup.</li>
<li><b>Carte de visite</b> : à côté de vos autres réseaux. Voyez notre page <a href="/qr-code-carte-de-visite/">QR code carte de visite</a>.</li>
<li><b>Emballages et colis</b> : une petite carte glissée dans le paquet, vers vos idées d'utilisation.</li>
<li><b>Décorateurs, fleuristes, wedding planners</b> : un tableau d'inspiration à montrer à un client, en un scan.</li></ul>
<h2>Bien le réussir</h2>
<ul><li><b>Testez le code</b> avec un téléphone qui n'est pas connecté à votre compte Pinterest. C'est le seul moyen de voir ce que verront les autres.</li>
<li><b>Pas trop petit</b> : 2 cm au minimum sur une carte, plus sur une affiche. Notre guide <a href="/guides/taille-qr-code/">quelle taille pour un QR code imprimé</a> donne les chiffres par support.</li>
<li><b>Dites ce qu'on va trouver</b> : « Nos idées de bouquets » donne plus envie de scanner qu'un simple logo.</li></ul>
<h2>Bon à savoir</h2>
<p>Le QR code créé ici est gratuit, sans inscription, sans limite de scans et sans date d'expiration. Il contient seulement le lien Pinterest : si vous supprimez le tableau ou changez de nom d'utilisateur, le code mène à une page introuvable. Pour pouvoir changer la destination sans réimprimer, utilisez un <a href="/qr-code-dynamique/">QR code dynamique</a>, gratuit avec un compte. Vous avez aussi un compte Instagram ? Voyez notre page <a href="/qr-code-instagram/">QR code Instagram</a>.</p>""",
faq=[("Comment trouver le lien de mon profil Pinterest ?","Dans l'application, ouvrez votre profil, touchez l'icône de partage sous votre nom, puis Copier le lien. Sur ordinateur, copiez l'adresse de votre profil dans la barre du navigateur."),
("Quelle différence avec un Pincode ?","Un Pincode se scanne avec Pinterest Lens, dans l'application Pinterest. Un QR code classique s'ouvre avec l'appareil photo de n'importe quel téléphone, même sans l'application."),
("Peut-on faire un QR code vers un seul tableau ?","Oui. Copiez le lien du tableau depuis son icône de partage ou la barre d'adresse. Le tableau doit être public, pas secret."),
("Le QR code Pinterest est-il gratuit ?","Oui, sans inscription et sans date d'expiration de notre côté.")]),

dict(slug="qr-code-x-twitter", type="url", cap="Suivez-moi sur X", nav="QR code X (Twitter)",
title="QR code X (Twitter) gratuit : votre profil en un scan",
desc="Créez un QR code vers votre profil X (ex Twitter), lisible avec l'appareil photo de n'importe quel téléphone, même sans l'appli. Gratuit, sans inscription.",
h1="QR code X (Twitter) : votre profil en un scan",
lead="Copiez le lien de votre profil X, collez-le dans le générateur, et votre QR code est prêt. Il s'ouvre avec l'appareil photo de n'importe quel téléphone, même chez quelqu'un qui n'a pas l'application X.",
body="""<h2>Étape 1 : copier le lien de votre profil X</h2>
<p>Le lien d'un profil X a toujours la même forme : <b>x.com/votrenom</b>, où « votrenom » est votre nom d'utilisateur, sans le @. Pour le récupérer :</p>
<ul><li><b>Sur ordinateur</b> : ouvrez votre profil sur x.com et copiez l'adresse affichée dans la barre du navigateur.</li>
<li><b>Dans l'application</b> : ouvrez votre profil, touchez l'icône de partage, puis copiez le lien.</li></ul>
<p>Les anciens liens en twitter.com fonctionnent encore, car ils redirigent vers x.com. Pour un code imprimé aujourd'hui, prenez quand même l'adresse en x.com, plus courte et plus actuelle.</p>
<h2>Étape 2 : créer le QR code</h2>
<p>Collez le lien dans le générateur, en haut de cette page. Le code apparaît tout de suite. Ajoutez une légende claire, comme « Suivez-moi sur X » ou « Nos actus sur X », choisissez vos couleurs, puis téléchargez le code en PNG pour un usage courant ou en SVG pour l'impression.</p>
<h2>Et le QR code intégré à l'appli X ?</h2>
<p>L'application X propose aussi son propre QR code. D'après l'aide officielle de X, il se trouve en touchant votre icône de profil dans le menu du haut, puis l'icône QR code en bas à droite de l'écran. On peut l'enregistrer ou le partager depuis l'icône de partage.</p>
<p>L'aide de X précise deux points utiles avant d'imprimer :</p>
<ul><li>si vous <b>changez de nom d'utilisateur</b>, le QR code de l'appli change complètement et l'ancien n'est plus valable ;</li>
<li>si vous changez seulement votre photo de profil, les anciens codes restent valables.</li></ul>
<p>Un QR code créé ici a un avantage : vous choisissez ses couleurs, sa légende et sa taille, et il s'ouvre avec n'importe quelle appli d'appareil photo. Le lien s'ouvre dans l'application X si elle est installée, sinon dans le navigateur.</p>
<h2>Où l'afficher</h2>
<ul><li><b>Carte de visite</b> : à côté de vos autres réseaux. Voyez notre page <a href="/qr-code-carte-de-visite/">QR code carte de visite</a>.</li>
<li><b>Conférence ou salon</b> : sur votre badge, votre stand ou la dernière diapositive de votre présentation, pour que le public vous suive tout de suite.</li>
<li><b>Boutique, bar, salle de concert</b> : près de la caisse ou sur l'affiche de l'événement, vers le compte où vous publiez vos actus.</li>
<li><b>Flyers et affiches</b> : pour suivre l'actualité d'une association, d'un club ou d'un média local.</li>
<li><b>Signature de mail</b> : une petite image avec le code, pour ceux qui lisent sur ordinateur et veulent vous suivre sur leur téléphone.</li></ul>
<h2>Bien le réussir</h2>
<ul><li><b>Testez le code</b> avec un téléphone qui n'est pas connecté à votre compte X, pour voir ce que verront les autres.</li>
<li><b>Profil public</b> : si vos publications sont protégées, les personnes qui scannent verront votre profil mais pas vos posts tant que vous n'acceptez pas leur demande.</li>
<li><b>Pas trop petit</b> : 2 cm au minimum sur une carte, bien plus sur une affiche. Notre guide <a href="/guides/taille-qr-code/">quelle taille pour un QR code imprimé</a> donne les chiffres par support.</li>
<li><b>Dites ce qu'on va trouver</b> : « Les résultats du club en direct » donne plus envie de scanner qu'un simple logo.</li></ul>
<h2>Bon à savoir</h2>
<p>Le QR code créé ici est gratuit, sans inscription, sans limite de scans et sans date d'expiration. Il contient seulement le lien vers votre profil : si vous changez de nom d'utilisateur, le code mène à une page introuvable. Pour pouvoir changer la destination sans réimprimer, utilisez un <a href="/qr-code-dynamique/">QR code dynamique</a>, gratuit avec un compte. Vous êtes aussi sur LinkedIn ? Voyez notre page <a href="/qr-code-linkedin/">QR code LinkedIn</a>.</p>""",
faq=[("Comment trouver le lien de mon profil X ?","Sur ordinateur, ouvrez votre profil sur x.com et copiez l'adresse dans la barre du navigateur. Elle a la forme x.com/votrenom. Dans l'application, touchez l'icône de partage de votre profil."),
("Le QR code marche-t-il sans l'application X ?","Oui. Il s'ouvre avec l'appareil photo du téléphone et affiche votre profil dans le navigateur si l'application n'est pas installée."),
("Que se passe-t-il si je change de nom d'utilisateur ?","L'adresse de votre profil change, donc le lien du code ne mène plus à votre profil. D'après l'aide de X, le QR code de l'appli devient aussi invalide. Refaites le code ou utilisez un QR code dynamique."),
("Le QR code X est-il gratuit ?","Oui, sans inscription et sans date d'expiration de notre côté.")]),

dict(slug="qr-code-deezer", type="url", cap="Écoutez sur Deezer", nav="QR code Deezer",
title="QR code Deezer gratuit : un morceau, un album ou une playlist",
desc="Créez un QR code vers un morceau, un album ou une playlist Deezer, lisible avec l'appareil photo de n'importe quel téléphone. Gratuit, sans inscription.",
h1="QR code Deezer : votre musique en un scan",
lead="Copiez le lien d'un morceau, d'un album ou d'une playlist dans Deezer, collez-le dans le générateur, et votre QR code est prêt. Il s'ouvre avec l'appareil photo de n'importe quel téléphone.",
body="""<h2>Étape 1 : copier le lien dans Deezer</h2>
<p>D'après l'aide officielle de Deezer, on peut partager un morceau, un album, un artiste, une playlist, un podcast ou un épisode. Pour récupérer le lien :</p>
<ul><li><b>Dans l'application (iPhone ou Android)</b> : ouvrez le morceau, l'album ou la playlist, touchez l'icône de partage dans le lecteur, ou les trois points puis Partager. Choisissez ensuite <b>Copier dans le presse-papiers</b>.</li>
<li><b>Sur ordinateur</b> : cliquez sur les trois points à côté du contenu, puis sur Partager, puis sur <b>Copier</b>.</li></ul>
<p>Vérifiez que vous copiez bien ce que vous voulez montrer : le lien d'une playlist n'est pas celui d'un des morceaux qu'elle contient.</p>
<h2>Étape 2 : créer le QR code</h2>
<p>Collez le lien dans le générateur, en haut de cette page. Le code apparaît tout de suite. Ajoutez une légende claire, comme « Écoutez notre playlist » ou « Notre nouveau single », choisissez vos couleurs, puis téléchargez le code en PNG pour un usage courant ou en SVG pour l'impression.</p>
<h2>Et si la personne n'a pas Deezer ?</h2>
<p>Le QR code s'ouvre avec n'importe quel téléphone. Ce qui se passe ensuite dépend du lien que vous avez copié.</p>
<p>Deezer propose un <b>partage universel</b> pour les morceaux. D'après son aide officielle, la personne qui ouvre le lien choisit son propre service (Spotify, YouTube Music ou Apple Music) et le morceau s'ouvre dans cette appli, en entier. Elle n'a pas besoin de créer un compte Deezer. Si un morceau n'est pas disponible sur son service, un message lui propose d'autres choix. Les podcasts ne sont pas concernés.</p>
<p>En octobre 2025, Deezer a annoncé que les playlists partagées pouvaient elles aussi s'ouvrir sur Spotify, Apple Music et YouTube Music, grâce à une reconnaissance automatique des titres. Pratique pour une playlist de mariage ou de soirée, quand vos invités n'utilisent pas tous le même service.</p>
<p>L'aide de Deezer précise aussi que la personne voit seulement le morceau partagé, pas votre profil ni vos informations personnelles.</p>
<h2>Idées d'utilisation</h2>
<ul><li><b>Artistes et groupes</b> : sur une affiche de concert, un flyer, la pochette d'un CD ou le stand de merchandising, vers votre dernier single ou votre album.</li>
<li><b>Mariage et fêtes</b> : sur les tables ou le faire-part, vers la playlist de la soirée. Voyez aussi notre page <a href="/qr-code-mariage/">QR code mariage</a>.</li>
<li><b>Commerces, bars, salons</b> : à la caisse, vers la playlist qui passe en boutique, pour les clients qui demandent toujours « c'est quoi cette musique ? ».</li>
<li><b>Cadeau</b> : dans une carte d'anniversaire, vers une chanson ou une playlist préparée pour la personne.</li>
<li><b>Podcasteurs</b> : sur vos supports, vers votre émission ou un épisode précis.</li></ul>
<h2>Bien le réussir</h2>
<ul><li><b>Playlist publique</b> : avant d'imprimer, ouvrez le lien sur un téléphone qui n'est pas connecté à votre compte, pour voir ce que verront les autres.</li>
<li><b>Ne supprimez pas la playlist</b> : le QR code contient seulement le lien. Si la playlist disparaît, le code mène vers une page vide. Vous pouvez en revanche ajouter ou retirer des morceaux, le lien reste le même.</li>
<li><b>Pas trop petit</b> : 2 cm au minimum sur une carte, bien plus sur une affiche. Notre guide <a href="/guides/taille-qr-code/">quelle taille pour un QR code imprimé</a> donne les chiffres par support.</li>
<li><b>Dites ce qu'on va écouter</b> : « La playlist de notre mariage » donne plus envie de scanner qu'un simple code.</li></ul>
<h2>Bon à savoir</h2>
<p>Le QR code créé ici est gratuit, sans inscription, sans limite de scans et sans date d'expiration. Il contient seulement le lien Deezer. Pour pouvoir changer la destination sans réimprimer, utilisez un <a href="/qr-code-dynamique/">QR code dynamique</a>, gratuit avec un compte. Vous êtes aussi sur Spotify ? Voyez notre page <a href="/qr-code-spotify/">QR code Spotify</a>.</p>""",
faq=[("Comment copier le lien d'une playlist Deezer ?","Dans l'application, ouvrez la playlist, touchez les trois points puis Partager, et choisissez Copier dans le presse-papiers. Sur ordinateur : trois points, Partager, puis Copier."),
("Le QR code marche-t-il sans l'application Deezer ?","Oui, il s'ouvre avec l'appareil photo du téléphone. Pour un morceau partagé, Deezer propose aussi de l'ouvrir sur Spotify, YouTube Music ou Apple Music, sans créer de compte Deezer."),
("Si j'ajoute des morceaux à la playlist, faut-il refaire le QR code ?","Non. Le lien de la playlist ne change pas quand vous ajoutez ou retirez des morceaux. Il faut seulement ne pas supprimer la playlist."),
("Le QR code Deezer est-il gratuit ?","Oui, sans inscription et sans date d'expiration de notre côté.")]),

]
