# Guides de QR Code Gratuit (qrcodegratuit.org)

Rythme (décision de Jeremy du 9 déc 2026) : du lundi au samedi, 1 guide par jour, publié au passage de 9h30, le MÊME sujet en français ET en anglais (2 pages). Pendant environ 6 semaines (jusqu'à fin janvier 2027), puis on fait le point. Rien le dimanche.

## Procédure
1. Prends le premier « - [ ] » de sujets-guides.md. Si un guide existe déjà sur ce sujet (guides_fr.py) ou si une page outil existe déjà (pages_fr.py : wifi, menu restaurant, avis Google, carte de visite, logo, IA, Instagram, Facebook, WhatsApp, YouTube, PDF, mariage, Google Maps, arnaque, SMS), prends le suivant : on ne fait pas deux pages sur la même recherche.
2. Vérifie les faits sur des sites officiels (Apple, Google, Denso Wave qrcode.com, CNIL, service-public.fr...) avec WebSearch puis WebFetch. Si tu ne peux pas vérifier, prends le sujet suivant. Rien d'inventé.
3. Écris l'entrée FR dans guides_fr.py (à la fin de GUIDES) et l'entrée EN dans guides_en.py (à la fin de GUIDES_EN, avec fr="<slug FR>"), au même format que les guides existants : slug, date, nav, title, desc (moins de 160 caractères), h1, lead, body HTML (h2, p, ul), faq de 4 questions. 800 à 1 200 mots chacun (compte avec le script ci-dessous), plan propre au sujet, liens internes vers 1 ou 2 pages outils ou guides existants, et une dernière partie qui renvoie vers le générateur. Ton simple, vouvoiement, aucun tiret long ni demi-cadratin.
4. Image de partage : ajoute à chaque entrée un champ og="..." (sous-titre court de l'image, moins de 60 caractères), puis `python3 tools/og.py` (crée og/guide-<slug>.jpg et og/en-guide-<slug>.jpg ; Playwright installé dans le NODE_PATH ou `pip install playwright` + `playwright install chromium`) et regarde l'image. Puis python3 build.py ; bump des ?v= (voir README ou commits précédents) ; commit ; `git fetch -q origin main && git rebase -q FETCH_HEAD && git -c push.negotiate=true push -q`.
5. Attends le déploiement GitHub Pages (1 à 2 min), vérifie le 200 des 2 pages via Supabase (projet txvrlvcxfnylnrpdrxtt, select status from extensions.http_get('<url>')), puis IndexNow (POST https://api.indexnow.org/indexnow, host qrcodegratuit.org, clé da4540821acf4048569bad7fbedc3ee1, keyLocation https://qrcodegratuit.org/da4540821acf4048569bad7fbedc3ee1.txt) via extensions.http.
6. Coche le sujet dans sujets-guides.md (« - [x] » + date), commit, push.

Comptage des mots :
python3 -c "import re;from guides_fr import GUIDES as G;g=G[-1];print(g['slug'],len(re.sub('<[^>]+>',' ',g['lead']+g['body']+' '.join(q+r for q,r in g['faq'])).split()))"
