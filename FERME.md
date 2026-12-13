# Site fermé le 13 déc 2026 (décision de Jeremy)

qrcodegratuit.org présente l'appli iPhone QR Code Panda (bientôt sur l'App Store).
- index.html : page de l'appli. confidentialite, mentions-legales, contact : gardées.
- Toutes les autres pages : redirection vers l'accueil (noindex). Ne PAS relancer build.py / pages_*.py / guides_*.py, ils recréeraient l'ancien site.
- 404.html : les QR codes modifiables déjà imprimés (/r/xxxxxx) continuent de rediriger (fonction SQL qrd_go) ; toute autre adresse revient à l'accueil.
- Quand l'appli est publiée : mettre l'identifiant App Store dans index.html (bouton) et app-ios.js.
