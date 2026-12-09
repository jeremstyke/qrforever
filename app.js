/* QR Forever : tout se passe dans le navigateur. Rien n'est envoyé à un serveur. */
(function () {
  "use strict";
  var L = window.QR_UI ? "en" : (document.documentElement.lang === "fr" ? "fr" : "en"); // interface traduite (i18n.js) : messages en anglais
  var T = {
    fr: { scan: "Scannez-moi", low: "Contraste faible : certains téléphones risquent de ne pas lire ce code. Gardez des points foncés sur fond clair.",
      empty: "Écrivez quelque chose pour créer votre QR code.", copied: "Image copiée", logoBig: "Image trop lourde (5 Mo maximum).", file: "qr-code" },
    en: { scan: "Scan me", low: "Low contrast: some phones may not read this code. Keep dark dots on a light background.",
      empty: "Type something to create your QR code.", copied: "Image copied", logoBig: "Image too large (5 MB max).", file: "qr-code" }
  }[L];
  function $(id) { return document.getElementById(id); }
  function v(id) { var e = $(id); return e ? e.value.trim() : ""; }
  function esc(s) { return String(s).replace(/([\\;,:"])/g, "\\$1"); }

  var type = "url", logo = null, art = null, artData = null;

  function contenu() {
    switch (type) {
      case "url": var u = v("f-url"); if (!u) return ""; if (!/^[a-z][a-z0-9+.-]*:/i.test(u)) u = "https://" + u;
        if ($("u-on").checked) {
          var tags = [["utm_source", v("u-src") || "qrcode"], ["utm_medium", v("u-med") || "qr"], ["utm_campaign", v("u-camp")]]
            .filter(function (t) { return t[1]; }).map(function (t) { return t[0] + "=" + encodeURIComponent(t[1].normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/\s+/g, "-")); }).join("&");
          var h = u.indexOf("#"), hash = h > -1 ? u.slice(h) : ""; if (h > -1) u = u.slice(0, h);
          u = u + (u.indexOf("?") > -1 ? "&" : "?") + tags + hash;
        }
        return u;
      case "text": return v("f-text");
      case "wifi": if (!v("f-ssid")) return "";
        var sec = v("f-sec");
        return "WIFI:T:" + sec + ";S:" + esc(v("f-ssid")) + ";" + (sec === "nopass" ? "" : "P:" + esc(v("f-pass")) + ";") + ($("f-hidden").checked ? "H:true;" : "") + ";";
      case "vcard": if (!v("f-first") && !v("f-last") && !v("f-tel") && !v("f-mail")) return "";
        var c = ["BEGIN:VCARD", "VERSION:3.0", "N:" + v("f-last") + ";" + v("f-first") + ";;;", "FN:" + (v("f-first") + " " + v("f-last")).trim()];
        if (v("f-org")) c.push("ORG:" + v("f-org"));
        if (v("f-tel")) c.push("TEL:" + v("f-tel"));
        if (v("f-mail")) c.push("EMAIL:" + v("f-mail"));
        if (v("f-site")) c.push("URL:" + v("f-site"));
        c.push("END:VCARD"); return c.join("\n");
      case "email": if (!v("f-to")) return "";
        var q = []; if (v("f-subj")) q.push("subject=" + encodeURIComponent(v("f-subj"))); if (v("f-body")) q.push("body=" + encodeURIComponent(v("f-body")));
        return "mailto:" + v("f-to") + (q.length ? "?" + q.join("&") : "");
      case "sms": if (!v("f-smsnum")) return ""; return "SMSTO:" + v("f-smsnum") + ":" + v("f-smsmsg");
      case "tel": return v("f-telnum") ? "tel:" + v("f-telnum").replace(/\s/g, "") : "";
    }
    return "";
  }

  function lum(hex) {
    var m = /^#?([0-9a-f]{6})$/i.exec(hex); if (!m) return 1;
    var n = parseInt(m[1], 16), rgb = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map(function (c) { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); });
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2];
  }

  function options(size) {
    var fg = $("c-fg").value, bg = $("c-bg").value, grad = $("c-grad").checked, fg2 = $("c-fg2").value;
    var dots = { type: $("s-dots").value, color: fg };
    if (grad) dots.gradient = { type: "linear", rotation: Math.PI / 4, colorStops: [{ offset: 0, color: fg }, { offset: 1, color: fg2 }] };
    return {
      width: size, height: size, type: "canvas", margin: Math.round(size * 0.04),
      data: contenu() || (location.origin + location.pathname),
      image: logo || undefined,
      qrOptions: { errorCorrectionLevel: logo ? "H" : "M" },
      imageOptions: { crossOrigin: "anonymous", margin: Math.round(size * 0.01), imageSize: 0.36, hideBackgroundDots: true },
      dotsOptions: dots,
      backgroundOptions: { color: $("c-transp").checked ? "transparent" : bg },
      cornersSquareOptions: grad ? { type: $("s-eye").value, color: $("c-eye").value, gradient: { type: "radial", colorStops: [{ offset: 0, color: fg2 }, { offset: 1, color: $("c-eye").value }] } } : { type: $("s-eye").value, color: $("c-eye").value },
      cornersDotOptions: grad ? { type: $("s-eyedot").value, color: fg, gradient: { type: "radial", colorStops: [{ offset: 0, color: fg }, { offset: 1, color: fg2 }] } } : { type: $("s-eyedot").value, color: $("c-eye").value }
    };
  }

  $("alerte").textContent = T.low;
  var qr = new QRCodeStyling(options(300));
  qr.append($("qr"));

  function montrerArt() {
    var im = $("qr").querySelector(".art-img"), cv = $("qr").querySelector("canvas");
    if (art) {
      if (!im) { im = document.createElement("img"); im.className = "art-img"; im.alt = L === "fr" ? "QR code créé par l'IA" : "AI-made QR code"; $("qr").appendChild(im); }
      im.src = art; if (cv) cv.style.display = "none";
    } else { if (im) im.remove(); if (cv) cv.style.display = ""; }
    document.body.classList.toggle("mode-art", !!art);
  }
  function maj() {
    var c = contenu();
    try { window.iaMaj && window.iaMaj(); } catch (e) {}
    if (art && c !== artData) { art = null; artData = null; if ($("ia-res")) $("ia-res").hidden = true; var ai = $("ia-info"); if (ai) ai.textContent = L === "fr" ? "Le contenu a changé : l'image IA ne correspondait plus, recréez-la pour ce nouveau contenu." : "The content changed: the AI image no longer matched, create it again."; }
    var sl = $("sec-logo"); if (sl) { sl.classList.toggle("logo-off", !!art); var li = $("logo"); if (li) li.disabled = !!art; }
    $("vide").hidden = !!c;
    $("qr").classList.toggle("flou", !c);
    qr.update(options(300));
    var ratio = (Math.max(lum($("c-bg").value), lum($("c-fg").value)) + 0.05) / (Math.min(lum($("c-bg").value), lum($("c-fg").value)) + 0.05);
    var inverse = lum($("c-fg").value) > lum($("c-bg").value);
    $("alerte").hidden = !(ratio < 3 || inverse) || $("c-transp").checked;
    var cap = v("t-cap");
    $("legende").textContent = $("t-on").checked ? (cap || T.scan) : "";
    $("legende").hidden = !$("t-on").checked;
    $("legende").style.color = $("c-eye").value;
    $("btns").classList.toggle("off", !c);
    $("u-prev").textContent = (type === "url" && $("u-on").checked && c) ? c : "";
    montrerArt();
  }

  // Onglets de type
  [].forEach.call(document.querySelectorAll("[data-type]"), function (b) {
    b.addEventListener("click", function (e) {
      type = b.dataset.type;
      [].forEach.call(document.querySelectorAll("[data-type]"), function (x) { x.setAttribute("aria-selected", x === b ? "true" : "false"); });
      [].forEach.call(document.querySelectorAll("[data-panel]"), function (p) { p.hidden = p.dataset.panel !== type; });
      if (type === "url") {
        var lab = document.querySelector('label[for="f-url"]');
        if (!lab.dataset.def) { lab.dataset.def = lab.textContent; $("f-url").dataset.def = $("f-url").placeholder; }
        lab.textContent = b.dataset.lab || lab.dataset.def;
        $("f-url").placeholder = b.dataset.ph || $("f-url").dataset.def;
        $("u-aide").hidden = !b.dataset.aide; if (b.dataset.aide) $("u-aide-a").href = b.dataset.aide;
        if (b.dataset.u && window.qrHit) qrHit("etape", "usage:" + b.dataset.u);
      }
      maj();
      var f = document.querySelector('[data-panel="' + type + '"] input, [data-panel="' + type + '"] textarea'); if (f && e && e.isTrusted) f.focus();
    });
  });
  document.addEventListener("input", maj);
  document.addEventListener("change", maj);
  $("u-on").addEventListener("change", function () { $("u-box").hidden = !this.checked; });
  $("c-grad").addEventListener("change", function () { $("c-fg2").parentNode.parentNode.hidden = !this.checked; });
  $("f-sec").addEventListener("change", function () { $("f-pass").parentNode.hidden = this.value === "nopass"; });


  // Détection du type de lien : propose les couleurs de la plateforme et une légende (sans logo de marque)
  var RESEAUX = [
    [/(^|\.)(facebook\.com|fb\.com|fb\.me)$/, "Facebook", "#1877f2", "#1877f2", "Suivez-nous sur Facebook", "Follow us on Facebook"],
    [/(^|\.)instagram\.com$/, "Instagram", "#c13584", "#833ab4", "Suivez-nous sur Instagram", "Follow us on Instagram", "#f56040"],
    [/(^|\.)(wa\.me|whatsapp\.com)$/, "WhatsApp", "#128c4a", "#075e54", "Écrivez-nous sur WhatsApp", "Message us on WhatsApp"],
    [/(^|\.)(youtube\.com|youtu\.be)$/, "YouTube", "#d40000", "#12151c", "Abonnez-vous sur YouTube", "Subscribe on YouTube"],
    [/(^|\.)tiktok\.com$/, "TikTok", "#12151c", "#e1306c", "Suivez-nous sur TikTok", "Follow us on TikTok"],
    [/(^|\.)linkedin\.com$/, "LinkedIn", "#0a66c2", "#0a66c2", "Retrouvez-nous sur LinkedIn", "Find us on LinkedIn"],
    [/(^|\.)(x\.com|twitter\.com)$/, "X", "#12151c", "#12151c", "Suivez-nous sur X", "Follow us on X"],
    [/(^|\.)pinterest\.[a-z.]+$/, "Pinterest", "#c8001e", "#c8001e", "Suivez-nous sur Pinterest", "Follow us on Pinterest"],
    [/(^|\.)(maps\.google\.[a-z.]+|maps\.app\.goo\.gl|g\.page)$/, "Google Maps", "#1a73e8", "#d93025", "Laissez-nous un avis", "Leave us a review"],
    [/(^|\.)(open\.spotify\.com|spotify\.com)$/, "Spotify", "#12151c", "#1db954", "Écoutez-nous sur Spotify", "Listen on Spotify"],
    [/(^|\.)(t\.me|telegram\.me)$/, "Telegram", "#229ed9", "#229ed9", "Rejoignez-nous sur Telegram", "Join us on Telegram"],
    [/(^|\.)snapchat\.com$/, "Snapchat", "#12151c", "#12151c", "Ajoutez-nous sur Snapchat", "Add us on Snapchat", null, "#fffc00"]
  ];
  var detecte = null;
  function detecter() {
    var r = null;
    if (type === "url") { try { var h = new URL(contenu()).hostname.replace(/^www\./, ""); RESEAUX.forEach(function (x) { if (!r && x[0].test(h)) r = x; }); } catch (e) {} }
    detecte = r;
    $("reseau").hidden = !r;
    if (r) $("reseau-nom").textContent = r[1];
  }
  $("reseau-ok").addEventListener("click", function () {
    var r = detecte; if (!r) return;
    $("c-fg").value = r[2]; $("c-eye").value = r[3]; $("c-bg").value = r[9] || "#ffffff";
    $("c-grad").checked = !!r[6]; if (r[6]) $("c-fg2").value = r[6]; $("c-fg2").parentNode.parentNode.hidden = !r[6];
    $("t-on").checked = true; $("t-cap").value = L === "fr" ? r[4] : r[5];
    $("reseau").hidden = true; maj(); logoReseau(r[1]);
    try { window.qrHit && window.qrHit("etape", "style:" + r[1]); } catch (e) {}
  });
  document.addEventListener("input", function (e) { if (e.target && e.target.id === "f-url") detecter(); });

  // Préréglages de couleurs
  [].forEach.call(document.querySelectorAll("[data-preset]"), function (b) {
    b.addEventListener("click", function () {
      var p = b.dataset.preset.split(","); $("c-fg").value = p[0]; $("c-eye").value = p[1]; $("c-bg").value = p[2]; $("c-grad").checked = false; $("c-fg2").parentNode.parentNode.hidden = true; maj();
    });
  });

  // Logo : lu en local, jamais envoyé
  $("logo").addEventListener("change", function () {
    var f = this.files && this.files[0]; if (!f) return;
    if (f.size > 5e6) { alert(T.logoBig); this.value = ""; return; }
    var r = new FileReader(); r.onload = function () { logo = r.result; $("logo-x").hidden = false; maj(); }; r.readAsDataURL(f);
  });
  $("logo-x").addEventListener("click", function () { logo = null; $("logo").value = ""; this.hidden = true; marquer(null); maj(); });

  // Galerie : toutes les images du dossier /logos/ (liste dans /logos/index.json), un clic les place au centre
  var GAL = [];
  function marquer(f) { [].forEach.call(document.querySelectorAll("#galerie button"), function (b) { b.setAttribute("aria-pressed", b.dataset.f === f ? "true" : "false"); }); }
  function choisirLogo(f) {
    fetch("/logos/" + f).then(function (r) { return r.blob(); }).then(function (bl) {
      var rd = new FileReader(); rd.onload = function () { logo = rd.result; $("logo").value = ""; $("logo-x").hidden = false; marquer(f); maj(); }; rd.readAsDataURL(bl);
    });
    try { window.qrHit && window.qrHit("etape", "logo:" + f); } catch (e) {}
  }
  var gal = $("galerie");
  if (gal) fetch("/logos/index.json").then(function (r) { return r.json(); }).then(function (l) {
    GAL = l;
    gal.innerHTML = l.map(function (f) { var n = f.replace(/^ic-/, "").replace(/\.\w+$/, ""); return '<button type="button" data-f="' + f + '" aria-pressed="false" title="' + n + '"><img src="/logos/' + f + '" alt="' + n + '" loading="lazy" width="40" height="40"></button>'; }).join("");
    [].forEach.call(gal.querySelectorAll("button"), function (b) { b.addEventListener("click", function () { if (b.getAttribute("aria-pressed") === "true") { $("logo-x").click(); } else choisirLogo(b.dataset.f); }); });
  }).catch(function () {});
  function logoReseau(nom) {
    var k = nom.toLowerCase().replace(/[^a-z]/g, "");
    var f = GAL.filter(function (x) { return x.replace(/\.\w+$/, "").toLowerCase().replace(/[^a-z]/g, "") === k; })[0];
    if (f) choisirLogo(f);
  }

  // Téléchargements, avec la légende sous le code si elle est activée
  function mesure(action) {
    var o = [type];
    if (logo) o.push("logo");
    if ($("t-on").checked) o.push("legende");
    if ($("c-grad").checked) o.push("degrade");
    if (type === "url" && $("u-on").checked) o.push("utm");
    if (detecte) o.push("reseau:" + detecte[1]);
    try { window.qrHit && window.qrHit("qr", action + "|" + o.join("|")); } catch (e) {}
    try { var cle = type + "|" + (contenu() || ""); if (!dejaCompte[cle]) { dejaCompte[cle] = 1; window.qrCompter && window.qrCompter(1); } } catch (e) {}
  }
  var dejaCompte = {};
  function nom() { return T.file + "-" + type; }
  function legende() { return $("t-on").checked ? (v("t-cap") || T.scan) : ""; }
  function png(cb, taille) {
    var size = taille || 1024, cap = legende(), h = cap ? Math.round(size * 0.16) : 0;
    var q = new QRCodeStyling(options(size));
    (art ? fetch(art).then(function (r) { return r.blob(); }) : q.getRawData("png")).then(function (blob) {
      var img = new Image(); img.onload = function () {
        var cv = document.createElement("canvas"); cv.width = size; cv.height = size + h; var g = cv.getContext("2d");
        g.fillStyle = $("c-transp").checked ? "rgba(0,0,0,0)" : $("c-bg").value; g.fillRect(0, 0, cv.width, cv.height);
        g.drawImage(img, 0, 0, size, size);
        if (cap) { g.fillStyle = $("c-eye").value; g.font = "700 " + Math.round(size * 0.075) + "px system-ui, -apple-system, Segoe UI, Roboto, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(cap, size / 2, size + h / 2 - size * 0.01, size * 0.92); }
        cv.toBlob(cb, "image/png");
      }; img.src = URL.createObjectURL(blob);
    });
  }
  function save(blob, ext) { var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = nom() + "." + ext; document.body.appendChild(a); a.click(); a.remove(); }
  // Après un téléchargement : idées pour imprimer et afficher le code (liens Amazon), jamais avant
  function apresDl() {
    var a = document.querySelector(".promo-amz"); if (!a || !a.hidden) return;
    setTimeout(function () { a.hidden = false; a.classList.add("amz-in"); try { window.qrHit && window.qrHit("etape", "amz:vu"); } catch (e) {} }, 700);
  }
  // Après un téléchargement d'un QR code classique vers un lien : proposer la version modifiable (compte gratuit), une fois par session
  function pousseDyn() {
    var a = $("dyn-pousse"); if (!a || !a.hidden || type !== "url") return;
    var u = v("f-url"); if (!u || /\/r\/[a-z0-9]{6}$/.test(u)) return;
    try { if (sessionStorage.getItem("qrc_pd")) return; sessionStorage.setItem("qrc_pd", "1"); } catch (e) {}
    var l = $("dyn-pousse-a"); l.href = l.getAttribute("href").split("?")[0] + "?dest=" + encodeURIComponent(u) + "#creer";
    l.addEventListener("click", function () { try { window.qrHit && window.qrHit("etape", "dyn:pousse-clic"); } catch (e) {} });
    setTimeout(function () { a.hidden = false; try { window.qrHit && window.qrHit("etape", "dyn:pousse-vu"); } catch (e) {} }, 400);
  }
  ["dl-png", "dl-svg", "cp-png"].forEach(function (id) { var b = $(id); if (b) b.addEventListener("click", function () { if (contenu()) { apresDl(); if (!art) pousseDyn(); } }); });
  $("dl-png").addEventListener("click", function () { if (contenu()) { mesure("png"); png(function (b) { save(b, "png"); }); } });
  $("dl-svg").addEventListener("click", function () {
    if (!contenu()) return;
    if (art) { mesure("png-art"); png(function (b) { save(b, "png"); }); return; }
    mesure("svg");
    var o = options(1024); o.type = "svg";
    new QRCodeStyling(o).getRawData("svg").then(function (blob) { return blob.text(); }).then(function (svg) {
      var cap = legende();
      if (cap) {
        var inner = svg.replace(/^[\s\S]*?<svg/, "<svg x=\"0\" y=\"0\"");
        var t = cap.replace(/[<>&"]/g, function (c) { return { "<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;" }[c]; });
        svg = '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1188" viewBox="0 0 1024 1188">' +
          ($("c-transp").checked ? "" : '<rect width="1024" height="1188" fill="' + $("c-bg").value + '"/>') + inner +
          '<text x="512" y="1112" text-anchor="middle" dominant-baseline="middle" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif" font-weight="700" font-size="77" fill="' + $("c-eye").value + '">' + t + "</text></svg>";
      }
      save(new Blob([svg], { type: "image/svg+xml" }), "svg");
    });
  });
  if (navigator.clipboard && window.ClipboardItem) {
    $("cp-png").hidden = false;
    $("cp-png").addEventListener("click", function () {
      var b = this; if (!contenu()) return; mesure("copie");
      png(function (blob) { navigator.clipboard.write([new ClipboardItem({ "image/png": blob })]).then(function () { var t = b.textContent; b.textContent = T.copied; setTimeout(function () { b.textContent = t; }, 1600); }).catch(function () {}); });
    });
  }
  // Code à intégrer : image PNG incluse dans le code (rien à héberger), cliquable vers le lien
  function codeInt() {
    var c = contenu(); if (!c) { $("emb-code").value = ""; return; }
    $("emb-code").value = ""; $("emb-code").placeholder = L === "fr" ? "Préparation du code..." : "Preparing the code...";
    png(function (blob) {
      var rd = new FileReader(); rd.onload = function () {
        var e = function (x) { return x.replace(/[&<>"]/g, function (k) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[k]; }); };
        var img = '<img src="' + rd.result + '" alt="QR code' + (type === "url" ? " : " + e(c) : "") + '" width="200" style="display:block;max-width:100%;height:auto;border:0">';
        var h = type === "url" ? '<a href="' + e(c) + '" target="_blank" rel="noopener">' + img + "</a>" : img;
        if ($("emb-credit").checked) h += L === "fr" ? '\n<p style="margin:4px 0 0;font:12px/1.4 sans-serif">QR code créé avec <a href="https://qrcodegratuit.org/">QR Code Gratuit</a></p>' : '\n<p style="margin:4px 0 0;font:12px/1.4 sans-serif">QR code made with <a href="https://qrcodegratuit.org/en/">QR Code Gratuit</a></p>';
        $("emb-code").value = '<div class="qr-code" style="display:inline-block;text-align:center">' + h + "</div>";
      }; rd.readAsDataURL(blob);
    }, 400);
  }
  $("emb").addEventListener("click", function () {
    if (!contenu()) return;
    var o = $("emb-box").hidden; $("emb-box").hidden = !o; this.setAttribute("aria-expanded", o ? "true" : "false");
    if (o) { mesure("integrer"); codeInt(); }
  });
  $("emb-credit").addEventListener("change", codeInt);
  $("emb-cp").addEventListener("click", function () {
    var b = this, ta = $("emb-code"); if (!ta.value) return;
    var ok = function () { var x = b.textContent; b.textContent = L === "fr" ? "Code copié" : "Code copied"; setTimeout(function () { b.textContent = x; }, 1600); };
    if (navigator.clipboard) navigator.clipboard.writeText(ta.value).then(ok).catch(function () { ta.select(); });
    else { ta.select(); try { document.execCommand("copy"); ok(); } catch (e) {} }
    try { window.qrHit && window.qrHit("etape", "integrer:copie"); } catch (e) {}
  });
  document.addEventListener("input", function () { if (!$("emb-box").hidden) { clearTimeout(codeInt.t); codeInt.t = setTimeout(codeInt, 500); } });
  document.addEventListener("change", function (e) { if (!$("emb-box").hidden && e.target.id !== "emb-credit") { clearTimeout(codeInt.t); codeInt.t = setTimeout(codeInt, 500); } });

  // Pages par usage : ouvrir le bon onglet et proposer la légende
  try { var pu = new URLSearchParams(location.search).get("u"); if (pu && /^https:\/\/qrcodegratuit\.org\/r\/[a-z0-9]{6}$/.test(pu)) { $("f-url").value = pu; } } catch (e) {}
  var st = document.body.dataset.start;
  if (st) { var us = document.body.dataset.usage; var tb = us ? document.querySelector('[data-u="' + us + '"]') : document.querySelector('[data-type="' + st + '"]'); if (tb && (st !== "url" || us)) tb.click(); if (document.body.dataset.cap) { $("t-cap").placeholder = document.body.dataset.cap; $("t-cap").value = document.body.dataset.cap; $("t-on").checked = true; } }
  // Logo créé par IA : 1 par jour, puis une courte pub de 10 secondes pour en refaire (max 3 de plus)
  (function () {
    if (!$("ia-form")) return;
    var F = L === "fr", API = "https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/qrdyn";
    // Page dédiée au logo IA : options et formulaire déjà ouverts
    if (/\/(qr-code-ia|ai-qr-code|logo-qr-code-ia|ai-qr-code-logo)\//.test(location.pathname) || /[?&]ia=1/.test(location.search)) { $("sec-ia").open = true; }
    [].forEach.call(document.querySelectorAll(".ia-pousse"), function (x) { x.addEventListener("click", function (e) { e.preventDefault(); $("sec-ia").open = true; $("sec-ia").scrollIntoView({ behavior: "smooth", block: "start" }); setTimeout(function () { try { ((iaL && !iaL.value) ? iaL : $("ia-desc")).focus({ preventScroll: true }); } catch (e) {} }, 500); try { window.qrHit && window.qrHit("etape", "ia:pousse"); } catch (e) {} }); });
    // Attente visible pendant que l'IA travaille (20 à 40 secondes)
    var chT = null;
    function charge(on) {
      var z = $("ia-attente");
      if (!z) { z = document.createElement("div"); z.id = "ia-attente"; z.className = "ia-attente"; z.innerHTML = '<div class="ia-barre"><i></i></div><p class="petit" id="ia-att-txt"></p>'; $("ia-form").appendChild(z); }
      var q = document.querySelector(".sticker"); if (q) q.classList.toggle("ia-dessine", on);
      clearInterval(chT); z.hidden = !on; if (!on) return;
      var msgs = F ? ["L'IA imagine votre scène...", "Elle peint l'image autour de votre QR code...", "Elle ajoute les détails et la lumière...", "On vérifie que le code se scanne bien...", "Presque fini, encore quelques secondes..."] : ["The AI is imagining your scene...", "Painting the image around your QR code...", "Adding details and light...", "Checking that the code scans well...", "Almost done, a few more seconds..."];
      var i = 0; $("ia-att-txt").textContent = msgs[0];
      chT = setInterval(function () { i = Math.min(i + 1, msgs.length - 1); $("ia-att-txt").textContent = msgs[i]; }, 12000);
      z.scrollIntoView({ block: "center", behavior: "smooth" });
    }
    var JOUR = new Date().toISOString().slice(0, 10);
    function credit() { try { return localStorage.getItem("qr_ia_credit") === JOUR; } catch (e) { return false; } }
    function setCredit(on) { try { if (on) localStorage.setItem("qr_ia_credit", JOUR); else localStorage.removeItem("qr_ia_credit"); } catch (e) {} }
    // Dernier design IA gardé pour le retrouver en revenant sur le site
    function garder(j) { try { localStorage.setItem("qr_ia_der", JSON.stringify({ svg: j.svg, design: j.design || null, desc: $("ia-desc").value })); } catch (e) {} }
    function appliquer(j) {
      logo = "data:image/svg+xml;base64," + btoa(unescape(encodeURIComponent(j.svg)));
      $("logo").value = ""; $("logo-x").hidden = false;
      var D = j.design, H = /^#[0-9a-f]{6}$/i;
      if (D && H.test(D.points) && H.test(D.coins)) {
        $("c-fg").value = D.points; $("c-eye").value = D.coins; $("c-bg").value = H.test(D.fond) ? D.fond : "#ffffff"; $("c-transp").checked = false;
        $("c-grad").checked = !!(D.degrade && H.test(D.degrade)); if ($("c-grad").checked) $("c-fg2").value = D.degrade; $("c-fg2").parentNode.parentNode.hidden = !$("c-grad").checked;
        if (D.formePoints) $("s-dots").value = D.formePoints; if (D.formeCoins) $("s-eye").value = D.formeCoins; if (D.formeCentre) $("s-eyedot").value = D.formeCentre;
        if (D.legende) { $("t-on").checked = true; $("t-cap").value = D.legende; }
      } else if (j.couleurs && H.test(j.couleurs.points) && H.test(j.couleurs.coins)) { $("c-fg").value = j.couleurs.points; $("c-eye").value = j.couleurs.coins; $("c-bg").value = "#ffffff"; $("c-grad").checked = false; }
      [].forEach.call(document.querySelectorAll("#galerie button"), function (b) { b.setAttribute("aria-pressed", "false"); });
    }
    // En revenant sur le site : proposer de reprendre le dernier QR code IA (lien simple)
    (function () { var der = null; try { der = JSON.parse(localStorage.getItem("qr_art_der") || "null"); } catch (e) {}
      if (!der || !der.art || !der.data) return;
      var b = document.createElement("button"); b.type = "button"; b.className = "lienbtn ia-reprendre"; b.textContent = F ? "Reprendre mon dernier QR code IA" : "Reuse my last AI QR code";
      b.addEventListener("click", function () {
        var tb = document.querySelector('[data-type="url"]'); if (tb && type !== "url") tb.click();
        if ($("f-url")) { $("f-url").value = der.data; }
        if ($("u-on")) $("u-on").checked = false;
        art = der.art; artData = contenu(); if (artData !== der.data) { art = null; artData = null; }
        if (der.desc) $("ia-desc").value = der.desc; b.hidden = true; maj();
      });
      $("ia").insertBefore(b, $("ia-form")); })();
    // Résultat IA : affiché dans le bloc IA et on remonte à l'aperçu du QR code
    function resultat() {
      if (!art) { $("ia-res").hidden = true; return; }
      $("ia-res-img").src = art; $("ia-res").hidden = false;
      // Une fois l'IA finie : retour sur la vue du QR code
      var ap = document.querySelector(".apercu");
      setTimeout(function () { (ap || $("ia-res")).scrollIntoView({ block: "start", behavior: "smooth" }); }, 150);
    }
    $("ia-res-dl").addEventListener("click", function () { $("dl-png").click(); });
    $("ia-res-cp").addEventListener("click", function () { if ($("cp-png") && !$("cp-png").hidden) $("cp-png").click(); else $("dl-png").click(); });
    // Jauge : images IA du jour (9 déc 17h57 : tout gratuit, 20 par jour et par personne)
    var IA_MAX = 0, iaN = null, iaC = 0; // 0 = pas de limite par personne
    function jauge(n, c) {
      if (!IA_MAX) { iaN = n || 0; if ($("ia-jauge")) $("ia-jauge").hidden = true; return; } // 9 déc 18h03 : plus de limite par personne
      if (n == null || !$("ia-jauge")) return; iaN = Math.max(0, Math.min(IA_MAX, n)); if (c != null) iaC = c; var r = IA_MAX - iaN;
      $("ia-jauge-txt").textContent = F ? (r ? "Images IA gratuites aujourd'hui : il vous en reste " + r + " sur " + IA_MAX : "Images IA du jour utilisées, revenez demain") : (r ? "Free AI images today: " + r + " of " + IA_MAX + " left" : "Today's AI images used, come back tomorrow");
      $("ia-jauge-i").style.width = (r / IA_MAX * 100) + "%"; $("ia-jauge").classList.toggle("vide", !r); $("ia-jauge").hidden = false;
    }
    // Compteur commun à tout le site : 3000 images IA par mois (9 déc 18h), affiché en pourcentage
    function commun(sn, smax) {
      if (!smax || !$("ia-jauge")) return;
      var el = $("ia-commun");
      if (!el) { el = document.createElement("div"); el.id = "ia-commun"; el.className = "ia-jauge ia-commun"; el.innerHTML = '<span class="ia-commun-t"></span><span class="jauge"><i></i></span><small class="ia-commun-s" hidden></small>'; $("ia-jauge").parentNode.insertBefore(el, $("ia-jauge").nextSibling); }
      var pc = Math.min(100, Math.round(sn / smax * 100)), reste = Math.max(0, smax - sn);
      el.querySelector(".ia-commun-t").textContent = F ? "Compteur commun du mois : " + pc + " % utilisé" : "Shared counter this month: " + pc + "% used";
      el.querySelector("i").style.width = pc + "%"; el.classList.toggle("vide", pc >= 100); el.classList.toggle("haut", pc >= 80 && pc < 100);
      el.querySelector(".ia-commun-s").textContent = ""; // 9 déc 18h05 : n'afficher que le compteur commun
    }
    function chargeJauge(force) { if (iaN != null && !force) return; post({ action: "quota_ia", t: jeton() || undefined }).then(function (j) { if (j && j.ok) { jauge(j.n, j.credits || 0); commun(j.site_n, j.site_max); } }); }
    if ($("sec-ia")) { $("sec-ia").addEventListener("toggle", function () { if ($("sec-ia").open) chargeJauge(); }); if ($("sec-ia").open) chargeJauge(); }
    // Pack : l'acheteur peut dire qu'une image est ratée et la refaire sans perdre d'image (5 fois par pack)
    function rateeBtn(j) {
      var old = document.querySelector(".ia-ratee"); if (old) old.remove();
      if (!j || !j.pack || !j.id || !(j.rates > 0) || !$("ia-res")) return;
      var w = document.createElement("p"); w.className = "petit ia-ratee";
      var b = document.createElement("button"); b.type = "button"; b.className = "lienbtn";
      b.textContent = F ? "Image ratée ? La refaire sans perdre d'image (encore " + j.rates + " fois)" : "Bad image? Redo it without losing one (" + j.rates + " left)";
      b.addEventListener("click", function () {
        b.disabled = true;
        post({ action: "ia_ratee", id: j.id, t: jeton() || undefined }).then(function (r) {
          if (r && r.ok) { w.textContent = F ? "C'est rendu : votre image est recréditée. Changez un peu la description et recommencez." : "Done: your image is credited back. Tweak the description and try again."; chargeJauge(true); try { window.qrHit && window.qrHit("etape", "pack:ratee"); } catch (e) {} try { $("ia-desc").focus(); } catch (e) {} }
          else { w.textContent = F ? (r && r.raison === "plus_de_ratees" ? "Vous avez déjà utilisé vos 5 images à refaire de ce pack." : "Ce n'est plus possible pour cette image (au-delà d'une heure ou déjà refaite).") : "Not possible anymore for this image."; }
        });
      });
      w.appendChild(b); $("ia-res").appendChild(w);
    }
    function err(m) { $("ia-err").textContent = m; $("ia-err").hidden = false; }
    // Type de lien (modifiable = QR dynamique dans le compte, fixe = classique) et style (photo ou art caché)
    var SITE = "https://qrcodegratuit.org", RX = /^https:\/\/qrcodegratuit\.org\/r\/([a-z0-9]{6})$/;
    function jeton() { try { return localStorage.getItem("qrd_t"); } catch (e) { return null; } }
    try { if (localStorage.getItem("qrd_pro") === "1") document.documentElement.classList.add("pro"); } catch (e) {}
    function val(n) { var x = document.querySelector('input[name="' + n + '"]:checked'); return x ? x.value : ""; }
    function post(o) { return fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(o) }).then(function (r) { return r.json(); }).catch(function () { return { ok: false, raison: "reseau" }; }); }
    var dejaDyn = RX.test(contenu());
    function majMode() {}
    var MSGD = {};
    // Le lien de destination saisi dans le bloc IA (le champ du générateur peut contenir le lien court dynamique)
    // Champ « Votre lien » dans le bloc IA : tout se fait au même endroit, relié au champ du haut
    var iaL = $("ia-lien");
    if (iaL) {
      iaL.value = $("f-url").value || "";
      iaL.addEventListener("input", function () { var tb = document.querySelector('[data-type="url"]'); if (tb && type !== "url") tb.click(); if (!$("f-url").readOnly) { $("f-url").value = iaL.value; maj(); } });
      $("f-url").addEventListener("input", function () { if (document.activeElement !== iaL) iaL.value = $("f-url").value; });
    }
    // Tant que le lien n'est pas rempli, le reste du bloc IA est grisé
    // Hors lien (Wi-Fi, contact, texte...) : pas de champ « Votre lien », l'IA prend ce qui est rempli au-dessus
    var NOMS = { wifi: F ? "votre Wi-Fi" : "your Wi-Fi", vcard: F ? "votre carte de contact" : "your contact card", texte: F ? "votre texte" : "your text", text: F ? "votre texte" : "your text", email: F ? "votre e-mail" : "your email", tel: F ? "votre numéro" : "your number", sms: F ? "votre SMS" : "your SMS", whatsapp: "WhatsApp" };
    var iaNote = document.createElement("p"); iaNote.className = "petit"; iaNote.style.margin = "0 0 12px"; iaNote.hidden = true;
    if (iaL) iaL.parentNode.insertBefore(iaNote, iaL);
    function majVerrou() {
      var lien = type === "url", lab = document.querySelector('label[for="ia-lien"]');
      if (iaL) { iaL.hidden = !lien; if (lab) lab.hidden = !lien; }
      var c = contenu(), nom = NOMS[type] || (F ? "votre contenu" : "your content");
      iaNote.hidden = lien;
      iaNote.textContent = c ? (F ? "Le QR code IA contiendra " + nom + ", rempli juste au-dessus." : "The AI QR code will contain " + nom + ", filled in above.") : (F ? "Remplissez d'abord " + nom + " juste au-dessus : la suite se débloque après." : "First fill in " + nom + " above: the rest unlocks right after.");
      iaNote.style.color = c ? "" : "#5b3df0"; iaNote.style.fontWeight = c ? "" : "600";
      var vide = lien ? !(iaL ? iaL.value.trim() : c) : !c;
      $("ia-form").classList.toggle("ia-sans-lien", !!vide);
      $("ia-form").classList.toggle("ia-hors-lien", !lien);
    }
    window.iaMaj = majVerrou;
    if (iaL) { iaL.addEventListener("input", majVerrou); $("f-url").addEventListener("input", function () { setTimeout(majVerrou, 0); }); }
    majVerrou();
    function contenuIA() {
      if (type !== "url") return contenu();
      var u = iaL ? (iaL.value || "").trim() : ""; if (!u || $("f-url").readOnly) return contenu();
      if (!/^[a-z][a-z0-9+.-]*:/i.test(u)) u = "https://" + u; return u;
    }
    // Obtient le QR code dynamique (créé dans le compte si besoin) pour ce lien
    function codeDyn(dest, cb) {
      var m = RX.exec(dest) || RX.exec(contenu()); if (m) return cb(null, m[1]);
      var cache = {}; try { cache = JSON.parse(sessionStorage.getItem("ia_dyn") || "{}"); } catch (e) {}
      if (cache[dest]) return cb(null, cache[dest]);
      post({ action: "creer", t: jeton(), dest: dest, nom: ($("ia-desc").value.trim() || "QR code IA").slice(0, 60) }).then(function (j) {
        if (!j.ok || !j.id) { if (j.raison === "jeton") { try { localStorage.removeItem("qrd_t"); } catch (e) {} majMode(); } return cb(j); }
        cache[dest] = j.id; try { sessionStorage.setItem("ia_dyn", JSON.stringify(cache)); } catch (e) {}
        try { window.qrHit && window.qrHit("etape", "ia:dyn_cree"); } catch (e) {}
        cb(null, j.id);
      });
    }
    function lancer(bonus) {
      var d = $("ia-desc").value.trim(), dest = contenuIA(), dyn = false, sty = val("ia-style") || "photo"; $("ia-err").hidden = true;
      if (!dest) { err(type !== "url" ? (F ? "Remplissez d'abord le contenu juste au-dessus." : "First fill in the content above.") : F ? "Entrez d'abord votre lien (le site où mène le QR code)." : "First enter your link (where the QR code leads)."); try { (iaL || $("f-url")).focus(); } catch (e) {} return; }
      if (d.length < 2) { err(F ? "Décrivez l'image en quelques mots." : "Describe the image in a few words."); $("ia-desc").focus(); return; }
      if (dyn && !jeton() && !RX.test(dest) && !RX.test(contenu())) { majMode(); err(F ? "Pour un lien modifiable, connectez-vous juste au-dessus (gratuit), ou choisissez « Lien fixe »." : "For an editable link, log in just above (free), or choose “Fixed link”."); $("ia-email").focus(); return; }
      var bt = bonus ? $("ia-bonus") : $("ia-go"), txt = bt.textContent; bt.disabled = true; bt.textContent = F ? "Création..." : "Creating..."; $("ia-go").disabled = true; charge(true);
      function fin() { bt.disabled = false; bt.textContent = txt; $("ia-go").disabled = false; charge(false); }
      function refus(j) {
        fin();
        // Pub de 10 s désactivée pour l'instant (décision de Jeremy du 9 déc) : on relance directement, la limite par jour reste côté serveur
        if (j.raison === "quota") { if (credit()) return lancer(true); return pub(); }
        if (j.raison === "max") jauge(IA_MAX, 0);
        if (j.raison === "max") { try { window.qrHit && window.qrHit("etape", "ia:max"); } catch (e) {} }
        if (j.raison === "max") { err(F ? "Vous avez créé 10 QR codes IA aujourd'hui, merci ! Pour en laisser aux autres, revenez demain pour de nouvelles images IA. En attendant, vous pouvez créer autant de QR codes que vous voulez sans IA, juste au-dessus : couleurs, formes et logo compris, gratuitement." : "You made 10 AI QR codes today, thanks! Come back tomorrow to leave some for others. Meanwhile, make as many QR codes as you want without AI, just above."); chrono(); return; }
        if (j.raison === "max_pro") return err(F ? "Vous avez utilisé vos 100 images IA Pro de ce mois. Le compteur repart le 1er du mois." : "You used your 100 Pro AI images this month. The counter resets on the 1st.");
        if (j.raison === "plein") { try { window.qrHit && window.qrHit("etape", "ia:plein"); } catch (e) {} var mo = new Date(); mo = new Date(mo.getFullYear(), mo.getMonth() + 1, 1).toLocaleDateString("fr-FR", { day: "numeric", month: "long" }); err(F ? "Les images IA gratuites du mois sont toutes parties. Chaque image nous coûte de l'argent : pour garder le service gratuit, le site offre un nombre limité d'images IA par mois à tout le monde. Revenez le " + mo + " ! En attendant, vous pouvez créer un QR code classique juste au-dessus, gratuitement et sans limite." : "This month's free AI images are all gone. Come back on the 1st! Meanwhile, classic QR codes are free and unlimited."); chargeJauge(true); return; }
        if (j.raison === "occupe") return err(F ? "L'IA est très demandée en ce moment. Réessayez un peu plus tard." : "The AI is very busy right now. Try again a little later.");
        if (j.raison === "jeton") { try { localStorage.removeItem("qrd_t"); } catch (e) {} majMode(); return err(F ? "Session expirée : reconnectez-vous juste au-dessus." : "Session expired: log in again just above."); }
        err(F ? "L'IA n'a pas réussi cette image. Reformulez et réessayez." : "The AI couldn't make this image. Rephrase and try again.");
      }
      function reussi(image, data, code) {
        try { window.qrCompter && window.qrCompter(1); } catch (e) {}
        fin(); art = image; artData = data; $("ia-pub").hidden = true;
        if (code) { var tb = document.querySelector('[data-type="url"]'); if (tb && type !== "url") tb.click(); $("f-url").value = data; if ($("u-on")) $("u-on").checked = false; artData = contenu(); }
        maj(); resultat(); chargeJauge(true);
        try { localStorage.setItem("qr_art_der", JSON.stringify({ art: art, data: data, desc: d })); } catch (e) {}
        try { window.qrHit && window.qrHit("etape", (sty === "photo" ? "photo_ia:" : "art_ia:") + (bonus ? "bonus" : "gratuit") + (code ? ":dyn" : "")); } catch (e) {}
        $("ia-info").innerHTML = code
          ? (F ? "Votre QR code IA est prêt et vérifié : il se scanne. Il est gardé dans " : "Your AI QR code is ready and checked: it scans. It is kept in ") + '<a href="' + (F ? "/qr-code-dynamique/" : "/en/dynamic-qr-code/") + '">' + (F ? "Mes QR codes" : "My QR codes") + "</a>" + (F ? ", où vous pourrez changer le lien quand vous voulez." : ", where you can change the link anytime.")
          : (F ? "Votre QR code IA est prêt et vérifié : il se scanne. Téléchargez-le juste en dessous. Pas convaincu ? Changez la description et recommencez." : "Your AI QR code is ready and checked: it scans. Download it right below. Not convinced? Change the description and try again.");
      }
      function generer(data, code) {
        if (sty === "photo") {
          return post({ action: "photo_ia", desc: d, data: data, bonus: !!bonus, lang: L, t: jeton() || undefined, code: code || undefined }).then(function (j) {
            if (!j.ok || !j.image) return refus(j);
            if (bonus) setCredit(false);
            if (!j.lisible) { fin(); return err(F ? "Cette image ne laissait pas le QR code assez lisible. Essayez une autre description." : "This image didn't leave the QR code readable enough. Try another description."); }
            reussi(j.image, j.data || data, j.code); rateeBtn(j);
          });
        }
        function suivre(id, t0) {
          post({ action: "art_etat", id: id }).then(function (j) {
            if (j.ok && j.etat === "ok" && j.image) {
              if (j.lisible) return reussi(j.image, data, code);
              // Image pas assez lisible : relance automatique avec un motif plus marqué (ne compte pas dans le quota)
              return post({ action: "art_start", parent: id, desc: d, data: data, lang: L, t: jeton() || undefined }).then(function (r) {
                if (r.ok && r.id) return setTimeout(function () { suivre(r.id, Date.now()); }, 6000);
                return versPhoto();
              });
            }
            if (j.ok && j.etat === "echec") return versPhoto();
            if (Date.now() - t0 > 180000) { fin(); return err(F ? "C'est plus long que prévu. Réessayez dans un instant." : "This is taking longer than expected. Try again in a moment."); }
            setTimeout(function () { suivre(id, t0); }, 4000);
          });
        }
        // L'Art caché n'a pas donné d'image qui se scanne : on fait automatiquement la version « Image + QR code »
        function versPhoto() {
          sty = "photo";
          try { $("ia-att-txt").textContent = F ? "L'art caché ne se scannait pas bien : on crée la version « Image + QR code »..." : "The hidden art didn't scan well: making the \u201cImage + QR code\u201d version..."; } catch (e) {}
          bonus = true; generer(data, code);
        }
        post({ action: "art_start", desc: d, data: data, bonus: !!bonus, lang: L, t: jeton() || undefined }).then(function (j) {
          if (j.ok && j.id) { if (bonus) setCredit(false); return setTimeout(function () { suivre(j.id, Date.now()); }, 8000); }
          refus(j);
        });
      }
      // Code dynamique du compte (arrivée par « ✦ Version IA ») : l'image IA est gardée dans le compte
      var md = RX.exec(contenu());
      if (md && jeton()) return generer(contenu(), md[1]);
      if (!dyn) return generer(RX.test(dest) ? contenu() : dest, null);
      codeDyn(dest, function (e, id) {
        if (e) { fin(); return err(MSGD[e.raison] || (F ? "Impossible de créer le QR code dynamique. Réessayez." : "Couldn't create the dynamic QR code. Try again.")); }
        generer(SITE + "/r/" + id, id);
      });
    }

    // Offres payantes (pack d'images IA, Pro) : liens Gumroad avec l'e-mail du compte s'il est connecté
    function emailCompte() { try { var p = String(jeton() || "").split(".")[0]; if (!p) return ""; return decodeURIComponent(escape(atob(p.replace(/-/g, "+").replace(/_/g, "/")))); } catch (e) { return ""; } }
    var OFFRES = false; // 9 déc 2026 : Jeremy garde tout gratuit, offres payantes désactivées
    var PACK_ON = false; // 9 déc 17h57 : pack retiré, tout gratuit
    function offreIA(cible) {
      if (!PACK_ON || !cible || cible.querySelector(".ia-offre")) return;
      var em = emailCompte(), q = "?wanted=true" + (em ? "&compte=" + encodeURIComponent(em) : ""), G = "https://jeremstyke.gumroad.com/l/";
      var d = document.createElement("div"); d.className = "ia-offre";
      if (!OFFRES) { // 9 déc 2026 : seul le pack de 20 images est en vente
        d.innerHTML = '<a class="btn" data-o="pack" href="' + G + "wbliap" + q + '">' + (F ? "20 images IA de plus : 2,99 € TTC" : "20 more AI images: €2.99") + "</a>" +
          '<p class="petit">' + (em
            ? (F ? "Chaque image IA nous coûte cher à produire. Ce pack paie vos images et soutient le site, pour que le reste reste gratuit pour tout le monde. Paiement unique, sans abonnement, sans date limite, et 5 images ratées à refaire. Payez avec l'e-mail de votre compte (" + em + ") : les images s'ajoutent toutes seules, revenez ici et c'est prêt." : "One-time payment, no subscription, no expiry. Pay with your account email (" + em + "): the images are added automatically, come back here and you're set.").replace(/^/, F ? "" : "Each AI image costs us real money to make. This pack pays for your images and supports the site, so everything else stays free for everyone. ")
            : (F ? "Chaque image IA nous coûte cher à produire. Ce pack paie vos images et soutient le site, pour que le reste reste gratuit pour tout le monde. Paiement unique, sans abonnement, sans date limite, et 5 images ratées à refaire. Après le paiement, connectez-vous dans <a href=\"/qr-code-dynamique/\">Mes QR codes</a> avec l'e-mail utilisé pour payer (un code, pas de mot de passe) : vos 20 images y sont." : "One-time payment, no subscription, no expiry. After paying, log in to <a href=\"/qr-code-dynamique/\">My QR codes</a> with the email you paid with: your 20 images are there.").replace(/^/, F ? "" : "Each AI image costs us real money to make. This pack pays for your images and supports the site, so everything else stays free for everyone. ")) + "</p>";
        d.querySelectorAll("[data-o]").forEach(function (a) { a.addEventListener("click", function () { try { window.qrHit && window.qrHit("etape", "offre_ia:" + a.getAttribute("data-o")); } catch (e) {} }); });
        cible.appendChild(d); cible.hidden = false; return;
      }
      d.innerHTML = '<a class="btn" data-o="pack" href="' + G + "jilebj" + q + '">' + (F ? "20 images IA : 2,99 € TTC" : "20 AI images: €2.99") + '</a> <a class="btn s" data-o="pro" href="' + G + "kxpxqe" + q + '">' + (F ? "Pro : 100 images par mois, sans pub (4,99 €)" : "Pro: 100 images a month, no ads (€4.99)") + "</a>" +
        '<p class="petit">' + (F ? "Paiement unique pour le pack, résiliable à tout moment pour le Pro. Payez avec l'e-mail de votre compte QR Code Gratuit, puis connectez-vous dans « Mes QR codes » avec ce même e-mail." : "One-time payment for the pack, cancel anytime for Pro. Pay with your QR Code Gratuit account email, then log in to \"My QR codes\" with that same email.") + "</p>";
      d.querySelectorAll("[data-o]").forEach(function (a) { a.addEventListener("click", function () { try { window.qrHit && window.qrHit("etape", "offre_ia:" + a.getAttribute("data-o")); } catch (e) {} }); });
      cible.appendChild(d); cible.hidden = false;
    }

    // Compte à rebours jusqu'à minuit (heure de Paris), quand les quotas IA repartent à zéro
    var chronoIt = null;
    function chrono() {
      var el = $("ia-err"); if (!el) return;
      var c = document.createElement("p"); c.className = "ia-chrono"; el.appendChild(c);
      function tic() {
        var p = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Paris", hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false }).format(new Date()).split(":").map(Number);
        var r = 86400 - ((p[0] % 24) * 3600 + p[1] * 60 + p[2]);
        var h = Math.floor(r / 3600), m = Math.floor(r % 3600 / 60), sec = r % 60, z = function (n) { return (n < 10 ? "0" : "") + n; };
        c.innerHTML = (F ? "Nouvelles images IA dans " : "New AI images in ") + "<b>" + z(h) + ":" + z(m) + ":" + z(sec) + "</b>";
        if (r <= 1) { clearInterval(chronoIt); c.textContent = F ? "C'est reparti ! Vous pouvez créer votre image." : "We're back! You can create your image."; }
      }
      if (chronoIt) clearInterval(chronoIt);
      tic(); chronoIt = setInterval(tic, 1000);
    }
    function pub() {
      $("ia-pub").hidden = false; $("ia-bonus").disabled = true; offreIA($("ia-pub").querySelector(".ia-carte") || $("ia-pub")); if (!$("ia-pub").querySelector(".ia-carte")) { var w = document.createElement("div"); w.className = "ia-carte"; while ($("ia-pub").firstChild) w.appendChild($("ia-pub").firstChild); $("ia-pub").appendChild(w); } $("ia-pub").classList.add("ia-plein"); document.documentElement.classList.add("ia-bloque");
      try { window.qrHit && window.qrHit("etape", "ia:bonus_vu"); } catch (e) {}
      var a = $("ia-pub").querySelector(".promo a"); if (a && !a._s) { a._s = 1; a.addEventListener("click", function () { try { window.qrHit && window.qrHit("etape", "logo_ia:pub_clic"); } catch (e) {} }); }
      var n = 10, tour = 2 * Math.PI * 19, ring = $("ia-anneau"); ring.style.strokeDasharray = tour; ring.style.strokeDashoffset = 0; $("ia-compte").textContent = n;
      var it = setInterval(function () { n--; $("ia-compte").textContent = Math.max(n, 0); ring.style.strokeDashoffset = tour * (1 - n / 10); if (n <= 0) { clearInterval(it); $("ia-compte").textContent = "✓"; $("ia-bonus").disabled = false; setCredit(true); } }, 1000);
    }
    $("ia-pub").addEventListener("click", function (e) { if (e.target === this && !$("ia-bonus").disabled) fermerPub(); });
    function fermerPub() { $("ia-pub").classList.remove("ia-plein"); document.documentElement.classList.remove("ia-bloque"); }
    // Aperçu de la pub de 10 s sans consommer de design (?voirpub=1)
    if (/[?&]voirpub=1/.test(location.search)) setTimeout(function () { $("sec-ia").open = true; pub(); }, 600);
    $("ia-go").addEventListener("click", function () { lancer(false); });
    $("ia-bonus").addEventListener("click", function () { fermerPub(); $("ia").scrollIntoView({ block: "center" }); lancer(true); });
    $("ia-desc").addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); $("ia-go").click(); } });
  })();
  // Case « Lien modifiable + statistiques » : bascule vers le QR code dynamique avec le lien déjà rempli
  (function () {
    var c = $("u-dyn"); if (!c) return;
    if (/\/r\/[a-z0-9]{6}$/.test(v("f-url"))) { c.parentNode.hidden = true; return; }
    c.addEventListener("change", function () {
      if (!c.checked) return;
      try { window.qrHit && window.qrHit("etape", "dyn:case"); } catch (e) {}
      var u = v("f-url"), cible = L === "fr" ? "/qr-code-dynamique/" : "/en/dynamic-qr-code/";
      location.href = cible + (u ? "?dest=" + encodeURIComponent(u) : "") + "#creer";
    });
  })();
  // Design d'un QR code dynamique : arrivée depuis « Personnaliser » dans le compte
  (function () {
    var ed = null; try { ed = JSON.parse(sessionStorage.getItem("qrd_edit") || "null"); } catch (e) {}
    var pu2 = ""; try { pu2 = new URLSearchParams(location.search).get("u") || ""; } catch (e) {}
    var m = /\/r\/([a-z0-9]{6})$/.exec(pu2); if (!m) return;
    var tok = null; try { tok = localStorage.getItem("qrd_t"); } catch (e) {}
    if (!tok) return;
    if (!ed || ed.id !== m[1]) ed = { id: m[1], nom: "", style: null };
    var F = L === "fr";
    var compte = F ? "/qr-code-dynamique/" : "/en/dynamic-qr-code/";
    $("f-url").value = pu2; $("f-url").readOnly = true;
    var S = ed.style || {};
    if (S.fg) $("c-fg").value = S.fg; if (S.eye) $("c-eye").value = S.eye; if (S.bg) $("c-bg").value = S.bg;
    $("c-transp").checked = !!S.transp; $("c-grad").checked = !!S.grad; if (S.fg2) $("c-fg2").value = S.fg2; $("c-fg2").parentNode.parentNode.hidden = !S.grad;
    if (S.dots) $("s-dots").value = S.dots; if (S.eyes) $("s-eye").value = S.eyes; if (S.eyedot) $("s-eyedot").value = S.eyedot;
    if (S.logo) { if (/^data:/.test(S.logo)) { logo = S.logo; $("logo-x").hidden = false; } else choisirLogo(S.logo); }
    try { $("plus").open = true; } catch (e) {}
    // Même page que le générateur classique, avec « QR code dynamique » sélectionné
    var ch = document.querySelectorAll(".choix .choix-item");
    if (ch.length === 2) {
      ch[0].classList.remove("actif"); ch[0].removeAttribute("aria-current"); ch[0].style.cursor = "pointer";
      ch[0].addEventListener("click", function () { try { sessionStorage.removeItem("qrd_edit"); } catch (e) {} location.href = F ? "/" : "/en/"; });
      ch[1].classList.add("actif"); ch[1].setAttribute("aria-current", "true"); ch[1].setAttribute("href", compte);
      var fl = ch[1].querySelector(".choix-fleche"); if (fl) fl.hidden = true;
    }
    var og = document.querySelector(".onglets"); if (og) og.hidden = true;
    var b = document.createElement("div"); b.className = "dynmode";
    b.innerHTML = '<p><b>' + (ed.neuf ? (F ? "QR code dynamique créé" : "Dynamic QR code created") : (F ? "Design de votre QR code dynamique" : "Design of your dynamic QR code")) + (ed.nom ? " « " + ed.nom.replace(/[<>&]/g, "") + " »" : "") + '</b><br>' +
      (F ? "Choisissez couleurs, formes et logo, puis enregistrez : le design sera gardé dans votre compte. Le lien se change depuis le compte." : "Pick colors, shapes and logo, then save: the design is kept in your account. The link is changed from your account.") + '</p>' +
      '<button type="button" class="btn" id="dyn-save">' + (F ? "Enregistrer le design" : "Save the design") + '</button> <a href="' + compte + '">' + (F ? "Retour à mes QR codes" : "Back to my QR codes") + '</a> <span id="dyn-ok" class="petit" role="status"></span>';
    $("btns").parentNode.insertBefore(b, $("btns"));
    function petitLogo(cb) {
      var sel = document.querySelector('#galerie button[aria-pressed="true"]');
      if (sel) return cb(sel.dataset.f);
      if (!logo) return cb("");
      if (!/^data:/.test(logo)) return cb("");
      var im = new Image(); im.onload = function () { var k = Math.min(1, 256 / Math.max(im.width, im.height)); var cv = document.createElement("canvas"); cv.width = Math.round(im.width * k) || 256; cv.height = Math.round(im.height * k) || 256; cv.getContext("2d").drawImage(im, 0, 0, cv.width, cv.height); cb(cv.toDataURL("image/png")); };
      im.onerror = function () { cb(""); }; im.src = logo;
    }
    $("dyn-save").addEventListener("click", function () {
      var bt = this, ok = $("dyn-ok"); bt.disabled = true; ok.textContent = "";
      petitLogo(function (lg) {
        var st = { fg: $("c-fg").value, eye: $("c-eye").value, bg: $("c-bg").value, transp: $("c-transp").checked, grad: $("c-grad").checked, fg2: $("c-fg2").value, dots: $("s-dots").value, eyes: $("s-eye").value, eyedot: $("s-eyedot").value, logo: lg };
        fetch("https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/qrdyn", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ action: "style", t: tok, id: ed.id, style: st }) })
          .then(function (r) { return r.json(); }).catch(function () { return { ok: false }; })
          .then(function (j) {
            bt.disabled = false;
            if (j.ok) { ok.innerHTML = (F ? "Design enregistré. " : "Design saved. ") + '<a href="' + compte + '">' + (F ? "Voir mes QR codes" : "See my QR codes") + "</a>"; try { sessionStorage.setItem("qrd_edit", JSON.stringify({ id: ed.id, nom: ed.nom, style: st })); window.qrHit && window.qrHit("etape", "dyn:design"); } catch (e) {} }
            else ok.textContent = j.raison === "jeton" ? (F ? "Session expirée, reconnectez-vous dans votre compte." : "Session expired, log in again.") : (F ? "Ça n'a pas marché, réessayez." : "That didn't work, try again.");
          });
      });
    });
  })();
  maj();
})();
try{if(matchMedia('(min-width:861px)').matches)document.getElementById('plus').open=true}catch(e){}
try{if(matchMedia('(min-width:861px)').matches)document.querySelectorAll('details.bloc').forEach(function(d){d.open=true})}catch(e){}
/* Vidéo de démo : chargée et lancée seulement quand elle arrive à l'écran (ne ralentit pas la page) */
(function () {
  var v = document.querySelector(".demo video"); if (!v) return;
  var reduit = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function go() { if (!v.src) { v.src = v.getAttribute("data-src"); v.load(); } if (!reduit) { var pr = v.play(); if (pr && pr.catch) pr.catch(function () { v.controls = true; }); } else v.controls = true; }
  v.addEventListener("error", function () { v.controls = true; }, true);
  if (!("IntersectionObserver" in window)) return go();
  new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) go(); else if (v.src) v.pause(); }); }, { rootMargin: "100px" }).observe(v);
})();
