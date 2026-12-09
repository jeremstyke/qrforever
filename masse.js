/* Génération de QR codes en masse : tout se fait dans le navigateur, rien n'est envoyé. */
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var MAX = 1000, lignes = [], fichierRows = null;
  var compteListe = "";
  function compter() { var sig = lignes.length + "|" + lignes.map(function (l) { return l.c; }).join("\n"); if (sig === compteListe) return; compteListe = sig; try { window.qrCompter && window.qrCompter(lignes.length); } catch (e) {} }
  function hit(t) { try { window.qrHit && window.qrHit("etape", "masse:" + t); } catch (e) {} }

  /* ---------- Lecture des données ---------- */
  function ressembleContenu(s) { return /^(https?:\/\/|www\.|mailto:|tel:|WIFI:|BEGIN:|sms:|geo:)/i.test(s) || /^[^\s]+\.[a-z]{2,}(\/|$)/i.test(s); }
  function depuisTexte() {
    var out = [];
    $("m-liste").value.split(/\r?\n/).forEach(function (l) {
      l = l.trim(); if (!l) return;
      var nom = "", c = l, k = l.indexOf("\t");
      if (k < 0) { var m = l.match(/^([^;]{1,80});\s*(.+)$/); if (m && !ressembleContenu(m[1].trim())) k = -2, nom = m[1].trim(), c = m[2].trim(); }
      if (k >= 0) { nom = l.slice(0, k).trim(); c = l.slice(k + 1).trim(); }
      if (c) out.push({ nom: nom, c: c });
    });
    return out;
  }
  function depuisFichier() {
    if (!fichierRows) return [];
    var ci = +$("m-col").value, ni = $("m-colnom").value === "" ? -1 : +$("m-colnom").value;
    var rows = fichierRows.slice($("m-titres").checked ? 1 : 0), out = [];
    rows.forEach(function (r) { var c = String(r[ci] == null ? "" : r[ci]).trim(); if (c) out.push({ nom: ni >= 0 ? String(r[ni] == null ? "" : r[ni]).trim() : "", c: c }); });
    return out;
  }
  function lire() {
    var src = $("m-mode-f").classList.contains("on") ? depuisFichier() : depuisTexte();
    var trop = src.length > MAX; lignes = src.slice(0, MAX);
    $("m-compte").textContent = lignes.length ? (lignes.length + " QR code" + (lignes.length > 1 ? "s" : "") + " à créer" + (trop ? " (limité aux " + MAX + " premiers)" : "")) : "Aucune ligne pour l'instant.";
    $("m-actions").hidden = !lignes.length;
    apercu();
  }

  function remplirColonnes() {
    var h = fichierRows[0] || [], n = 0; fichierRows.forEach(function (r) { n = Math.max(n, r.length); });
    var opts = "", best = 0;
    for (var i = 0; i < n; i++) {
      var t = $("m-titres").checked && h[i] != null && String(h[i]).trim() ? String(h[i]).trim().slice(0, 30) : "Colonne " + String.fromCharCode(65 + (i % 26)) + (i >= 26 ? Math.floor(i / 26) : "");
      opts += '<option value="' + i + '">' + t.replace(/[<>&"]/g, "") + "</option>";
      if (fichierRows[1] && ressembleContenu(String(fichierRows[1][i] || ""))) best = best || i;
    }
    $("m-col").innerHTML = opts; $("m-col").value = String(best);
    $("m-colnom").innerHTML = '<option value="">Aucun</option>' + opts;
    $("m-colnom").value = n > 1 ? String(best === 0 ? 1 : 0) : "";
    $("m-cols").hidden = false;
  }
  function chargerScript(src, cb) { var s = document.createElement("script"); s.src = src; s.onload = cb; s.onerror = function () { erreur("Le lecteur de fichiers n'a pas pu se charger. Vérifiez votre connexion."); }; document.head.appendChild(s); }
  function fichier(f) {
    erreur(""); $("m-fnom").textContent = f.name;
    var go = function () {
      var r = new FileReader();
      r.onload = function () {
        try {
          var wb = XLSX.read(new Uint8Array(r.result), { type: "array" });
          var ws = wb.Sheets[wb.SheetNames[0]];
          fichierRows = XLSX.utils.sheet_to_json(ws, { header: 1, blankrows: false, raw: false });
          if (!fichierRows.length) { erreur("Ce fichier est vide."); return; }
          remplirColonnes(); lire(); hit("import");
        } catch (e) { erreur("Impossible de lire ce fichier. Essayez un fichier Excel (.xlsx) ou CSV."); }
      };
      r.readAsArrayBuffer(f);
    };
    if (window.XLSX) go(); else chargerScript("/vendor/xlsx.mini.min.js", go);
  }

  /* ---------- Création des QR codes ---------- */
  function opts(data, size) {
    var fg = $("m-fg").value, st = $("m-forme").value;
    return { width: size, height: size, type: "canvas", margin: Math.round(size * 0.04), data: data,
      qrOptions: { errorCorrectionLevel: "M" },
      dotsOptions: { type: st, color: fg }, backgroundOptions: { color: $("m-bg").value },
      cornersSquareOptions: { type: st === "square" ? "square" : "extra-rounded", color: fg },
      cornersDotOptions: { type: st === "square" ? "square" : "dot", color: fg } };
  }
  function legende(l) { var m = $("m-leg").value; return m === "nom" ? (l.nom || "") : m === "contenu" ? l.c : ""; }
  function png(l, size) {
    return new QRCodeStyling(opts(l.c, size)).getRawData("png").then(function (blob) {
      var cap = legende(l); if (!cap) return blob;
      return new Promise(function (ok) {
        var img = new Image(); img.onload = function () {
          var h = Math.round(size * 0.16), cv = document.createElement("canvas"); cv.width = size; cv.height = size + h;
          var g = cv.getContext("2d"); g.fillStyle = $("m-bg").value; g.fillRect(0, 0, cv.width, cv.height); g.drawImage(img, 0, 0, size, size);
          g.fillStyle = $("m-fg").value; g.font = "700 " + Math.round(size * 0.065) + "px system-ui, -apple-system, Segoe UI, Roboto, sans-serif";
          g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(cap.length > 40 ? cap.slice(0, 39) + "…" : cap, size / 2, size + h / 2 - size * 0.02, size * 0.94);
          URL.revokeObjectURL(img.src); cv.toBlob(ok, "image/png");
        }; img.src = URL.createObjectURL(blob);
      });
    });
  }
  function svg(l) {
    var o = opts(l.c, 1024); o.type = "svg";
    return new QRCodeStyling(o).getRawData("svg").then(function (b) { return b.text(); }).then(function (s) {
      var cap = legende(l); if (!cap) return s;
      var inner = s.replace(/^[\s\S]*?<svg/, '<svg x="0" y="0"'), t = cap.replace(/[<>&"]/g, function (c) { return { "<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;" }[c]; });
      return '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1188" viewBox="0 0 1024 1188"><rect width="1024" height="1188" fill="' + $("m-bg").value + '"/>' + inner +
        '<text x="512" y="1100" text-anchor="middle" dominant-baseline="middle" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif" font-weight="700" font-size="64" fill="' + $("m-fg").value + '">' + t + "</text></svg>";
    });
  }
  function nomFichier(l, i, vus) {
    var base = (l.nom || "").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-zA-Z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 60).toLowerCase();
    if (!base) base = "qr-code-" + String(i + 1).padStart(String(lignes.length).length, "0");
    var n = base, k = 2; while (vus[n]) n = base + "-" + k++; vus[n] = 1; return n;
  }

  function apercu() {
    var z = $("m-apercu"); z.innerHTML = "";
    lignes.slice(0, 8).forEach(function (l) {
      var d = document.createElement("figure"); z.appendChild(d);
      png(l, 220).then(function (b) { var im = new Image(); im.alt = "QR code : " + l.c; im.src = URL.createObjectURL(b); d.appendChild(im);
        if ($("m-leg").value === "aucune") { var cap = document.createElement("figcaption"); cap.textContent = l.nom || l.c; d.appendChild(cap); } });
    });
    $("m-plus").textContent = lignes.length > 8 ? "Aperçu des 8 premiers sur " + lignes.length + "." : "";
  }

  var occupe = false;
  function prog(i, n) { $("m-prog").hidden = false; $("m-prog-bar").style.width = Math.round(100 * i / n) + "%"; $("m-prog-txt").textContent = i + " / " + n; }
  function fin(msg) { occupe = false; $("m-zip").disabled = $("m-pdf").disabled = false; $("m-prog-txt").textContent = msg; }
  function telecharger(blob, nom) { var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = nom; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000); }
  function erreur(t) { $("m-err").textContent = t; $("m-err").hidden = !t; }

  function zip() {
    if (occupe || !lignes.length) return; occupe = true; $("m-zip").disabled = $("m-pdf").disabled = true; erreur("");
    var z = new JSZip(), vus = {}, fmt = $("m-fmt").value, size = +$("m-taille").value, i = 0, n = lignes.length;
    (function suite() {
      if (i >= n) {
        $("m-prog-txt").textContent = "Compression…";
        return z.generateAsync({ type: "blob" }).then(function (b) { telecharger(b, "qr-codes.zip"); fin(n + " QR codes prêts dans qr-codes.zip"); hit("zip:" + fmt + ":" + n); compter(); });
      }
      var l = lignes[i], nom = nomFichier(l, i, vus);
      (fmt === "svg" ? svg(l).then(function (s) { z.file(nom + ".svg", s); }) : png(l, size).then(function (b) { z.file(nom + ".png", b); }))
        .then(function () { i++; prog(i, n); setTimeout(suite, 0); })
        .catch(function () { fin(""); erreur("La ligne " + (i + 1) + " n'a pas pu être transformée en QR code (contenu trop long ?)."); });
    })();
  }

  function pdf() {
    if (occupe || !lignes.length) return; occupe = true; $("m-zip").disabled = $("m-pdf").disabled = true; erreur("");
    var g = $("m-grille").value.split("x"), cols = +g[0], rangs = +g[1], parPage = cols * rangs;
    var doc = new jspdf.jsPDF({ unit: "mm", format: "a4" }), W = 210, H = 297, marge = 10;
    var cw = (W - 2 * marge) / cols, ch = (H - 2 * marge) / rangs, cap = $("m-leg").value !== "aucune";
    var cote = Math.min(cw - 8, ch - (cap ? 14 : 8)), coupe = $("m-coupe").checked, i = 0, n = lignes.length;
    doc.setFont("helvetica", "bold");
    (function suite() {
      if (i >= n) { telecharger(doc.output("blob"), "qr-codes.pdf"); fin(n + " QR codes sur " + Math.ceil(n / parPage) + " page" + (n > parPage ? "s" : "") + " : qr-codes.pdf"); hit("pdf:" + $("m-grille").value + ":" + n); compter(); return; }
      var l = lignes[i], k = i % parPage;
      if (k === 0 && i > 0) doc.addPage();
      if (k === 0 && coupe) { doc.setDrawColor(200); doc.setLineDashPattern([1, 1.5], 0); for (var c = 1; c < cols; c++) doc.line(marge + c * cw, marge, marge + c * cw, H - marge); for (var r = 1; r < rangs; r++) doc.line(marge, marge + r * ch, W - marge, marge + r * ch); doc.setLineDashPattern([], 0); }
      var x = marge + (k % cols) * cw, y = marge + Math.floor(k / cols) * ch;
      new QRCodeStyling(opts(l.c, 600)).getRawData("png").then(function (b) {
        return new Promise(function (ok) { var fr = new FileReader(); fr.onload = function () { ok(fr.result); }; fr.readAsDataURL(b); });
      }).then(function (url) {
        doc.addImage(url, "PNG", x + (cw - cote) / 2, y + 4, cote, cote);
        var t = legende(l);
        if (t) { doc.setFontSize(cols >= 4 ? 8 : 10); doc.setTextColor($("m-fg").value); doc.text(doc.splitTextToSize(t, cw - 6).slice(0, 2), x + cw / 2, y + 4 + cote + 5, { align: "center" }); }
        i++; prog(i, n); setTimeout(suite, 0);
      }).catch(function () { fin(""); erreur("La ligne " + (i + 1) + " n'a pas pu être transformée en QR code (contenu trop long ?)."); });
    })();
  }

  /* ---------- Branchements ---------- */
  function mode(f) {
    $("m-mode-t").classList.toggle("on", !f); $("m-mode-f").classList.toggle("on", f);
    $("m-mode-t").setAttribute("aria-pressed", String(!f)); $("m-mode-f").setAttribute("aria-pressed", String(f));
    $("m-zone-t").hidden = f; $("m-zone-f").hidden = !f; lire();
  }
  var t0; function plusTard() { clearTimeout(t0); t0 = setTimeout(lire, 400); }
  $("m-mode-t").onclick = function () { mode(false); };
  $("m-mode-f").onclick = function () { mode(true); };
  $("m-liste").addEventListener("input", plusTard);
  $("m-fichier").addEventListener("change", function () { if (this.files[0]) fichier(this.files[0]); });
  ["m-col", "m-colnom"].forEach(function (id) { $(id).addEventListener("change", lire); });
  $("m-titres").addEventListener("change", function () { if (fichierRows) { remplirColonnes(); lire(); } });
  ["m-fg", "m-bg", "m-forme", "m-leg"].forEach(function (id) { $(id).addEventListener("change", apercu); });
  $("m-fmt").addEventListener("change", function () { $("m-taille-b").hidden = this.value === "svg"; });
  $("m-zip").onclick = zip; $("m-pdf").onclick = pdf;
  $("m-exemple").onclick = function () {
    mode(false);
    $("m-liste").value = "Table 1;https://monresto.fr/menu?table=1\nTable 2;https://monresto.fr/menu?table=2\nTable 3;https://monresto.fr/menu?table=3\nTable 4;https://monresto.fr/menu?table=4";
    lire();
  };
  lire();
})();
