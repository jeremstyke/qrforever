# Génère les pages FR et EN de QR Forever. Lancer : python3 build.py
import os, json

DOMAIN = "https://qrcodegratuit.org"
LANGS = ["fr"]  # 8 déc 2026 : site en français seulement ; la version anglaise est gardée ici pour plus tard
ROOT = os.path.dirname(os.path.abspath(__file__))

L = {
 "en": dict(
  pre="", other="fr/", other_label="Français", file="index.html",
  title="Free QR Code Generator, customizable, never expires | QR Code Gratuit",
  desc="Create a free QR code with your colors and logo. No sign-up, no subscription, and your QR code works forever. Link, Wi-Fi, contact card, SMS, email.",
  h1="Free QR code generator. Custom design, no sign-up, never expires.",
  lead="Make a QR code with your own colors, shapes and logo in seconds. Download it in high quality. It is free today, free tomorrow, and it never stops working.",
  promise=["100% free", "No sign-up", "Never expires", "Logo and colors free", "Nothing leaves your device"],
  tabs=[("url","Link"),("text","Text"),("wifi","Wi-Fi"),("vcard","Contact"),("email","Email"),("sms","SMS"),("tel","Phone")],
  f=dict(url="Website or link", url_ph="example.com", utm="Track visits in your analytics (UTM)", utm_help="Adds tags to your link so visits from this QR code show up in Google Analytics, Shopify, Wix and others.", campaign="Campaign name", campaign_ph="e.g. christmas-flyer", source="Source", medium="Medium", text="Your text", text_ph="Type any text", ssid="Network name (SSID)", sec="Security", nopass="None", pass_="Password", hidden="Hidden network",
    first="First name", last="Last name", org="Company", tel="Phone", mail="Email", site="Website", to="Send to", subj="Subject", body="Message", smsnum="Phone number", smsmsg="Message", telnum="Phone number"),
  design="Design", colors="Colors", dots="Dots", eye="Corner color", bg="Background", grad="Gradient", fg2="Second color", transp="Transparent background",
  shape_dots="Dot shape", shape_eye="Corner shape", shape_eyedot="Corner center",
  opts_dots=[("square","Square"),("dots","Dots"),("rounded","Rounded"),("extra-rounded","Extra rounded"),("classy","Classy"),("classy-rounded","Classy rounded")],
  opts_eye=[("square","Square"),("extra-rounded","Rounded"),("dot","Circle")], opts_eyedot=[("square","Square"),("dot","Dot")],
  logo="Logo in the center", logo_x="Remove logo", frame="Caption under the code", cap_ph="Scan me", presets="Quick colors",
  dl_png="Download PNG (HD)", dl_svg="Download SVG (print)", cp="Copy image",
  test="Always test your code with your phone camera before printing.",
  alert="", empty="Type something to create your QR code.",
  body="""
<section class="texte">
<h2>A QR code that never stops working</h2>
<p>Many QR code sites create a "dynamic" code that sends people through their own server. After a free trial, often 14 days, the code stops working until you pay a subscription. Flyers, menus and business cards that are already printed become useless.</p>
<p>QR Forever creates <b>static QR codes</b>: your link or text is written inside the code itself. It does not depend on any server, not even ours. If this website disappeared tomorrow, your QR code would still work.</p>
<table class="compare"><thead><tr><th></th><th>QR Code Gratuit</th><th>Many other sites</th></tr></thead><tbody>
<tr><td>Price</td><td>Free, forever</td><td>Free trial, then subscription</td></tr>
<tr><td>Sign-up</td><td>None</td><td>Account required</td></tr>
<tr><td>Expiry</td><td>Never</td><td>Code stops after the trial</td></tr>
<tr><td>Logo, colors, shapes</td><td>Free</td><td>Often paid</td></tr>
<tr><td>Your data</td><td>Stays on your device</td><td>Goes through their servers</td></tr></tbody></table>
<h2>How to make your QR code</h2>
<ol><li><b>Choose the type</b>: link, text, Wi-Fi, contact card, email, SMS or phone.</li>
<li><b>Fill in the fields.</b> The preview updates as you type.</li>
<li><b>Customize it</b>: colors, gradient, dot shape, corners, your logo and a caption like "Scan me".</li>
<li><b>Download</b> a high-resolution PNG for screens and documents, or an SVG for print at any size.</li></ol>
<h2>Tips for a QR code that scans every time</h2>
<ul><li>Keep <b>dark dots on a light background</b>. Light dots on a dark background fail on many phones.</li>
<li>Printed size: at least <b>2 cm (0.8 in)</b> wide, and larger if people scan from far away.</li>
<li>A logo is fine: we automatically raise the code's error correction so it stays readable. Test it anyway.</li>
<li>Short links make simpler codes that scan faster.</li></ul>
<h2>Questions</h2><div class="faq">
<details><summary>Is it really free?</summary><p>Yes. Every feature is free, including the logo, colors and high-resolution downloads. There is no paid plan and no hidden limit. The site is funded by ads.</p></details>
<details><summary>Will my QR code expire?</summary><p>No. It is a static QR code: the content is stored in the code itself, so it works as long as the link or text inside it is valid.</p></details>
<details><summary>Can I change the link after printing?</summary><p>No, that is the trade-off of a code that never expires. To change the destination, create a new code. Tip: point to a page you control, so you can change what is on it.</p></details>
<details><summary>Do you store my data or my logo?</summary><p>No. The QR code is created in your browser. Your text, Wi-Fi password and logo never leave your device.</p></details>
<details><summary>Can I use it for business?</summary><p>Yes, for menus, flyers, packaging, business cards and events, with no attribution required.</p></details>
</div></section>""",
  foot='Free QR code generator. Made in France. <a href="legal/">Legal notice</a> · <a href="fr/">Version française</a>',
 ),
 "fr": dict(
  pre="", other="", other_label="", file="index.html",
  title="Générateur de QR code gratuit, personnalisable, sans limite | QR Code Gratuit",
  desc="Créez un QR code gratuit avec vos couleurs et votre logo. Sans inscription, sans abonnement, et votre QR code marche pour toujours. Lien, Wi-Fi, contact, SMS, e-mail.",
  h1="QR code gratuit, personnalisable, sans inscription, qui ne s'arrête jamais.",
  lead="Créez un QR code à vos couleurs, avec vos formes et votre logo, en quelques secondes. Téléchargez-le en haute qualité. Gratuit aujourd'hui, gratuit demain, et il marche pour toujours.",
  promise=["100 % gratuit", "Sans inscription", "N'expire jamais", "Logo et couleurs offerts", "Rien ne quitte votre appareil"],
  tabs=[("url","Lien"),("text","Texte"),("wifi","Wi-Fi"),("vcard","Contact"),("email","E-mail"),("sms","SMS"),("tel","Téléphone")],
  f=dict(url="Site ou lien", url_ph="exemple.fr", utm="Suivre les visites dans vos statistiques (UTM)", utm_help="Ajoute des étiquettes à votre lien pour voir les visites venues de ce QR code dans Google Analytics, Shopify, Wix et les autres.", campaign="Nom de la campagne", campaign_ph="ex. flyer-noel", source="Source", medium="Support", text="Votre texte", text_ph="Écrivez un texte", ssid="Nom du réseau (SSID)", sec="Sécurité", nopass="Aucune", pass_="Mot de passe", hidden="Réseau masqué",
    first="Prénom", last="Nom", org="Entreprise", tel="Téléphone", mail="E-mail", site="Site web", to="Destinataire", subj="Objet", body="Message", smsnum="Numéro", smsmsg="Message", telnum="Numéro"),
  design="Personnalisation", colors="Couleurs", dots="Points", eye="Coins", bg="Fond", grad="Dégradé", fg2="Deuxième couleur", transp="Fond transparent",
  shape_dots="Forme des points", shape_eye="Forme des coins", shape_eyedot="Centre des coins",
  opts_dots=[("square","Carrés"),("dots","Ronds"),("rounded","Arrondis"),("extra-rounded","Très arrondis"),("classy","Élégants"),("classy-rounded","Élégants arrondis")],
  opts_eye=[("square","Carrés"),("extra-rounded","Arrondis"),("dot","Cercles")], opts_eyedot=[("square","Carré"),("dot","Rond")],
  logo="Logo au centre", logo_x="Retirer le logo", frame="Légende sous le code", cap_ph="Scannez-moi", presets="Couleurs rapides",
  dl_png="Télécharger en PNG (HD)", dl_svg="Télécharger en SVG (impression)", cp="Copier l'image",
  test="Testez toujours votre code avec l'appareil photo de votre téléphone avant d'imprimer.",
  alert="", empty="Écrivez quelque chose pour créer votre QR code.",
  body="""
<section class="texte">
<h2>Un QR code qui ne s'arrête jamais</h2>
<p>Beaucoup de sites de QR code créent un code « dynamique » qui fait passer les gens par leur propre serveur. Après un essai gratuit, souvent de 14 jours, le code arrête de marcher tant que vous ne payez pas un abonnement. Les flyers, menus et cartes de visite déjà imprimés deviennent inutiles.</p>
<p>QR Code Gratuit crée des <b>QR codes statiques</b> : votre lien ou votre texte est écrit dans le code lui-même. Il ne dépend d'aucun serveur, pas même du nôtre. Si ce site disparaissait demain, votre QR code marcherait toujours.</p>
<table class="compare"><thead><tr><th></th><th>QR Code Gratuit</th><th>Beaucoup d'autres sites</th></tr></thead><tbody>
<tr><td>Prix</td><td>Gratuit, pour toujours</td><td>Essai gratuit, puis abonnement</td></tr>
<tr><td>Inscription</td><td>Aucune</td><td>Compte obligatoire</td></tr>
<tr><td>Expiration</td><td>Jamais</td><td>Le code s'arrête après l'essai</td></tr>
<tr><td>Logo, couleurs, formes</td><td>Gratuits</td><td>Souvent payants</td></tr>
<tr><td>Vos données</td><td>Restent sur votre appareil</td><td>Passent par leurs serveurs</td></tr></tbody></table>
<h2>Comment créer votre QR code</h2>
<ol><li><b>Choisissez le type</b> : lien, texte, Wi-Fi, carte de contact, e-mail, SMS ou téléphone.</li>
<li><b>Remplissez les champs.</b> L'aperçu se met à jour pendant que vous écrivez.</li>
<li><b>Personnalisez-le</b> : couleurs, dégradé, forme des points, coins, votre logo et une légende comme « Scannez-moi ».</li>
<li><b>Téléchargez</b> un PNG haute définition pour l'écran et les documents, ou un SVG pour imprimer à n'importe quelle taille.</li></ol>
<h2>Conseils pour un QR code qui se scanne à tous les coups</h2>
<ul><li>Gardez des <b>points foncés sur un fond clair</b>. Des points clairs sur fond foncé ne passent pas sur beaucoup de téléphones.</li>
<li>Taille imprimée : au moins <b>2 cm</b> de large, et plus si on le scanne de loin.</li>
<li>Un logo, c'est possible : nous augmentons automatiquement la correction d'erreurs du code pour qu'il reste lisible. Testez-le quand même.</li>
<li>Un lien court donne un code plus simple, qui se lit plus vite.</li></ul>
<h2>Questions fréquentes</h2><div class="faq">
<details><summary>C'est vraiment gratuit ?</summary><p>Oui. Toutes les fonctions sont gratuites, y compris le logo, les couleurs et les téléchargements en haute définition. Il n'y a pas d'offre payante ni de limite cachée. Le site se finance par la publicité.</p></details>
<details><summary>Mon QR code va-t-il expirer ?</summary><p>Non. C'est un QR code statique : le contenu est enregistré dans le code lui-même, il marche tant que le lien ou le texte qu'il contient est valable.</p></details>
<details><summary>Puis-je changer le lien après l'impression ?</summary><p>Non, c'est la contrepartie d'un code qui n'expire jamais. Pour changer de destination, créez un nouveau code. Astuce : faites-le pointer vers une page que vous gérez, dont vous pourrez changer le contenu.</p></details>
<details><summary>Gardez-vous mes données ou mon logo ?</summary><p>Non. Le QR code est créé dans votre navigateur. Votre texte, votre mot de passe Wi-Fi et votre logo ne quittent jamais votre appareil.</p></details>
<details><summary>Puis-je l'utiliser pour mon entreprise ?</summary><p>Oui, pour des menus, flyers, emballages, cartes de visite ou événements, sans mention obligatoire.</p></details>
</div></section>""",
  foot='Générateur de QR code gratuit. Fait en France. <a href="/guides/">Guides</a> · <a href="/mentions-legales/">Mentions légales</a>',
 ),
}

def champ(id_, lab, typ="text", ph="", extra=""):
    return f'<div><label for="{id_}">{lab}</label><input id="{id_}" type="{typ}" placeholder="{ph}" autocomplete="off" {extra}></div>'

import html as _h
from pages_fr import PAGES
from guides_fr import GUIDES

# Usages proposés comme onglets (type lien avec aide adaptée) : clé, nom, page guide, texte du champ, exemple
USAGES = [
 ("pdf", "PDF", "qr-code-pdf", "Lien de votre PDF", "drive.google.com/..."),
 ("menu", "Menu", "qr-code-menu-restaurant", "Lien de votre menu en ligne", "monresto.fr/menu"),
 ("avis", "Avis Google", "qr-code-avis-google", "Lien d'avis de votre fiche Google", "g.page/r/.../review"),
 ("instagram", "Instagram", "qr-code-instagram", "Lien de votre profil Instagram", "instagram.com/votre-compte"),
 ("facebook", "Facebook", "qr-code-facebook", "Lien de votre page Facebook", "facebook.com/votre-page"),
 ("whatsapp", "WhatsApp", "qr-code-whatsapp", "Lien WhatsApp (wa.me + votre numéro)", "wa.me/33612345678"),
 ("youtube", "YouTube", "qr-code-youtube", "Lien de votre chaîne ou vidéo", "youtube.com/@votre-chaine"),
 ("maps", "Google Maps", "qr-code-google-maps", "Lien Google Maps de votre adresse", "maps.app.goo.gl/..."),
 ("mariage", "Mariage", "qr-code-mariage", "Lien de votre album, site ou liste", "monmariage.fr"),
]
USAGE_SLUG = {u[2]: u[0] for u in USAGES}

def autres(courant, pre):
    """Plan compact en bas de page : liens courts sur 2 colonnes (maillage interne sans prendre de place)."""
    court = lambda n: (lambda t: t[:1].upper() + t[1:])(n.replace("QR code ", "").strip())
    li = "".join(f'<li><a href="/{x["slug"]}/">{court(x["nav"])}</a></li>' for x in PAGES if x["slug"] != courant)
    acc = '' if courant is None else '<li><a href="/">Générateur</a></li>'
    gl = "".join(f'<li><a href="/guides/{g["slug"]}/">{g["nav"]}</a></li>' for g in GUIDES if g["slug"] != courant)
    return (f'<nav class="plan" aria-label="Plan du site"><div><p class="plan-t">QR codes gratuits</p><ul>{acc}{li}</ul></div>'
            f'<div><p class="plan-t">Guides</p><ul>{gl}<li><a href="/guides/">Tous les guides</a></li></ul></div></nav>')

def faq_html(faq):
    return '<h2>Questions fréquentes</h2><div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q, r in faq) + '</div>'

def plier(h):
    """Sections h2 en accordeons : texte present dans le HTML (SEO), page courte a l'ecran."""
    import re as _re
    encart = ""
    k = h.find('<aside class="encart">')
    if k >= 0:
        e = h.find('</aside>', k) + 8
        encart = h[k:e]; h = h[:k] + h[e:]
    parts = _re.split(r'(?=<h2>)', h)
    out = [parts[0]] if not parts[0].lstrip().startswith('<h2>') else []
    n = 0
    for x in parts:
        if not x.lstrip().startswith('<h2>'): continue
        m = _re.match(r'\s*<h2>(.*?)</h2>(.*)', x, _re.S)
        t, c = m.group(1), m.group(2)
        if t.startswith('Questions fréquentes') or t.startswith('Frequently'):
            out.append(x); continue
        out.append(f'<details class="bloc"><summary><h2>{t}</h2></summary>{c}</details>')
        n += 1
    return "".join(out) + encart

def page(lg, cfg=None):
    d = dict(L[lg]); f = d["f"]; p = d["pre"]
    canon = DOMAIN + "/"
    start = ""
    if cfg:
        p = "../"; d["pre"] = p; canon = DOMAIN + "/" + cfg["slug"] + "/"
        d["title"] = cfg["title"] + " | QR Code Gratuit" if "QR Code Gratuit" not in cfg["title"] else cfg["title"]
        d["desc"], d["h1"], d["lead"] = cfg["desc"], cfg["h1"], cfg["lead"]
        d["body"] = '<section class="texte">' + plier(cfg["body"]) + faq_html(cfg["faq"]) + '</section>' + autres(cfg["slug"], p)
        start = f' data-start="{cfg["type"]}" data-usage="{USAGE_SLUG.get(cfg["slug"], "")}" data-cap="{_h.escape(cfg["cap"])}"'
    else:
        d["body"] = plier(d["body"]) + autres(None, p)
    alt = f'<link rel="canonical" href="{canon}"><meta property="og:url" content="{canon}"><meta property="og:locale" content="fr_FR">'
    ld = {"@context":"https://schema.org","@type":"WebApplication","name":"QR Code Gratuit","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","inLanguage":lg,
          "offers":{"@type":"Offer","price":"0","priceCurrency":"EUR" if lg=="fr" else "USD"},"description":d["desc"]}
    ld["url"] = canon
    if cfg:
        ld = [ld, {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q, r in cfg["faq"]]}]
    base = dict(d["tabs"])
    ordre = [("url", base["url"], None)]
    if lg == "fr":
        ordre += [("url", u[1], u) for u in USAGES[:1]]
    ordre += [("wifi", base["wifi"], None), ("vcard", base["vcard"], None)]
    if lg == "fr":
        ordre += [("url", u[1], u) for u in USAGES[1:]]
    ordre += [(k, base[k], None) for k in ("text", "email", "sms", "tel")]
    def bouton(i, k, n, u):
        extra = f' data-u="{u[0]}" data-lab="{_h.escape(u[3])}" data-ph="{_h.escape(u[4])}" data-aide="{p}{u[2]}/"' if u else ''
        return f'<button type="button" role="tab" data-type="{k}"{extra} aria-selected="{"true" if i==0 else "false"}">{n}</button>'
    tabs = "".join(bouton(i, k, n, u) for i, (k, n, u) in enumerate(ordre))
    opt = lambda l, sel=None: "".join(f'<option value="{k}"{" selected" if k==sel else ""}>{n}</option>' for k,n in l)
    presets = [("#12151c","#12151c","#ffffff"),("#2f45e0","#12151c","#ffffff"),("#0d6e4f","#0d6e4f","#f1fbf6"),("#7a1f3d","#7a1f3d","#fff6f8"),("#5a2ca0","#2f1a5c","#ffffff"),("#b45309","#7c2d12","#fffbeb")]
    pre_html = "".join(f'<button type="button" data-preset="{a},{b},{c}" style="background:linear-gradient(135deg,{a} 50%,{c} 50%)" aria-label="{a}"></button>' for a,b,c in presets)
    return f"""<!DOCTYPE html>
<html lang="{lg}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="TYVZ0k2MBKutA2FajW3-w9R1F3opPdxbicUhLvXKTuQ">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8638687738606649" crossorigin="anonymous"></script>
<title>{d['title']}</title><meta name="description" content="{d['desc']}">
{alt}<meta property="og:title" content="{d['title']}"><meta property="og:description" content="{d['desc']}"><meta property="og:type" content="website"><meta property="og:image" content="{DOMAIN}/og/{(cfg["slug"] if cfg else "accueil")}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:site_name" content="QR Code Gratuit"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{DOMAIN}/og/{(cfg["slug"] if cfg else "accueil")}.jpg">
<meta name="theme-color" content="#ffffff"><link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{p}style.css?v=1796748954">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body{start}>
<header class="top"><div class="wrap"><a class="logo" href="{p if p else './'}"><i><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b></i><span class="nom">QR Code Gratuit<small>qrcodegratuit.org</small></span></a>{('<a class="lang" href="'+d['other']+'">'+d['other_label']+'</a>') if d['other_label'] else ''}</div></header>
<main class="wrap">
<div class="hero"><h1>{d['h1']}</h1><p class="lead">{d['lead']}</p>
<ul class="promesse">{''.join(f'<li>{x}</li>' for x in d['promise'])}</ul></div>
<div class="outil">
<div>
<div class="carte">
<div class="onglets" role="tablist">{tabs}</div>
<div data-panel="url"><label for="f-url">{f['url']}</label><input id="f-url" type="url" inputmode="url" placeholder="{f['url_ph']}" autocomplete="off"><p class="petit" id="u-aide" hidden style="margin:6px 0 0"><a id="u-aide-a" href="#">Comment trouver ce lien ?</a></p>
<div id="reseau" class="reseau" hidden><span>Lien <b id="reseau-nom"></b> détecté.</span> <button type="button" class="btn s" id="reseau-ok">Appliquer le style</button><p class="petit" style="margin:6px 0 0">Couleurs de la plateforme et légende adaptée. Pour ajouter son logo, importez-le dans « Logo au centre » (utilisez le logo officiel fourni par la plateforme).</p></div>
<label class="chk"><input id="u-on" type="checkbox"> {f['utm']}</label>
<div id="u-box" hidden><p class="petit" style="margin:6px 0 0">{f['utm_help']}</p>{champ('u-camp', f['campaign'], ph=f['campaign_ph'])}<div class="deux">{champ('u-src', f['source'], ph='qrcode', extra='value="qrcode"')}{champ('u-med', f['medium'], ph='qr', extra='value="qr"')}</div><p class="petit" id="u-prev" style="word-break:break-all;margin:8px 0 0"></p></div></div>
<div data-panel="text" hidden><label for="f-text">{f['text']}</label><textarea id="f-text" placeholder="{f['text_ph']}"></textarea></div>
<div data-panel="wifi" hidden>{champ('f-ssid', f['ssid'])}
<div class="deux"><div><label for="f-sec">{f['sec']}</label><select id="f-sec"><option value="WPA">WPA / WPA2 / WPA3</option><option value="WEP">WEP</option><option value="nopass">{f['nopass']}</option></select></div>{champ('f-pass', f['pass_'])}</div>
<label class="chk"><input id="f-hidden" type="checkbox"> {f['hidden']}</label></div>
<div data-panel="vcard" hidden><div class="deux">{champ('f-first', f['first'])}{champ('f-last', f['last'])}</div>{champ('f-org', f['org'])}<div class="deux">{champ('f-tel', f['tel'], 'tel')}{champ('f-mail', f['mail'], 'email')}</div>{champ('f-site', f['site'], 'url')}</div>
<div data-panel="email" hidden>{champ('f-to', f['to'], 'email')}{champ('f-subj', f['subj'])}<label for="f-body">{f['body']}</label><textarea id="f-body"></textarea></div>
<div data-panel="sms" hidden>{champ('f-smsnum', f['smsnum'], 'tel')}<label for="f-smsmsg">{f['smsmsg']}</label><textarea id="f-smsmsg"></textarea></div>
<div data-panel="tel" hidden>{champ('f-telnum', f['telnum'], 'tel')}</div>
</div>
<div class="carte" style="margin-top:14px">
<h2 class="sous" style="margin-top:0">{d['design']}</h2>
<p class="petit" style="margin:2px 0 0">{d['presets']}</p><div class="presets">{pre_html}</div>
<details class="plus" id="plus"><summary>Plus d'options : couleurs, formes, logo, légende</summary>
<div class="reglages">
<div><label for="c-fg">{d['dots']}</label><div class="couleur"><input id="c-fg" type="color" value="#12151c"></div></div>
<div><label for="c-eye">{d['eye']}</label><div class="couleur"><input id="c-eye" type="color" value="#12151c"></div></div>
<div><label for="c-bg">{d['bg']}</label><div class="couleur"><input id="c-bg" type="color" value="#ffffff"></div></div>
<div hidden><label for="c-fg2">{d['fg2']}</label><div class="couleur"><input id="c-fg2" type="color" value="#2f45e0"></div></div>
</div>
<label class="chk"><input id="c-grad" type="checkbox"> {d['grad']}</label>
<label class="chk"><input id="c-transp" type="checkbox"> {d['transp']}</label>
<div class="reglages" style="margin-top:6px">
<div><label for="s-dots">{d['shape_dots']}</label><select id="s-dots">{opt(d['opts_dots'],'rounded')}</select></div>
<div><label for="s-eye">{d['shape_eye']}</label><select id="s-eye">{opt(d['opts_eye'],'extra-rounded')}</select></div>
<div><label for="s-eyedot">{d['shape_eyedot']}</label><select id="s-eyedot">{opt(d['opts_eyedot'])}</select></div>
</div>
<label for="logo">{d['logo']}</label><input id="logo" type="file" accept="image/png,image/jpeg,image/svg+xml,image/webp">
<button type="button" class="btn s" id="logo-x" hidden style="margin-top:8px;padding:8px 12px;font-size:14px">{d['logo_x']}</button>
<label class="chk"><input id="t-on" type="checkbox"> {d['frame']}</label>
<input id="t-cap" type="text" maxlength="28" placeholder="{d['cap_ph']}" style="margin-top:8px">
</details>
</div>
</div>
<aside class="apercu"><div class="sticker">
<div id="qr" aria-label="QR code"></div><p id="legende" hidden></p>
<p id="vide">{d['empty']}</p><p id="alerte" hidden></p>
<div id="btns"><button type="button" class="btn" id="dl-png">{d['dl_png']}</button><button type="button" class="btn s" id="dl-svg">{d['dl_svg']}</button><button type="button" class="btn s" id="cp-png" hidden>{d['cp']}</button></div>
<p class="test">{d['test']}</p></div></aside>
</div>
{d['body']}
</main>
<footer><div class="wrap">{d['foot']}</div></footer>
<script src="{p}track.js" defer></script><script src="{p}qr-code-styling.js"></script><script src="{p}app.js?v=1796748954"></script>
</body></html>
"""

def entete(title, desc, canon, og, ld, pre="/"):
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="TYVZ0k2MBKutA2FajW3-w9R1F3opPdxbicUhLvXKTuQ">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8638687738606649" crossorigin="anonymous"></script>
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="article"><meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/og/{og}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:site_name" content="QR Code Gratuit"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css?v=1796748954">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
<header class="top"><div class="wrap"><a class="logo" href="/"><i><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b></i><span class="nom">QR Code Gratuit<small>qrcodegratuit.org</small></span></a></div></header>
"""

def pied():
    return f"""<footer><div class="wrap">{L['fr']['foot']}</div></footer>
<script src="/track.js" defer></script>
</body></html>
"""

CTA = '<div class="cta-guide"><p><b>Créez votre QR code gratuit</b> : lien, PDF, Wi-Fi, contact, avec vos couleurs et votre logo. Sans compte, il n\'expire jamais.</p><a class="btn" href="/">Créer mon QR code</a></div>'

def date_fr(d):
    mois = ["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"]
    a, m, j = d.split("-"); return f"{int(j)} {mois[int(m)-1]} {a}"

def guide_page(g):
    canon = f"{DOMAIN}/guides/{g['slug']}/"
    ld = [{"@context":"https://schema.org","@type":"Article","headline":g["title"],"description":g["desc"],"datePublished":g["date"],"dateModified":g["date"],"inLanguage":"fr","mainEntityOfPage":canon,"image":f"{DOMAIN}/og/accueil.jpg","author":{"@type":"Person","name":"Jérémy Dacier-Jury"},"publisher":{"@type":"Organization","name":"QR Code Gratuit","url":DOMAIN+"/"}},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q, r in g["faq"]]},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"QR Code Gratuit","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":"Guides","item":DOMAIN+"/guides/"},{"@type":"ListItem","position":3,"name":g["nav"],"item":canon}]}]
    autres_g = "".join(f'<li><a href="/guides/{x["slug"]}/">{x["nav"]}</a></li>' for x in GUIDES if x["slug"] != g["slug"])
    return entete(g["title"], g["desc"], canon, "accueil", ld) + f"""<main class="wrap article">
<nav class="ariane"><a href="/">Accueil</a> › <a href="/guides/">Guides</a></nav>
<h1>{g['h1']}</h1><p class="date">Mis à jour le {date_fr(g['date'])}</p>
<p class="lead">{g['lead']}</p>
{CTA}
<section class="texte">{g['body']}{faq_html(g['faq'])}</section>
{CTA}
{autres(g['slug'], '/')}
</main>
""" + pied()

def guides_index():
    canon = f"{DOMAIN}/guides/"
    ld = {"@context":"https://schema.org","@type":"CollectionPage","name":"Guides QR code","url":canon,"inLanguage":"fr"}
    li = "".join(f'<li><a href="/guides/{g["slug"]}/"><b>{g["nav"]}</b></a><br><span class="petit">{g["desc"]}</span></li>' for g in sorted(GUIDES, key=lambda x: x["date"], reverse=True))
    return entete("Guides QR code : conseils, comparatifs et problèmes courants | QR Code Gratuit", "Tous nos guides pour créer, imprimer et dépanner un QR code, et comparer les générateurs gratuits.", canon, "accueil", ld) + f"""<main class="wrap article">
<nav class="ariane"><a href="/">Accueil</a> › Guides</nav>
<h1>Guides QR code</h1><p class="lead">Conseils pratiques, comparatifs honnêtes et solutions aux problèmes courants.</p>
<ul class="liste-guides">{li}</ul>
{CTA}
</main>
""" + pied()

LEGAL = {
 "mentions-legales/index.html": ("fr", "Mentions légales | QR Code Gratuit", "../", """<h1>Mentions légales</h1>
<h2>Éditeur</h2><p>Jérémy Dacier-Jury, particulier (site édité à titre non professionnel), 9 passage des Tisserands, 38790 Charantonnay, France. Contact : contact@pdfdemarches.fr. Directeur de la publication : Jérémy Dacier-Jury.</p>
<h2>Hébergement</h2><p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
<h2>Vos données</h2><p>Les QR codes sont créés entièrement dans votre navigateur. Les textes, liens, mots de passe Wi-Fi et logos que vous saisissez ne nous sont pas envoyés et ne sont enregistrés nulle part. Il n'y a pas de compte utilisateur.</p><h2>Mesure d'audience</h2><p>Nous comptons de façon anonyme les pages vues, le temps passé et le nombre de QR codes téléchargés (avec leur type, par exemple « lien » ou « Wi-Fi », et les options utilisées). Le contenu de vos QR codes n'est jamais transmis. Aucun cookie n'est utilisé : un identifiant aléatoire est gardé sur votre appareil pour ne pas compter deux fois la même visite.</p>
<h2>Responsabilité</h2><p>Les QR codes sont fournis tels quels. Testez chaque code avant de l'imprimer ou de le diffuser. La bibliothèque qui dessine les codes est qr-code-styling (licence MIT).</p>""", ""),
}

def legal(path, lg, title, pre, body, other):
    home = pre
    return f"""<!DOCTYPE html><html lang="{lg}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="robots" content="noindex"><link rel="icon" href="{pre}favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{pre}style.css?v=1796748954"><script src="{pre}track.js" defer></script></head><body>
<header class="top"><div class="wrap"><a class="logo" href="{home}"><i><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b><b></b></i><span class="nom">QR Code Gratuit<small>qrcodegratuit.org</small></span></a></div></header>
<main class="wrap"><section class="texte" style="margin-top:24px">{body}</section></main></body></html>
"""

def w(rel, s):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p) or ROOT, exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

for lg in LANGS: w(L[lg]["file"], page(lg))
for c in PAGES: w(c["slug"] + "/index.html", page("fr", c))
for g in GUIDES: w(f"guides/{g['slug']}/index.html", guide_page(g))
w("guides/index.html", guides_index())
for path, (lg, t, pre, body, other) in LEGAL.items(): w(path, legal(path, lg, t, pre, body, other))
w("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="5" fill="#fff"/><g fill="#12151c"><rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/></g><rect x="14" y="14" width="3" height="3" fill="#2f45e0"/><rect x="18" y="18" width="3" height="3" fill="#2f45e0"/><rect x="18" y="14" width="3" height="3" fill="#12151c"/></svg>')
w("404.html", legal("404.html", "fr", "Page introuvable | QR Code Gratuit", "/", '<h1>Page introuvable</h1><p><a href="/">Créer un QR code gratuit</a></p>', ""))
w(".nojekyll", "")
w("ads.txt", "google.com, pub-8638687738606649, DIRECT, f08c47fec0942fa0\n")
w("robots.txt", "User-agent: *\nAllow: /\n" + (f"Sitemap: {DOMAIN}/sitemap.xml\n" if DOMAIN else ""))
if DOMAIN:
    w("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{DOMAIN}/</loc></url>' + "".join(f'<url><loc>{DOMAIN}/{c["slug"]}/</loc></url>' for c in PAGES) + f'<url><loc>{DOMAIN}/guides/</loc></url>' + "".join(f'<url><loc>{DOMAIN}/guides/{g["slug"]}/</loc><lastmod>{g["date"]}</lastmod></url>' for g in GUIDES) + '</urlset>\n')
print("ok")
