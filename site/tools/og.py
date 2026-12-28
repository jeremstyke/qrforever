# Images de partage 1200x630 (une par page). Le QR code de l'image ouvre vraiment la page.
import sys, asyncio, os, json, html, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pages_fr import PAGES
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://qrcodegratuit.org"
LIB = open(os.path.join(ROOT, "qr-code-styling.js")).read()
COUL = {  # points, coins, fond de la carte, accent
 "": ("#12151c", "#2f45e0", "#eef1fd", "#2f45e0"),
 "qr-code-wifi": ("#12151c", "#2f45e0", "#e8f0ff", "#2f45e0"),
 "qr-code-menu-restaurant": ("#3b2416", "#b45309", "#fff5e6", "#b45309"),
 "qr-code-avis-google": ("#1a73e8", "#12151c", "#eaf2fe", "#1a73e8"),
 "qr-code-carte-de-visite": ("#12151c", "#0d6e4f", "#eaf7f1", "#0d6e4f"),
 "qr-code-gratuit-sans-inscription": ("#12151c", "#0d8a5f", "#eaf7f1", "#0d8a5f"),
 "qr-code-avec-logo": ("#5a2ca0", "#2f1a5c", "#f3edfc", "#5a2ca0"),
 "qr-code-instagram": ("#c13584", "#833ab4", "#fcebf4", "#c13584"),
 "qr-code-facebook": ("#1877f2", "#1877f2", "#e7f0fd", "#1877f2"),
 "qr-code-whatsapp": ("#128c4a", "#075e54", "#e6f6ec", "#128c4a"),
 "qr-code-youtube": ("#d40000", "#12151c", "#fdeaea", "#d40000"),
 "qr-code-pdf": ("#12151c", "#c2410c", "#fdf0e8", "#c2410c"),
 "qr-code-mariage": ("#7a1f3d", "#7a1f3d", "#fbeff3", "#7a1f3d"),
 "qr-code-google-maps": ("#1a73e8", "#d93025", "#eaf2fe", "#1a73e8"),
 "qr-code-arnaque": ("#1b1d22", "#c62828", "#fdeeee", "#c62828"),
 "qr-code-sms": ("#12151c", "#2f45e0", "#eef1fd", "#2f45e0"),
 "scanner-qr-code": ("#12151c", "#0d8a5f", "#eaf7f1", "#0d8a5f"),
 "qr-code-ia": ("#b3261e", "#4a2208", "#fff1e6", "#b3261e"),
 "qr-code-snapchat": ("#12151c", "#12151c", "#fffbd1", "#8a6d00"),
 "qr-code-texte": ("#1b2330", "#1b2330", "#eef2f7", "#3a4a63"),
 "qr-code-telegram": ("#0d3b5c", "#0d3b5c", "#e3f2fb", "#1f6fa3"),
 "qr-code-discord": ("#23255e", "#23255e", "#ecedfb", "#4a4fc4"),
 "qr-code-google-drive": ("#12151c", "#1a73e8", "#eaf2fe", "#1e8e3e"),
 "qr-code-pinterest": ("#5c0a12", "#5c0a12", "#fdecee", "#b3121f"),
 "qr-code-x-twitter": ("#0f1419", "#0f1419", "#eceff1", "#0f1419"),
 "qr-code-deezer": ("#2a1446", "#2a1446", "#f3ecfd", "#7b3fe4"),
}
SOUS = {
 "qr-code-deezer": "Un morceau, un album ou une playlist en un scan.",
 "qr-code-pinterest": "Votre profil ou un tableau, lisible sans l'application.",
 "qr-code-x-twitter": "Votre profil X en un scan, même sans l'application.",
 "qr-code-google-drive": "Un fichier ou un dossier Drive ouvert en un scan.",
 "qr-code-wifi": "Vos invités se connectent en un scan, sans taper le mot de passe.",
 "qr-code-menu-restaurant": "Votre carte sur les tables, à vos couleurs, sans abonnement.",
 "qr-code-avis-google": "Vos clients laissent un avis Google en un scan.",
 "qr-code-carte-de-visite": "Vos coordonnées ajoutées aux contacts en un scan.",
 "qr-code-gratuit-sans-inscription": "Pas de compte, pas d'abonnement, pas de date d'expiration.",
 "qr-code-avec-logo": "Votre logo au centre, vos couleurs, vos formes.",
 "qr-code-instagram": "Faites scanner votre profil et gagnez des abonnés.",
 "qr-code-facebook": "Vers votre page, votre groupe ou votre événement.",
 "qr-code-whatsapp": "Vos clients vous écrivent sur WhatsApp en un scan.",
 "qr-code-youtube": "Une vidéo, une playlist ou votre chaîne en un scan.",
 "qr-code-pdf": "Menu, catalogue ou notice : votre PDF s'ouvre en un scan.",
 "qr-code-mariage": "Album photo, liste, programme et plan d'accès.",
 "qr-code-google-maps": "Guidez vos clients et invités jusqu'à votre adresse.",
 "qr-code-arnaque": "Repérez un faux QR code avant de scanner.",
 "qr-code-sms": "Un message prêt à envoyer en un scan.",
 "scanner-qr-code": "Avec la caméra ou une image, sans appli, rien n'est envoyé.",
 "qr-code-ia": "Décrivez votre activité, l'IA crée tout le design.",
 "qr-code-snapchat": "Faites-vous ajouter sur Snapchat en un scan.",
 "qr-code-texte": "Un message qui s'affiche au scan, même sans Internet.",
 "qr-code-telegram": "Profil, groupe ou chaîne Telegram en un scan.",
 "qr-code-discord": "Invitez sur votre serveur Discord en un scan.",
}
import base64 as _b64
PANDA = "data:image/webp;base64," + _b64.b64encode(open(os.path.join(ROOT, "img", "panda-tete.webp"), "rb").read()).decode()
def tpl(titre, sous, url, c, en=False, guide=False):
    fg, eye, bg, acc = c
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:{bg};font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#12151c;display:flex;align-items:center;padding:0 70px;gap:60px}}
.t{{flex:1}}.marque{{display:flex;align-items:center;gap:12px;font-weight:800;font-size:30px;margin-bottom:34px}}
.marque img{{width:84px;height:48px;object-fit:contain}}
h1{{font-size:{62 if len(titre)<34 else 52}px;line-height:1.08;letter-spacing:-1.5px;margin-bottom:22px}}p{{font-size:28px;color:#4a5160;line-height:1.35}}
.pills{{display:flex;gap:8px;margin-top:30px;flex-wrap:wrap}}.pills span{{background:#fff;border-radius:999px;padding:8px 15px;font-size:19px;font-weight:700;color:{acc}}}
.dom{{margin-top:26px;font-size:26px;font-weight:800;color:{acc};letter-spacing:-.3px}}
.carte{{background:#fff;border-radius:34px;padding:34px;box-shadow:0 18px 50px rgba(18,21,28,.12)}}</style></head><body>
<div class="t"><div class="marque"><img src="{PANDA}" alt="">{"QR Code Panda" if en else "QR Code Panda"}</div>
<h1>{html.escape(titre)}</h1><p>{html.escape(sous)}</p><div class="pills">{("<span>Guide</span><span>Free QR codes, never expire</span>" if en else "<span>Guide pratique</span><span>QR codes gratuits à vie</span>") if guide else ("<span>Free</span><span>No sign-up</span><span>Never expires</span>" if en else "<span>Gratuit</span><span>Sans inscription</span><span>N'expire jamais</span>")}</div><div class="dom">qrcodegratuit.org</div></div>
<div class="carte"><div id="qr"></div></div>
<script>{LIB}</script><script>
new QRCodeStyling({{width:400,height:400,type:"canvas",margin:0,data:{json.dumps(url)},qrOptions:{{errorCorrectionLevel:"M"}},
dotsOptions:{{type:"rounded",color:"{fg}"}},cornersSquareOptions:{{type:"extra-rounded",color:"{eye}"}},cornersDotOptions:{{type:"dot",color:"{eye}"}},backgroundOptions:{{color:"#ffffff"}}}}).append(document.getElementById("qr"));
</script></body></html>"""
async def main():
    os.makedirs(os.path.join(ROOT, "og"), exist_ok=True)
    items = [("", "Générateur de QR code gratuit", "Personnalisable, avec logo et couleurs. Sans inscription.")]
    for p in PAGES:
        items.append((p["slug"], p["nav"], SOUS.get(p["slug"], "À vos couleurs, avec votre logo.")))
    sys.path.insert(0, ROOT)
    from pages_en import PAGES_EN
    SOUS_EN = {"wifi-qr-code": "Guests join your Wi-Fi in one scan, no password typing.", "restaurant-menu-qr-code": "Your menu on every phone, from the table.", "google-review-qr-code": "More Google reviews in one scan.", "business-card-qr-code": "Save your contact in one scan.", "free-qr-code-no-sign-up": "No account, no trial, no expiry.", "qr-code-with-logo": "Your logo in the center, still readable.", "instagram-qr-code": "Get followers in one scan.", "facebook-qr-code": "Your page or group in one scan.", "whatsapp-qr-code": "A WhatsApp chat in one scan.", "youtube-qr-code": "Your video or channel in one scan.", "pdf-qr-code": "Open a document in one scan.", "wedding-qr-code": "Photos, registry and schedule.", "google-maps-qr-code": "Directions to your door.", "qr-code-scam": "Spot a fake QR code before you scan.", "sms-qr-code": "A text ready to send in one scan.", "qr-code-scanner": "With your camera or an image, no app, nothing uploaded.", "ai-qr-code": "Describe your logo, AI draws it and matches the colors."}
    items_en = [("", "Free QR code generator", "Custom colors and logo. No sign-up, never expires.", "")]
    for p in PAGES_EN:
        items_en.append((p["slug"], p["nav"], SOUS_EN.get(p["slug"], "Your colors, your logo."), p["fr"]))
    # Guides : une image par guide (FR et EN), sous-titre = champ "og" du guide, sinon début de la description
    from guides_fr import GUIDES
    from guides_en import GUIDES_EN
    def court(g):
        t = g.get("og") or re.split(r"[:?.!]", g["desc"])[0].strip()
        return t if len(t) <= 90 else t[:87].rsplit(" ", 1)[0] + "..."
    guides = [("guide-" + g["slug"], g["nav"], court(g), DOMAIN + "/guides/" + g["slug"] + "/", False) for g in GUIDES]
    guides += [("en-guide-" + g["slug"], g["nav"], court(g), DOMAIN + "/en/guides/" + g["slug"] + "/", True) for g in GUIDES_EN]
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": 1200, "height": 630})
        for slug, titre, sous in items:
            url = DOMAIN + "/" + (slug + "/" if slug else "")
            await pg.set_content(tpl(titre, sous, url, COUL.get(slug, COUL[""])))
            await pg.wait_for_timeout(250)
            await pg.screenshot(path=os.path.join(ROOT, "og", (slug or "accueil") + ".jpg"), type="jpeg", quality=88)
        for slug, titre, sous, fr in items_en:
            url = DOMAIN + "/en/" + (slug + "/" if slug else "")
            await pg.set_content(tpl(titre, sous, url, COUL.get(fr, COUL[""]), en=True))
            await pg.wait_for_timeout(250)
            await pg.screenshot(path=os.path.join(ROOT, "og", "en-" + (slug or "accueil") + ".jpg"), type="jpeg", quality=88)
        for nom, titre, sous, url, en in guides:
            await pg.set_content(tpl(titre, sous, url, COUL[""], en=en, guide=True))
            await pg.wait_for_timeout(250)
            await pg.screenshot(path=os.path.join(ROOT, "og", nom + ".jpg"), type="jpeg", quality=88)
        await b.close()
    print(len(items) + len(items_en), "images")
asyncio.run(main())
