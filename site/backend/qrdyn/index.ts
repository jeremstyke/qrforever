// QR Code Gratuit : QR codes dynamiques (compte par code e-mail, codes illimités, scans illimités).
// La redirection passe par la fonction SQL qrd_go (appelée depuis 404.html du site).
import { createClient } from "npm:@supabase/supabase-js@2";
const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const ORIGINS = ["https://jdjweb.app", "https://qrcodegratuit.org", "https://www.qrcodegratuit.org", "https://jeremstyke.github.io", "http://localhost:8765"];
const SITE = "https://qrcodegratuit.org";
const ALPHA = "abcdefghjkmnpqrstuvwxyz23456789";
const PAR_JOUR = 50; // codes illimités ; seul garde-fou anti-spam : 50 créations par jour et par compte
let AKEY = "";
const SECRET = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || "x";
const EMAIL = /^[^\s@<>"]{1,64}@[^\s@<>"]{1,190}\.[a-z]{2,24}$/i;
const ID = /^[a-z0-9]{6}$/;

// 13 déc 2026 : QR Code Panda Pro (abonnement Apple), abandonné le soir même : la vérification ci-dessous ne sert plus.
// L'appli envoie la transaction signée par Apple (JWS StoreKit 2) ; on vérifie la chaîne de certificats jusqu'à la racine Apple,
// la signature, l'appli, le produit et la date de fin. Les QR codes déjà créés restent modifiables gratuitement.
import { X509Certificate } from "npm:@peculiar/x509@1";
const PANDA_BUNDLE = "fr.qrcodegratuit.panda";
const PANDA_PRO = ["fr.qrcodegratuit.panda.pro.mensuel", "fr.qrcodegratuit.panda.pro.annuel"];
let AP_RACINE: Uint8Array | null = null;
const apB64u = (s: string) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/") + "===".slice((s.length + 3) % 4)), (c) => c.charCodeAt(0));
const apB64 = (s: string) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
const apEgal = (a: Uint8Array, b: Uint8Array) => a.length === b.length && a.every((x, i) => x === b[i]);
async function proApple(jws: unknown): Promise<boolean> {
  try {
    const p = String(jws || "").split(".");
    if (p.length !== 3) return false;
    const h = JSON.parse(new TextDecoder().decode(apB64u(p[0])));
    if (h.alg !== "ES256" || !Array.isArray(h.x5c) || h.x5c.length < 3) return false;
    if (!AP_RACINE) { const r = await fetch("https://www.apple.com/certificateauthority/AppleRootCA-G3.cer"); if (!r.ok) return false; AP_RACINE = new Uint8Array(await r.arrayBuffer()); }
    if (!apEgal(apB64(h.x5c[2]), AP_RACINE)) return false;
    const [feuille, inter, racine] = h.x5c.slice(0, 3).map((x: string) => new X509Certificate(x));
    if (!(await inter.verify({ publicKey: racine.publicKey, signatureOnly: true })) || !(await feuille.verify({ publicKey: inter.publicKey, signatureOnly: true }))) return false;
    const cle = await crypto.subtle.importKey("spki", feuille.publicKey.rawData, { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"]);
    const ok = await crypto.subtle.verify({ name: "ECDSA", hash: "SHA-256" }, cle, apB64u(p[2]), new TextEncoder().encode(p[0] + "." + p[1]));
    if (!ok) return false;
    const d = JSON.parse(new TextDecoder().decode(apB64u(p[1])));
    return d.bundleId === PANDA_BUNDLE && PANDA_PRO.includes(d.productId) && !d.revocationDate && Number(d.expiresDate || 0) > Date.now();
  } catch { return false; }
}

function cors(req: Request) {
  const o = req.headers.get("origin") || "";
  return { "Access-Control-Allow-Origin": ORIGINS.includes(o) ? o : SITE, "Access-Control-Allow-Headers": "content-type", "Access-Control-Allow-Methods": "POST,OPTIONS", "Vary": "Origin" };
}
async function sha(s: string) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
}
function nouvelId() { const a = new Uint8Array(6); crypto.getRandomValues(a); return [...a].map((x) => ALPHA[x % ALPHA.length]).join(""); }
function propre(x: unknown, n: number) { return String(x ?? "").replace(/[\u0000-\u001f\u007f<>]/g, "").trim().slice(0, n); }

function nettoyer(brut: string): { url?: string; hote?: string; refus?: string } {
  let v = String(brut || "").trim().replace(/[\u0000-\u001f\u007f]/g, "");
  if (!v) return { refus: "vide" };
  if (v.length > 2000) return { refus: "long" };
  if (!/^[a-z][a-z0-9+.-]*:/i.test(v)) v = "https://" + v;
  let u: URL;
  try { u = new URL(v); } catch { return { refus: "invalide" }; }
  if (u.protocol !== "https:" && u.protocol !== "http:") return { refus: "protocole" };
  if (u.username || u.password) return { refus: "invalide" };
  const h = u.hostname.toLowerCase().replace(/\.$/, "");
  if (!h.includes(".") || /^[\d.]+$/.test(h) || h.includes(":") || h === "localhost" || /\.(local|internal|localhost)$/.test(h)) return { refus: "invalide" };
  if (h === "qrcodegratuit.org" || h === "www.qrcodegratuit.org") return { refus: "boucle" };
  return { url: u.toString(), hote: h.replace(/^www\./, "") };
}
// Liste de blocage partagée avec Hoplien + Google Safe Browsing si une clé existe
async function bloque(hote: string) {
  const parts = hote.split("."), cands: string[] = [];
  for (let i = 0; i < parts.length - 1; i++) cands.push(parts.slice(i).join("."));
  const { data } = await sb.from("hop_bloques").select("hote,motif").in("hote", cands).limit(1);
  return !!(data && data.length);
}
let GSB = "";
async function dangereux(url: string) {
  if (!GSB) { const { data } = await sb.from("tm_cfg").select("v").eq("k", "gsb_key").maybeSingle(); GSB = data?.v || "-"; }
  if (GSB === "-") return false;
  try {
    const r = await fetch(`https://safebrowsing.googleapis.com/v4/threatMatches:find?key=${GSB}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({
      client: { clientId: "qrcodegratuit", clientVersion: "1.0" },
      threatInfo: { threatTypes: ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE", "POTENTIALLY_HARMFUL_APPLICATION"], platformTypes: ["ANY_PLATFORM"], threatEntryTypes: ["URL"], threatEntries: [{ url }] } }) });
    if (!r.ok) return false;
    const j = await r.json();
    return !!(j.matches && j.matches.length);
  } catch { return false; }
}


// 9 déc 2026 : vérification Safe Browsing par lots (jusqu'à 500 adresses), pour la création en masse
async function dangereuxLot(urls: string[]): Promise<Set<string>> {
  const out = new Set<string>();
  if (!GSB) { const { data } = await sb.from("tm_cfg").select("v").eq("k", "gsb_key").maybeSingle(); GSB = data?.v || "-"; }
  if (GSB === "-" || !urls.length) return out;
  try {
    const r = await fetch(`https://safebrowsing.googleapis.com/v4/threatMatches:find?key=${GSB}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({
      client: { clientId: "qrcodegratuit", clientVersion: "1.0" },
      threatInfo: { threatTypes: ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE", "POTENTIALLY_HARMFUL_APPLICATION"], platformTypes: ["ANY_PLATFORM"], threatEntryTypes: ["URL"], threatEntries: urls.slice(0, 500).map((url) => ({ url })) } }) });
    if (!r.ok) return out;
    const j = await r.json();
    (j.matches || []).forEach((m: any) => { if (m?.threat?.url) out.add(m.threat.url); });
  } catch { /* rien */ }
  return out;
}
// Jeton de session signé (pas de mot de passe)
const b64u = (x: string) => btoa(unescape(encodeURIComponent(x))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const deb64u = (x: string) => { try { return decodeURIComponent(escape(atob(x.replace(/-/g, "+").replace(/_/g, "/")))); } catch { return ""; } };
async function jeton(email: string) { const exp = Math.floor(Date.now() / 1000) + 180 * 86400; return `${b64u(email)}.${exp}.${(await sha(`qrdc|${email}|${exp}|${SECRET}`)).slice(0, 32)}`; }
async function lireJeton(t: string) {
  const m = /^([A-Za-z0-9_-]{4,400})\.(\d{9,11})\.([a-f0-9]{32})$/.exec(String(t || ""));
  if (!m || +m[2] < Date.now() / 1000) return null;
  const e = deb64u(m[1]).toLowerCase();
  if (!EMAIL.test(e) || (await sha(`qrdc|${e}|${m[2]}|${SECRET}`)).slice(0, 32) !== m[3]) return null;
  const { data: sup } = await sb.from("qrd_supprimes").select("at").eq("email_hash", await sha("qrde|" + e)).maybeSingle();
  if (sup && (+m[2] - 180 * 86400) * 1000 <= new Date(sup.at).getTime()) return null;
  return e;
}
async function envoyer(to: string, sujet: string, html: string, text: string, marque = "QR Code Panda", desabo = "") {
  const { data } = await sb.from("tm_cfg").select("k,v").in("k", ["resend_cvlibre", "resend_qoaq"]);
  const cles: Record<string, string> = {}; (data || []).forEach((x: any) => { cles[x.k] = x.v; });
  const essais: [string, string][] = [["resend_cvlibre", `${marque} <nepasrepondre@cvlibre.com>`], ["resend_qoaq", `${marque} <nepasrepondre@qui-offre-a-qui.fr>`]];
  for (const [k, from] of essais) {
    if (!cles[k]) continue;
    try {
      const r = await fetch("https://api.resend.com/emails", { method: "POST", headers: { Authorization: `Bearer ${cles[k]}`, "Content-Type": "application/json" }, body: JSON.stringify({ from, to: [to], subject: sujet, html, text, ...(desabo ? { headers: { "List-Unsubscribe": `<${desabo}>` } } : {}) }) });
      if (r.ok) return true;
      console.log("resend", from, (await r.text()).slice(0, 200));
    } catch (e) { console.log("resend", String(e).slice(0, 200)); }
  }
  return false;
}
const moisCourant = () => new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" }).slice(0, 7);
async function mesCodes(em: string) {
  const { data: cs } = await sb.from("qrd_codes").select("id,nom,dest,scans,dernier_scan,created_at,style").eq("email", em).order("created_at", { ascending: false }).limit(2000);
  const { data: m } = await sb.from("qrd_mois").select("n").eq("email", em).eq("mois", moisCourant()).maybeSingle();
  return { codes: cs || [], mois: m?.n || 0, max_codes: 0 };
}

// Limite par personne levée temporairement (tm_cfg qr_ia_sans_limite = date de fin ISO), décidée par Jeremy
let SL: { t: number; v: boolean } = { t: 0, v: false };
async function sansLimite() {
  if (Date.now() - SL.t < 60000) return SL.v;
  const { data } = await sb.from("tm_cfg").select("v").eq("k", "qr_ia_sans_limite").maybeSingle();
  SL = { t: Date.now(), v: !!data?.v && Date.parse(data.v) > Date.now() };
  return SL.v;
}

// ---------- Offres payantes (Gumroad) : Pro mensuel kxpxqe, Pro annuel ugbowk, pack 20 images IA jilebj ----------
const PRODUITS: Record<string, "mois" | "an" | "pack"> = { kxpxqe: "mois", ugbowk: "an", jilebj: "pack", wbliap: "pack" }; // 9 déc : pack FR publié = wbliap
const PRO_IA_MOIS = 100;
async function alerteJeremy(sujet: string, lignes: string[]) {
  if (lignes.some((l) => l.includes("test@qrcodegratuit.org"))) return; // achats de test : pas d'e-mail
  const html = `<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5"><b>${sujet}</b><br>${lignes.join("<br>")}</div>`;
  try { await envoyer("juryjeremy@gmail.com", sujet, html, sujet + "\n" + lignes.join("\n"), "QR Code Gratuit"); } catch { /* rien */ }
}
async function paiement(f: URLSearchParams) {
  const perm = `${f.get("product_permalink") || ""} ${f.get("permalink") || ""}`;
  const cle = Object.keys(PRODUITS).find((k) => perm.includes(k));
  if (!cle) return { ok: true, skip: true };
  const type = PRODUITS[cle];
  const res = String(f.get("resource_name") || "sale");
  const mailA = String(f.get("email") || "").toLowerCase().trim().slice(0, 254);
  const compte = String(f.get("url_params[compte]") || "").toLowerCase().trim().slice(0, 254);
  let em = "";
  for (const e of [compte, mailA]) { if (!e || em) continue; const { data } = await sb.from("qrd_comptes").select("email").eq("email", e).maybeSingle(); if (data) em = data.email; }
  // Pas encore de compte : on le crée avec l'e-mail de l'achat (la personne se connecte ensuite avec cet e-mail)
  if (!em && EMAIL.test(mailA)) { await sb.from("qrd_comptes").upsert({ email: mailA }, { onConflict: "email" }); em = mailA; }
  if (!em) { await alerteJeremy("⚠️ QR Code Gratuit : paiement sans e-mail valide", [`Produit : ${cle}`, `Type : ${res}`]); return { ok: false }; }
  const sale = String(f.get("sale_id") || "").slice(0, 80);
  const prix = `${(Number(f.get("price") || 0) / 100).toFixed(2)} ${f.get("currency") || ""}`;
  const rembourse = f.get("refunded") === "true" || f.get("disputed") === "true" || f.get("chargebacked") === "true";
  const { data: c } = await sb.from("qrd_comptes").select("credits,pro_jusqu").eq("email", em).maybeSingle();
  if (type === "pack") {
    if (rembourse) {
      if (sale) await sb.from("qrd_achats").update({ rembourse: true }).eq("sale_id", sale);
      const { data: rr } = await sb.from("qrd_comptes").select("rates").eq("email", em).maybeSingle();
      await sb.from("qrd_comptes").update({ credits: Math.max(0, (c?.credits || 0) - 20), rates: Math.max(0, (rr?.rates || 0) - 5) }).eq("email", em);
      await alerteJeremy("↩️ QR Code Gratuit : pack remboursé", [`Compte : ${em}`]);
      return { ok: true };
    }
    if (sale) { const { data: deja } = await sb.from("qrd_achats").select("sale_id").eq("sale_id", sale).maybeSingle(); if (deja) return { ok: true, deja: true }; }
    await sb.from("qrd_achats").insert({ sale_id: sale || crypto.randomUUID(), email: em, produit: cle, ressource: res, prix });
    const { data: rr } = await sb.from("qrd_comptes").select("rates").eq("email", em).maybeSingle();
    await sb.from("qrd_comptes").update({ credits: (c?.credits || 0) + 20, rates: (rr?.rates || 0) + 5 }).eq("email", em); // 9 déc : 5 images « ratées » à refaire par pack
    await alerteJeremy("💶 QR Code Gratuit : pack de 20 images vendu", [`Compte : ${em}`, `Prix : ${prix}`, "Crédits ajoutés automatiquement."]);
    return { ok: true };
  }
  const sub = String(f.get("subscription_id") || "").slice(0, 80);
  if (rembourse || res === "subscription_ended") {
    await sb.from("qrd_comptes").update({ pro_jusqu: new Date().toISOString() }).eq("email", em);
    if (sale && rembourse) await sb.from("qrd_achats").update({ rembourse: true }).eq("sale_id", sale);
    await alerteJeremy(rembourse ? "↩️ QR Code Gratuit Pro remboursé" : "QR Code Gratuit Pro terminé", [`Compte : ${em}`, "Le compte est repassé en gratuit."]);
    return { ok: true };
  }
  if (res === "cancellation") {
    await alerteJeremy("QR Code Gratuit Pro : résiliation (actif jusqu'à la fin de la période)", [`Compte : ${em}`]);
    return { ok: true };
  }
  if (sale) { const { data: deja } = await sb.from("qrd_achats").select("sale_id").eq("sale_id", sale).maybeSingle(); if (deja) return { ok: true, deja: true }; }
  const base = Math.max(Date.now(), c?.pro_jusqu ? Date.parse(c.pro_jusqu) : 0);
  const fin = new Date(base + (type === "an" ? 368 : 32) * 864e5).toISOString();
  await sb.from("qrd_comptes").update({ pro_jusqu: fin, ...(sub ? { pro_sub: sub } : {}) }).eq("email", em);
  await sb.from("qrd_achats").insert({ sale_id: sale || crypto.randomUUID(), email: em, produit: cle, ressource: res, prix });
  await alerteJeremy(`💶 QR Code Gratuit Pro ${type === "an" ? "annuel" : "mensuel"} payé`, [`Compte : ${em}`, `Prix : ${prix}`, `Actif jusqu'au : ${fin.slice(0, 10)}`, "Activation automatique."]);
  return { ok: true };
}
// Droits payants d'un utilisateur connecté (jeton facultatif)
async function droits(t: unknown) {
  const em = t ? await lireJeton(String(t)) : null;
  if (!em) return null;
  const { data: c } = await sb.from("qrd_comptes").select("pro_jusqu,credits,pro_ia_mois,pro_ia_n,pro_sub,rates").eq("email", em).maybeSingle();
  const mois = moisCourant();
  return { rates: c?.rates || 0, em, pro: !!c?.pro_jusqu && Date.parse(c.pro_jusqu) > Date.now(), jusqu: c?.pro_jusqu || null, sub: c?.pro_sub || null, credits: c?.credits || 0, proN: c?.pro_ia_mois === mois ? c?.pro_ia_n || 0 : 0, mois };
}
type Droits = Awaited<ReturnType<typeof droits>>;
// Décide si une image IA peut être faite : Pro (100/mois), gratuit (quota du jour), crédit du pack, ou pub
async function porte(n: number, bonus: boolean, dr: Droits, gratuits: number, plafond: number): Promise<{ mode?: string; refus?: Record<string, unknown> }> {
  if (dr?.pro) return dr.proN >= PRO_IA_MOIS ? { refus: { ok: false, raison: "max_pro", n } } : { mode: "pro" };
  if (n < gratuits) return { mode: "gratuit" };
  if (dr && dr.credits > 0) return { mode: "credit" };
  if (n >= plafond && !(await sansLimite())) return { refus: { ok: false, raison: "max", n } };
  if (!bonus) return { refus: { ok: false, raison: "quota", n } };
  return { mode: "pub" };
}
async function consommer(dr: Droits, mode?: string) {
  if (!dr) return;
  if (mode === "pro") await sb.from("qrd_comptes").update({ pro_ia_mois: dr.mois, pro_ia_n: dr.proN + 1 }).eq("email", dr.em);
  if (mode === "credit") await sb.from("qrd_comptes").update({ credits: Math.max(0, dr.credits - 1) }).eq("email", dr.em);
}

// ---------- Quota IA global (décision de Jeremy, 9 déc 18h : compteur commun de 3000 images IA par mois pour tout le site, ~30 €) ----------
// Au-delà, l'IA répond « revenez le mois prochain ». Valeur modifiable dans tm_cfg (qr_ia_par_mois). La table qrd_ia_cout garde n et un coût estimé par jour.
const COUT = { photo: 0.6, art: 4, logo: 6 };
let QJ: { t: number; n: number; max: number; day: string } = { t: 0, n: 0, max: 3000, day: "" };
async function quotaJour() {
  const auj = new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" });
  if (Date.now() - QJ.t < 15000 && QJ.day === auj) return QJ;
  const debut = auj.slice(0, 8) + "01";
  const { data: rows } = await sb.from("qrd_ia_cout").select("n").gte("day", debut).lte("day", auj);
  const { data: k } = await sb.from("tm_cfg").select("v").eq("k", "qr_ia_par_mois").maybeSingle();
  QJ = { t: Date.now(), n: (rows || []).reduce((a: number, r: { n: number }) => a + (r.n || 0), 0), max: Number(k?.v) || 3000, day: auj };
  return QJ;
}
async function budgetOk(_type: keyof typeof COUT) { const q = await quotaJour(); return q.n < q.max; }
async function depense(type: keyof typeof COUT) { await sb.rpc("qrd_ia_depense", { c: COUT[type] }); QJ.n++; }

Deno.serve(async (req) => {
  const H = cors(req);
  const J = (o: unknown, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { ...H, "Content-Type": "application/json" } });
  if (req.method === "OPTIONS") return new Response("ok", { headers: H });
  if (req.method !== "POST") return J({ ok: false }, 405);
  const pk = new URL(req.url).searchParams.get("gumroad");
  if (pk) {
    const { data: kc } = await sb.from("tm_cfg").select("v").eq("k", "qrd_ping_key").maybeSingle();
    if (!kc?.v || pk !== kc.v) return J({ ok: false }, 403);
    return J(await paiement(new URLSearchParams(await req.text())));
  }
  let b: any;
  try { b = await req.json(); } catch { return J({ ok: false, raison: "format" }, 400); }
  const ip = req.headers.get("cf-connecting-ip") || req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() || "?";
  const ipH = await sha("qrd|" + ip);

  // QR code « photo » IA : belle image IA + QR fondu (synchrone). Même quota que l'art (4 gratuites par jour, puis 4 de plus après une pub de 10 s chacune).
  // Si l'utilisateur est connecté et donne l'un de ses QR codes dynamiques (code), l'image est gardée dans son compte.
  // Jauge du bloc IA : nombre d'images IA déjà faites aujourd'hui par cette personne (4 par jour)
  if (b.action === "quota_ia") {
    const jr = new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" });
    const { data: q } = await sb.from("qrd_ia").select("n").eq("ip_h", ipH).eq("day", jr).maybeSingle();
    const qs = await quotaJour();
    const dr = await droits(b.t);
    return J({ ok: true, n: Math.min(q?.n || 0, 10), max: 10, credits: dr?.credits || 0, plein: qs.n >= qs.max, site_n: qs.n, site_max: qs.max });
  }
  if (b.action === "photo_ia") {
    const desc = propre(b.desc, 150); let data = String(b.data ?? "").slice(0, 600);
    if (desc.length < 2) return J({ ok: false, raison: "vide" }, 400);
    let emc: string | null = null, cid = "";
    if (b.code && ID.test(String(b.code))) {
      emc = await lireJeton(b.t);
      if (!emc) return J({ ok: false, raison: "jeton" }, 401);
      const { data: cd } = await sb.from("qrd_codes").select("id").eq("id", b.code).eq("email", emc).maybeSingle();
      if (!cd) return J({ ok: false, raison: "inconnu" }, 404);
      cid = cd.id; data = SITE + "/r/" + cid;
    }
    if (!data) return J({ ok: false, raison: "contenu" }, 400);
    const jr = new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" });
    const { data: q } = await sb.from("qrd_ia").select("n").eq("ip_h", ipH).eq("day", jr).maybeSingle();
    const n = q?.n || 0;
    const dr = await droits(b.t);
    const pt = await porte(n, false, dr, 10, 10); // 9 déc (18h07) : 10 images IA par jour et par personne (pour en laisser aux autres) + compteur commun du mois (tm_cfg qr_ia_par_mois)
    if (pt.refus) return J(pt.refus);
    // 9 déc : le plafond du site (150/jour) ne bloque pas les images payées avec le pack
    if (pt.mode !== "credit" && !(await budgetOk("photo"))) return J({ ok: false, raison: "plein" });
    if (!AKEY) { const { data: k } = await sb.from("tm_cfg").select("v").eq("k", "dm_ia_key").maybeSingle(); AKEY = k?.v || ""; }
    let j: any = null;
    for (let t = 0; t < 4; t++) {
      try {
        const r = await fetch("https://qr-logo-ia-production.up.railway.app/qr-photo", { method: "POST", signal: AbortSignal.timeout(110000),
          headers: { "content-type": "application/json" }, body: JSON.stringify({ k: AKEY, desc, data }) });
        j = await r.json();
      } catch { j = null; }
      if (j?.image || j?.error !== "occupe") break;
      await new Promise((ok) => setTimeout(ok, 4000 + t * 3000));
    }
    const ok = !!(j?.image && j?.lisible);
    if (j?.image || j?.error !== "occupe") await depense("photo");
    await sb.from("qrd_ia_log").insert({ prompt: "photo: " + desc, ok, bonus: !!b.bonus, lang: b.lang === "en" ? "en" : "fr" });
    if (!j?.image) return J({ ok: false, raison: j?.error === "occupe" ? "occupe" : "ia" });
    // Une image du pack qui ne se scanne pas ne coûte pas de crédit ; les images payées ne comptent pas dans les 4 gratuites
    if (pt.mode !== "credit" && ok) await sb.from("qrd_ia").upsert({ ip_h: ipH, day: jr, n: n + 1 }, { onConflict: "ip_h,day" });
    if (ok || pt.mode !== "credit") await consommer(dr, pt.mode);
    const artId = "p" + crypto.randomUUID().replace(/-/g, "").slice(0, 20);
    await sb.from("qrd_art").insert({ id: artId, ip_h: ipH, essai: 1, descr: desc, prompt: j.prompt || null, force: j.dosage || 0, lisible: ok });
    const payee = pt.mode === "credit" && ok && !!dr;
    if (payee) await sb.from("qrd_comptes").update({ derniere_ia: artId, derniere_ia_at: new Date().toISOString() }).eq("email", dr!.em);
    if (cid && ok && j.image.length <= 900000) {
      const { data: cs } = await sb.from("qrd_codes").select("style").eq("id", cid).maybeSingle();
      await sb.from("qrd_codes").update({ art: j.image, style: { ...(cs?.style || {}), art: true } }).eq("id", cid).eq("email", emc!);
    }
    return J({ ok: true, image: j.image, lisible: ok, data, code: cid || null, ...(payee ? { pack: true, id: artId, rates: dr!.rates } : {}) });
  }

  // Pack : l'acheteur juge l'image ratée → on lui rend l'image (5 fois par pack, sur sa dernière image payée, dans l'heure)
  if (b.action === "ia_ratee") {
    const dr = await droits(b.t);
    if (!dr) return J({ ok: false, raison: "jeton" }, 401);
    const { data: c } = await sb.from("qrd_comptes").select("derniere_ia,derniere_ia_at,rates,credits").eq("email", dr.em).maybeSingle();
    if (!c?.derniere_ia || c.derniere_ia !== String(b.id || "") || !c.derniere_ia_at || Date.now() - Date.parse(c.derniere_ia_at) > 3600000) return J({ ok: false, raison: "trop_tard" });
    if ((c.rates || 0) <= 0) return J({ ok: false, raison: "plus_de_ratees" });
    await sb.from("qrd_comptes").update({ credits: (c.credits || 0) + 1, rates: c.rates - 1, derniere_ia: null }).eq("email", dr.em).eq("derniere_ia", c.derniere_ia);
    return J({ ok: true, credits: (c.credits || 0) + 1, rates: c.rates - 1 });
  }

  // QR code art IA (sans compte) : 1 par jour, puis jusqu'à 3 de plus après une courte pub.
  // Une relance automatique (image pas assez lisible) ne compte pas : elle s'appuie sur la génération précédente.
  if (b.action === "art_start") {
    const desc = propre(b.desc, 150), data = String(b.data ?? "").slice(0, 600);
    if (desc.length < 2) return J({ ok: false, raison: "vide" }, 400);
    if (!data) return J({ ok: false, raison: "contenu" }, 400);
    const jr = new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" });
    if (!AKEY) { const { data: k } = await sb.from("tm_cfg").select("v").eq("k", "dm_ia_key").maybeSingle(); AKEY = k?.v || ""; }
    if (!(await budgetOk("art"))) return J({ ok: false, raison: "plein" });
    let essai = 1, parent: string | null = null, prompt: string | undefined, force = 2.4;
    const pid = String(b.parent || "");
    if (pid) {
      const { data: pr } = await sb.from("qrd_art").select("id,ip_h,essai,prompt,force").eq("id", pid).maybeSingle();
      if (!pr || pr.ip_h !== ipH || pr.essai >= 3) return J({ ok: false, raison: "relance" });
      essai = pr.essai + 1; parent = pr.id; prompt = pr.prompt || undefined; force = Math.min(3.2, (pr.force || 2.4) + 0.35);
    } else {
      const { data: q } = await sb.from("qrd_ia").select("n").eq("ip_h", ipH).eq("day", jr).maybeSingle();
      const n = q?.n || 0;
      // L'art caché coûte 10 à 30 fois plus cher que le style photo : toujours après la courte pub (sauf Pro ou crédit)
      const dr = await droits(b.t);
      const pt = await porte(n, !!b.bonus, dr, 0, 4);
      if (pt.refus) return J(pt.refus);
      await consommer(dr, pt.mode);

      await sb.from("qrd_ia").upsert({ ip_h: ipH, day: jr, n: n + 1 }, { onConflict: "ip_h,day" });
    }
    let j: any = null;
    // Replicate limite à 1 lancement à la fois tant que le crédit est sous 5 $ : on réessaie quelques secondes plus tard
    for (let t = 0; t < 4; t++) {
      try {
        const r = await fetch("https://qr-logo-ia-production.up.railway.app/qr-art-start", { method: "POST", signal: AbortSignal.timeout(30000),
          headers: { "content-type": "application/json" }, body: JSON.stringify({ k: AKEY, desc, data, prompt, force }) });
        j = await r.json();
      } catch { j = null; }
      if (j?.id || j?.error !== "occupe") break;
      await new Promise((ok) => setTimeout(ok, 4000 + t * 3000));
    }
    await sb.from("qrd_ia_log").insert({ prompt: "art: " + desc, ok: !!j?.id, bonus: !!b.bonus, lang: b.lang === "en" ? "en" : "fr" });
    if (!j?.id) return J({ ok: false, raison: j?.error === "occupe" ? "occupe" : "ia" });
    await depense("art");
    await sb.from("qrd_art").insert({ id: j.id, ip_h: ipH, parent, essai, descr: desc, prompt: j.prompt || null, force: j.force || force });
    return J({ ok: true, id: j.id, essai });
  }
  if (b.action === "art_etat") {
    const id = String(b.id || "");
    const { data: pr } = await sb.from("qrd_art").select("id,ip_h").eq("id", id).maybeSingle();
    if (!pr || pr.ip_h !== ipH) return J({ ok: false, raison: "inconnu" });
    if (!AKEY) { const { data: k } = await sb.from("tm_cfg").select("v").eq("k", "dm_ia_key").maybeSingle(); AKEY = k?.v || ""; }
    try {
      const r = await fetch("https://qr-logo-ia-production.up.railway.app/qr-art-etat", { method: "POST", signal: AbortSignal.timeout(30000),
        headers: { "content-type": "application/json" }, body: JSON.stringify({ k: AKEY, id }) });
      const j = await r.json();
      if (j?.etat === "ok") await sb.from("qrd_art").update({ lisible: !!j.lisible }).eq("id", id);
      return J({ ok: true, etat: j?.etat || "attente", image: j?.image || null, lisible: j?.lisible || null });
    } catch { return J({ ok: true, etat: "attente" }); }
  }

  // Logo par IA (sans compte) : 1 par jour, puis jusqu'à 3 de plus après une courte pub
  if (b.action === "logo_ia") {
    const desc = propre(b.desc, 120);
    if (desc.length < 2) return J({ ok: false, raison: "vide" }, 400);
    const coul = /^#[0-9a-fA-F]{6}$/.test(String(b.couleur || "")) ? String(b.couleur) : "#2f45e0";
    const jr = new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" });
    const { data: q } = await sb.from("qrd_ia").select("n").eq("ip_h", ipH).eq("day", jr).maybeSingle();
    const n = q?.n || 0;
    const dr = await droits(b.t);
    const pt = await porte(n, !!b.bonus, dr, 1, 4);
    if (pt.refus) return J(pt.refus);
    if (!(await budgetOk("logo"))) return J({ ok: false, raison: "plein" });
    if (!AKEY) { const { data } = await sb.from("tm_cfg").select("v").eq("k", "dm_ia_key").maybeSingle(); AKEY = data?.v || ""; }
    let svg = ""; let couleurs: any = null; let design: any = null;
    try {
      const r = await fetch("https://qr-logo-ia-production.up.railway.app/logo-ia", { method: "POST", signal: AbortSignal.timeout(60000),
        headers: { "content-type": "application/json" }, body: JSON.stringify({ k: AKEY, desc, couleur: coul, lang: b.lang === "en" ? "en" : "fr" }) });
      const j = await r.json(); svg = String(j?.svg || ""); couleurs = j?.couleurs || null; design = j?.design || null;
    } catch { svg = ""; }
    await depense("logo");
    const sale = /<script|<style|foreignObject|<image|\bon[a-z]+\s*=|javascript:|href\s*=\s*["'](?!#)|url\(\s*["']?(?!#)/i;
    const ok = !!svg && svg.length <= 30000 && !sale.test(svg);
    await sb.from("qrd_ia_log").insert({ prompt: desc, ok, bonus: !!b.bonus, lang: b.lang === "en" ? "en" : "fr" });
    if (!ok) return J({ ok: false, raison: "ia" });
    await sb.from("qrd_ia").upsert({ ip_h: ipH, day: jr, n: n + 1 }, { onConflict: "ip_h,day" });
    await consommer(dr, pt.mode);
    if (!/xmlns=/.test(svg)) svg = svg.replace(/<svg/i, '<svg xmlns="http://www.w3.org/2000/svg"');
    const hx = /^#[0-9a-f]{6}$/i;
    const cl = couleurs && hx.test(String(couleurs.points)) && hx.test(String(couleurs.coins)) ? { points: String(couleurs.points), coins: String(couleurs.coins) } : null;
    let ds: any = null;
    if (design && hx.test(String(design.points)) && hx.test(String(design.coins))) {
      const de = (x: unknown, ok: string[], df: string) => ok.includes(String(x)) ? String(x) : df;
      ds = { points: String(design.points), coins: String(design.coins), degrade: hx.test(String(design.degrade)) ? String(design.degrade) : null,
        fond: hx.test(String(design.fond)) ? String(design.fond) : "#ffffff",
        formePoints: de(design.formePoints, ["square","dots","rounded","extra-rounded","classy","classy-rounded"], "rounded"),
        formeCoins: de(design.formeCoins, ["square","extra-rounded","dot"], "extra-rounded"), formeCentre: de(design.formeCentre, ["square","dot"], "dot"),
        legende: String(design.legende || "").replace(/[<>]/g, "").slice(0, 28) };
    }
    return J({ ok: true, svg, couleurs: cl, design: ds, n: n + 1 });
  }

  // Bilan mensuel par e-mail (appelé par pg_cron le 1er du mois, clé tm_cfg.qrd_rapport_key)
  if (b.action === "rapport") {
    const { data: k } = await sb.from("tm_cfg").select("v").eq("k", "qrd_rapport_key").maybeSingle();
    if (!k?.v || b.k !== k.v) return J({ ok: false }, 403);
    const paris = new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" });
    const [an, mo] = paris.split("-").map(Number);
    const deb = new Date(Date.UTC(mo === 1 ? an - 1 : an, mo === 1 ? 11 : mo - 2, 1)).toISOString().slice(0, 10);
    const fin = `${an}-${String(mo).padStart(2, "0")}-01`, cle = deb.slice(0, 7);
    const { data: cps } = await sb.from("qrd_comptes").select("email,lang,rapport_mois").eq("rapport", true).neq("email", "test@qrcodegratuit.org").or(`rapport_mois.is.null,rapport_mois.neq.${cle}`).limit(60);
    let env = 0, saut = 0;
    for (const cp of cps || []) {
      await sb.from("qrd_comptes").update({ rapport_mois: cle }).eq("email", cp.email);
      const { data: cs } = await sb.from("qrd_codes").select("id,nom,scans").eq("email", cp.email);
      if (!cs?.length) { saut++; continue; }
      const { data: js } = await sb.from("qrd_jour").select("id,n").in("id", cs.map((c: any) => c.id)).gte("day", deb).lt("day", fin);
      const par: Record<string, number> = {}; (js || []).forEach((x: any) => { par[x.id] = (par[x.id] || 0) + x.n; });
      const tot = Object.values(par).reduce((a, n) => a + n, 0);
      if (tot < 1) { saut++; continue; }
      const en = cp.lang === "en", loc = en ? "en-US" : "fr-FR";
      const nomMois = new Date(deb + "T12:00:00Z").toLocaleDateString(loc, { month: "long", year: "numeric", timeZone: "UTC" });
      const jet = btoa(cp.email).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "") + "." + (await sha(`qrdu|${cp.email}|${SECRET}`)).slice(0, 32);
      const compte = en ? `${SITE}/en/dynamic-qr-code/?src=bilan` : `${SITE}/qr-code-dynamique/?src=bilan`;
      const desabo = (en ? `${SITE}/en/dynamic-qr-code/` : `${SITE}/qr-code-dynamique/`) + `?desabo=${jet}`;
      const esc = (x: string) => String(x || "").replace(/[<>&"]/g, (c) => ({ "<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;" } as any)[c]);
      const lignes = cs.map((c: any) => ({ nom: c.nom || (en ? "Untitled" : "Sans nom"), n: par[c.id] || 0, t: c.scans || 0 })).sort((a: any, b: any) => b.n - a.n).slice(0, 10);
      const tab = lignes.map((l: any) => `<tr><td style="padding:10px 0;border-bottom:1px solid #eceff5;font-size:15px">${esc(l.nom)}<div style="font-size:12px;color:#9097a6">${l.t.toLocaleString(loc)} ${en ? "scans in total" : "scans au total"}</div></td><td style="padding:10px 0;border-bottom:1px solid #eceff5;text-align:right;font-size:18px;font-weight:bold;color:#2f45e0">${l.n.toLocaleString(loc)}</td></tr>`).join("");
      const TX = en ? { sujet: `Your QR codes were scanned ${tot.toLocaleString(loc)} times in ${nomMois}`, titre: `Your ${nomMois} report`, intro: `Your QR codes were scanned <b>${tot.toLocaleString(loc)} time${tot > 1 ? "s" : ""}</b> last month.`, col: "Scans this month", btn: "See detailed stats", astuce: "Tip: you can change where a printed QR code leads at any time, from your account.", pied: `QR Code Panda, free forever.<br>You get this email once a month because you have dynamic QR codes. <a href="${desabo}" style="color:#9097a6">Stop these emails</a>`, marque: "QR Code Panda" }
        : { sujet: `Vos QR codes ont été scannés ${tot.toLocaleString(loc)} fois en ${nomMois}`, titre: `Votre bilan de ${nomMois}`, intro: `Vos QR codes ont été scannés <b>${tot.toLocaleString(loc)} fois</b> le mois dernier.`, col: "Scans du mois", btn: "Voir les stats détaillées", astuce: "Astuce : vous pouvez changer à tout moment le lien d'un QR code déjà imprimé, depuis votre espace.", pied: `QR Code Panda, gratuit pour toujours.<br>Vous recevez cet e-mail une fois par mois car vous avez des QR codes dynamiques. <a href="${desabo}" style="color:#9097a6">Ne plus recevoir ces e-mails</a>`, marque: "QR Code Panda" };
      const html = `<!doctype html><html lang="${en ? "en" : "fr"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${TX.titre}</title></head><body style="margin:0;padding:0;background:#eef1f7">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#eef1f7"><tr><td align="center" style="padding:28px 12px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:520px;background:#ffffff;border-radius:20px;font-family:Arial,Helvetica,sans-serif;color:#12151c">
<tr><td style="padding:22px 28px;border-bottom:1px solid #eceff5"><img src="${SITE}/img/panda-tete.png" width="56" height="32" alt="" style="display:block;border:0;margin-bottom:6px"><div style="font-size:17px;font-weight:bold">${TX.marque}</div><div style="font-size:12px;color:#2f45e0;font-weight:bold">jdjweb.app/qrcodepanda</div></td></tr>
<tr><td style="padding:28px 28px 6px"><h1 style="margin:0 0 8px;font-size:23px;line-height:1.25">${TX.titre}</h1><p style="margin:0 0 18px;font-size:15px;line-height:1.55;color:#4a5263">${TX.intro}</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td style="font-size:12px;color:#9097a6;padding-bottom:4px">QR code</td><td style="font-size:12px;color:#9097a6;text-align:right;padding-bottom:4px">${TX.col}</td></tr>${tab}</table>
<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="margin:24px 0 8px"><tr><td align="center"><a href="${compte}" style="display:inline-block;background:#2f45e0;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:13px 24px;border-radius:12px">${TX.btn}</a></td></tr></table></td></tr>
<tr><td style="padding:18px 28px 24px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f6f7fb;border-radius:14px"><tr><td style="padding:14px 16px;font-size:13px;line-height:1.5;color:#5b6372">${TX.astuce}</td></tr></table></td></tr>
<tr><td style="padding:16px 28px 22px;border-top:1px solid #eceff5;font-size:12px;line-height:1.5;color:#9097a6;text-align:center">${TX.pied}</td></tr>
</table></td></tr></table></body></html>`;
      const texte = `${TX.titre}\n\n${TX.intro.replace(/<[^>]+>/g, "")}\n\n` + lignes.map((l: any) => `${l.nom} : ${l.n}`).join("\n") + `\n\n${compte}\n\n${en ? "Stop these emails" : "Ne plus recevoir ces e-mails"} : ${desabo}`;
      if (await envoyer(cp.email, TX.sujet, html, texte, TX.marque, desabo)) env++;
    }
    return J({ ok: true, mois: cle, comptes: (cps || []).length, envoyes: env, sans_scan: saut });
  }
  // Désinscription du bilan mensuel (lien de l'e-mail, sans connexion)
  if (b.action === "desabo") {
    const [a, h] = String(b.j || "").split(".");
    let em = ""; try { em = atob(String(a).replace(/-/g, "+").replace(/_/g, "/")); } catch { return J({ ok: false }, 400); }
    if (!h || (await sha(`qrdu|${em}|${SECRET}`)).slice(0, 32) !== h) return J({ ok: false }, 400);
    await sb.from("qrd_comptes").update({ rapport: false }).eq("email", em);
    return J({ ok: true });
  }

  if (b.action === "connexion") {
    const em = String(b.email || "").trim().toLowerCase().slice(0, 254);
    if (!EMAIL.test(em)) return J({ ok: false, raison: "email" }, 400);
    if (em === "test@qrcodegratuit.org") return J({ ok: true }); // compte de test : aucun e-mail envoyé
    const eh = await sha("qrde|" + em), dep = new Date(Date.now() - 3600e3).toISOString();
    const { count: ni } = await sb.from("qrd_envois").select("ip_hash", { count: "exact", head: true }).eq("ip_hash", ipH).gte("at", dep);
    const { count: ne } = await sb.from("qrd_envois").select("ip_hash", { count: "exact", head: true }).eq("email_hash", eh).gte("at", dep);
    if ((ni || 0) >= 8 || (ne || 0) >= 3) return J({ ok: false, raison: "limite" }, 429);
    await sb.from("qrd_envois").insert({ email_hash: eh, ip_hash: ipH });
    const code = String(100000 + (crypto.getRandomValues(new Uint32Array(1))[0] % 900000));
    await sb.from("qrd_login").upsert({ email: em, code_hash: await sha(`qrdk|${em}|${code}|${SECRET}`), expire: new Date(Date.now() + 15 * 60e3).toISOString(), essais: 0 }, { onConflict: "email" });
    const en = b.lang === "en";
    const TX = en ? { titre: "Your login code", intro: "Enter this code in the QR Code Panda app to access your account and your dynamic QR codes.", valide: "Valid for 15 minutes", btn: "Discover QR Code Panda", lien: "https://jdjweb.app/qrcodepanda/en/", rien: "Didn't ask for this? Just ignore this email: nobody can log in without this code.", pied: "Free QR codes, no subscription, never switched off.<br>Automatic email, please do not reply.", marque: "QR Code Panda", lang: "en", pre: `Your code: ${code}. Valid for 15 minutes.`, sujet: `${code}: your QR Code Panda login code`, texte: `Your QR Code Panda login code: ${code}\n\nValid for 15 minutes. Didn't ask for this? Ignore this email.` }
      : { titre: "Votre code de connexion", intro: "Entrez ce code dans l'appli QR Code Panda pour accéder à votre compte et à vos QR codes dynamiques.", valide: "Valable 15 minutes", btn: "Découvrir QR Code Panda", lien: "https://jdjweb.app/qrcodepanda/", rien: "Vous n'avez rien demandé ? Ignorez simplement ce message : personne ne peut se connecter sans ce code.", pied: "QR codes gratuits, sans abonnement, qui ne s'arrêtent jamais.<br>E-mail automatique, merci de ne pas y répondre.", marque: "QR Code Panda", lang: "fr", pre: `Votre code : ${code}. Valable 15 minutes.`, sujet: `${code} : votre code de connexion QR Code Panda`, texte: `Votre code de connexion QR Code Panda : ${code}\n\nValable 15 minutes. Vous n'avez rien demandé ? Ignorez ce message.` };
    const chiffres = code.split("").map((c) => `<td style="width:44px;height:56px;background:#f1f4ff;border:1px solid #dfe5fb;border-radius:10px;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:30px;font-weight:bold;color:#2f45e0">${c}</td><td style="width:6px"></td>`).join("");
    const html = `<!doctype html><html lang="${TX.lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${TX.titre}</title></head>
<body style="margin:0;padding:0;background:#eef1f7">
<div style="display:none;max-height:0;overflow:hidden">${TX.pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#eef1f7"><tr><td align="center" style="padding:28px 12px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:520px;background:#ffffff;border-radius:20px;overflow:hidden;font-family:Arial,Helvetica,sans-serif;color:#12151c">
<tr><td style="padding:22px 28px;border-bottom:1px solid #eceff5">
<table role="presentation" cellpadding="0" cellspacing="0"><tr>
<td style="padding-right:10px"><img src="${SITE}/img/panda-tete.png" width="56" height="32" alt="" style="display:block;border:0"></td>
<td><div style="font-size:17px;font-weight:bold;line-height:1.1">${TX.marque}</div><div style="font-size:12px;color:#2f45e0;font-weight:bold">jdjweb.app/qrcodepanda</div></td>
</tr></table></td></tr>
<tr><td style="padding:30px 28px 8px">
<h1 style="margin:0 0 8px;font-size:24px;line-height:1.25">${TX.titre}</h1>
<p style="margin:0 0 22px;font-size:15px;line-height:1.55;color:#4a5263">${TX.intro}</p>
<table role="presentation" cellpadding="0" cellspacing="0" style="margin:0 auto 22px"><tr>${chiffres}</tr></table>
<p style="margin:0 0 24px;text-align:center;font-size:13px;color:#7a8191">${TX.valide}</p>
<table role="presentation" cellpadding="0" cellspacing="0" width="100%"><tr><td align="center"><a href="${TX.lien}" style="display:inline-block;background:#2f45e0;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:13px 24px;border-radius:12px">${TX.btn}</a></td></tr></table>
</td></tr>
<tr><td style="padding:26px 28px 26px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f6f7fb;border-radius:14px"><tr><td style="padding:14px 16px;font-size:13px;line-height:1.5;color:#5b6372">${TX.rien}</td></tr></table>
</td></tr>
<tr><td style="padding:16px 28px 22px;border-top:1px solid #eceff5;font-size:12px;line-height:1.5;color:#9097a6;text-align:center">${TX.pied}</td></tr>
</table></td></tr></table></body></html>`;
    const ok = await envoyer(em, TX.sujet, html, TX.texte, TX.marque);
    return J({ ok });
  }
  if (b.action === "verifier") {
    const em = String(b.email || "").trim().toLowerCase().slice(0, 254);
    const code = String(b.code || "").replace(/\D/g, "");
    // Compte de test (contrôles automatiques) : code stocké dans tm_cfg.qrd_test_code
    if (em === "test@qrcodegratuit.org") {
      const { data: tc } = await sb.from("tm_cfg").select("v").eq("k", "qrd_test_code").maybeSingle();
      if (tc?.v && tc.v.length >= 12 && code === tc.v.replace(/\D/g, "")) { await sb.from("qrd_comptes").upsert({ email: em, last_login: new Date().toISOString() }, { onConflict: "email" }); return J({ ok: true, t: await jeton(em) }); }
      return J({ ok: false, raison: "code" }, 400);
    }
    const { data: c } = await sb.from("qrd_login").select("code_hash,expire,essais").eq("email", em).maybeSingle();
    if (!c || new Date(c.expire).getTime() < Date.now()) return J({ ok: false, raison: "expire" }, 400);
    if (c.essais >= 5) return J({ ok: false, raison: "essais" }, 429);
    if ((await sha(`qrdk|${em}|${code}|${SECRET}`)) !== c.code_hash) {
      await sb.from("qrd_login").update({ essais: c.essais + 1 }).eq("email", em);
      return J({ ok: false, raison: "code", reste: 4 - c.essais }, 400);
    }
    await sb.from("qrd_login").delete().eq("email", em);
    await sb.from("qrd_comptes").upsert({ email: em, last_login: new Date().toISOString(), lang: b.lang === "en" ? "en" : "fr" }, { onConflict: "email" });
    return J({ ok: true, t: await jeton(em) });
  }

  // Tout le reste demande d'être connecté
  const em = await lireJeton(b.t);
  if (!em) return J({ ok: false, raison: "jeton" }, 401);

  if (b.action === "moi") {
    const { data: cp } = await sb.from("qrd_comptes").select("rapport").eq("email", em).maybeSingle();
    const dr = await droits(b.t);
    return J({ ok: true, email: em, rapport: cp ? cp.rapport !== false : true, pro: !!dr?.pro, pro_jusqu: dr?.jusqu || null, pro_sub: dr?.sub || null, credits: dr?.credits || 0, pro_ia_reste: dr?.pro ? Math.max(0, PRO_IA_MOIS - dr.proN) : 0, ...(await mesCodes(em)) });
  }
  if (b.action === "rapport_pref") {
    await sb.from("qrd_comptes").update({ rapport: !!b.on }).eq("email", em);
    return J({ ok: true, rapport: !!b.on });
  }

  if (b.action === "creer" || b.action === "modifier") {
    const c = nettoyer(b.dest);
    if (c.refus) return J({ ok: false, raison: c.refus }, 400);
    if (await bloque(c.hote!)) return J({ ok: false, raison: "interdit" }, 400);
    if (await dangereux(c.url!)) return J({ ok: false, raison: "dangereux" }, 400);
    const nom = propre(b.nom, 60);
    if (b.action === "modifier") {
      if (!ID.test(String(b.id))) return J({ ok: false, raison: "id" }, 400);
      const { data, error } = await sb.from("qrd_codes").update({ dest: c.url, nom, updated_at: new Date().toISOString() }).eq("id", b.id).eq("email", em).select("id");
      if (error || !data?.length) return J({ ok: false, raison: "inconnu" }, 404);
      return J({ ok: true, ...(await mesCodes(em)) });
    }
    // Appli iPhone (pas d'en-tête Origin du site) : abonnement Pro obligatoire pour créer
    // 13 déc 2026 (Jeremy) : QR Code Panda passe en tout gratuit avec pub, plus d'abonnement : création libre depuis l'appli aussi.
    const jour = new Date(Date.now() - 864e5).toISOString();
    const { count } = await sb.from("qrd_codes").select("id", { count: "exact", head: true }).eq("email", em).gte("created_at", jour);
    if ((count || 0) >= PAR_JOUR) return J({ ok: false, raison: "max" }, 400);
    for (let i = 0; i < 6; i++) {
      const id = nouvelId();
      const { error } = await sb.from("qrd_codes").insert({ id, email: em, nom, dest: c.url });
      if (!error) return J({ ok: true, id, ...(await mesCodes(em)) });
      if (!String(error.code).startsWith("23505")) return J({ ok: false, raison: "serveur" }, 500);
    }
    return J({ ok: false, raison: "serveur" }, 500);
  }

  // 9 déc 2026 : création en masse de QR codes dynamiques (page /qr-code-en-masse/), 500 par lot, 2 000 par jour et par compte
  if (b.action === "creer_lot") {
    const items = Array.isArray(b.items) ? b.items.slice(0, 500) : [];
    if (!items.length) return J({ ok: false, raison: "vide" }, 400);
    const jour = new Date(Date.now() - 864e5).toISOString();
    const { count } = await sb.from("qrd_codes").select("id", { count: "exact", head: true }).eq("email", em).gte("created_at", jour);
    if ((count || 0) + items.length > 2000) return J({ ok: false, raison: "max_lot", reste: Math.max(0, 2000 - (count || 0)) }, 400);
    const st0 = b.style && typeof b.style === "object" ? b.style : {}, stl: Record<string, string> = {};
    for (const k of ["fg", "bg", "eye"]) if (/^#[0-9a-fA-F]{6}$/.test(String(st0[k] || ""))) stl[k] = st0[k];
    for (const k of ["dots", "eyes", "eyedot"]) if (["square", "dots", "rounded", "extra-rounded", "dot"].includes(String(st0[k]))) stl[k] = st0[k];
    const style = Object.keys(stl).length ? stl : null;
    const res: { i: number; id?: string; raison?: string }[] = [];
    const bons: { i: number; nom: string; url: string; hote: string }[] = [];
    items.forEach((it: any, i: number) => { const c = nettoyer(String(it?.dest ?? "")); if (c.refus) res.push({ i, raison: c.refus }); else bons.push({ i, nom: propre(it?.nom, 60), url: c.url!, hote: c.hote! }); });
    const hotes = [...new Set(bons.map((x) => x.hote))], bloques = new Set<string>();
    for (const h of hotes) if (await bloque(h)) bloques.add(h);
    const danger = await dangereuxLot([...new Set(bons.map((x) => x.url))]);
    const aCreer = bons.filter((x) => { if (bloques.has(x.hote)) { res.push({ i: x.i, raison: "interdit" }); return false; } if (danger.has(x.url)) { res.push({ i: x.i, raison: "dangereux" }); return false; } return true; });
    for (let k = 0; k < aCreer.length; k += 100) {
      const lot = aCreer.slice(k, k + 100).map((x) => ({ x, id: nouvelId() }));
      const { error } = await sb.from("qrd_codes").insert(lot.map((y) => ({ id: y.id, email: em, nom: y.x.nom, dest: y.x.url, style })));
      if (!error) { lot.forEach((y) => res.push({ i: y.x.i, id: y.id })); continue; }
      for (const y of lot) { // collision d'identifiant (rare) : on reprend un par un
        let ok = false;
        for (let t = 0; t < 6 && !ok; t++) { const id = t ? nouvelId() : y.id; const r = await sb.from("qrd_codes").insert({ id, email: em, nom: y.x.nom, dest: y.x.url, style }); if (!r.error) { res.push({ i: y.x.i, id }); ok = true; } else if (!String(r.error.code).startsWith("23505")) break; }
        if (!ok) res.push({ i: y.x.i, raison: "serveur" });
      }
    }
    res.sort((a, c) => a.i - c.i);
    return J({ ok: true, res, crees: res.filter((r) => r.id).length });
  }

  if (b.action === "style") {
    if (!ID.test(String(b.id))) return J({ ok: false, raison: "id" }, 400);
    const st = b.style && typeof b.style === "object" ? b.style : null;
    const COUL = /^#[0-9a-fA-F]{6}$/, FORMES = ["square", "dots", "rounded", "classy", "classy-rounded", "extra-rounded", "dot"];
    let propreStyle: Record<string, unknown> | null = null;
    if (st) {
      propreStyle = {};
      for (const k of ["fg", "fg2", "bg", "eye"]) if (COUL.test(String(st[k] || ""))) propreStyle[k] = st[k];
      for (const k of ["dots", "eyes", "eyedot"]) if (FORMES.includes(String(st[k]))) propreStyle[k] = st[k];
      propreStyle.grad = !!st.grad; propreStyle.transp = !!st.transp;
      const lg = String(st.logo || "");
      if (/^data:image\/(png|jpeg|webp);base64,[A-Za-z0-9+/=]+$/.test(lg) && lg.length <= 150000) propreStyle.logo = lg;
      else if (/^[a-z0-9._-]{1,60}\.(svg|png|jpg|jpeg|webp)$/i.test(lg)) propreStyle.logo = lg;
    }
    const { data: av } = await sb.from("qrd_codes").select("style").eq("id", b.id).eq("email", em).maybeSingle();
    if (propreStyle && av?.style?.art) propreStyle.art = true;
    const { data, error } = await sb.from("qrd_codes").update({ style: propreStyle }).eq("id", b.id).eq("email", em).select("id");
    if (error || !data?.length) return J({ ok: false, raison: "inconnu" }, 404);
    return J({ ok: true, ...(await mesCodes(em)) });
  }

  if (b.action === "art_get") {
    if (!ID.test(String(b.id))) return J({ ok: false, raison: "id" }, 400);
    const { data } = await sb.from("qrd_codes").select("art").eq("id", b.id).eq("email", em).maybeSingle();
    return J({ ok: true, image: data?.art || null });
  }

  if (b.action === "supprimer") {
    if (!ID.test(String(b.id))) return J({ ok: false, raison: "id" }, 400);
    await sb.from("qrd_codes").delete().eq("id", b.id).eq("email", em);
    return J({ ok: true, ...(await mesCodes(em)) });
  }

  if (b.action === "stats") {
    if (!ID.test(String(b.id))) return J({ ok: false, raison: "id" }, 400);
    const { data: c } = await sb.from("qrd_codes").select("id,nom,dest,scans,dernier_scan,created_at").eq("id", b.id).eq("email", em).maybeSingle();
    if (!c) return J({ ok: false, raison: "inconnu" }, 404);
    const drs = await droits(b.t);
    const depuis = new Date(Date.now() - (drs?.pro ? 3650 : 90) * 864e5).toISOString().slice(0, 10);
    const { data: jours } = await sb.from("qrd_jour").select("day,n,u").eq("id", b.id).gte("day", depuis).order("day");
    const { data: det } = await sb.from("qrd_det").select("k,v,n").eq("id", b.id).gte("day", depuis);
    const agg: Record<string, Record<string, number>> = {};
    (det || []).forEach((x: any) => { (agg[x.k] ||= {})[x.v] = (agg[x.k][x.v] || 0) + x.n; });
    const { data: m } = await sb.from("qrd_mois").select("n").eq("email", em).eq("mois", moisCourant()).maybeSingle();
    return J({ ok: true, code: c, jours: jours || [], det: agg, mois: m?.n || 0, pro: !!drs?.pro });
  }

  if (b.action === "supprimer_compte") {
    const eh = await sha("qrde|" + em);
    const { data: cs } = await sb.from("qrd_codes").select("id").eq("email", em);
    await sb.from("qrd_codes").delete().eq("email", em);
    await sb.from("qrd_mois").delete().eq("email", em);
    await sb.from("qrd_login").delete().eq("email", em);
    await sb.from("qrd_envois").delete().eq("email_hash", eh);
    await sb.from("qrd_comptes").delete().eq("email", em);
    await sb.from("qrd_supprimes").upsert({ email_hash: eh, at: new Date().toISOString() }, { onConflict: "email_hash" });
    return J({ ok: true, codes: (cs || []).length });
  }
  return J({ ok: false }, 400);
});
