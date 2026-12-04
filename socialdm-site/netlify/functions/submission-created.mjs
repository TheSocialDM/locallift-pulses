// Runs on Netlify ONLY for form submissions that passed Netlify's spam filter (verified).
// Spam that Netlify catches never reaches this function, so it never gets an auto reply.
// Forwards the verified lead to Make, which logs it in Airtable (Leads) and sends the
// confirmation from info@. Extra checks below flag obvious junk so it is logged but not answered.
// Webhook address and key live ONLY in Netlify secret environment variables (production).
// Never put them back in this file: this repo is public.
import { resolveMx, resolve4 } from "node:dns/promises";

const HOOK = process.env.MAKE_FORM_HOOK;
const KEY = process.env.MAKE_FORM_SECRET;

// Lookalike "country.com" style addresses (sold as subdomains, not real company domains).
// Real prospects almost never write from these; cold pitch senders often do (Dec 1 2026: tanora.us.com).
const LOOKALIKE = /\.(us|uk|eu|de|cn|ru|sa|za|br|jpn|gb|hu|kr|mex|no|qc|se|uy|ae|ar|in)\.(com|net|org)$|\.(co|uk|gb)\.net$|\.us\.org$|\.co\.com$/i;

// Throwaway inbox services.
const DISPOSABLE = new Set(("mailinator.com guerrillamail.com guerrillamail.net sharklasers.com grr.la 10minutemail.com " +
  "10minutemail.net tempmail.com temp-mail.org temp-mail.io tempmailo.com tempr.email yopmail.com yopmail.net " +
  "getnada.com nada.email trashmail.com trashmail.de dispostable.com maildrop.cc mailnesia.com mintemail.com " +
  "throwawaymail.com fakeinbox.com emailondeck.com mohmal.com moakt.com tmail.ws tmpmail.org tmpmail.net " +
  "burnermail.io spamgourmet.com mailcatch.com inboxkitten.com mail.tm mailpoof.com discard.email " +
  "33mail.com anonaddy.me spambox.us mytemp.email luxusmail.org emailfake.com fakemail.net").split(" "));

// Vendor and partnership pitches: someone selling to us, not a prospect.
// Strong phrases flag on their own. Soft phrases can come from a real client ("hire your agency"),
// so they only flag when two or more appear together.
const PITCH_STRONG = /sponsor|influencer|brand deal|white[ -]?label|outsourc|offshore|virtual assistant|lead generation services|we (can|could) help you (get|grow|rank|increase)|our (services|team) (can|could) help|dear (sir|madam)|business proposal|investment opportunit|cooperat(e|ion) with you|(ui|ux|app|web|website) (design|development) (services|company)|redesign your website|grow your agency|wholesale|dropship/i;
const PITCH_SOFT = [/collaborat/i, /partnership/i, /your agency/i, /our brand/i, /marketing plans/i, /share more about/i, /opportunity for/i, /mutually beneficial/i];

// Job seekers and "make money" junk (Dec 4 2026: "I want make money by working job", company "Morocco").
const JOB_SEEKER = /make money|earn money|working job|need (a )?job|looking for (a )?(job|work|employment)|hire me|my (resume|cv)\b|work from home|apply for (a |the )?(job|position)|job (offer|opportunit)|vacanc|internship/i;

// Company field that is just a country, not a business.
const COUNTRY = /^(morocco|india|pakistan|bangladesh|nigeria|ghana|kenya|egypt|philippines|indonesia|vietnam|algeria|tunisia|usa|us|united states|uk|united kingdom|canada|china|russia|ukraine|brazil|turkey|iran|iraq|sri lanka|nepal|none|n\/a|na|self|personal|individual)$/i;

const withTimeout = (p, ms) => Promise.race([p, new Promise((_, r) => setTimeout(() => r(new Error("timeout")), ms))]);

// Can this domain actually receive mail? Missing MX and A record means a made up address.
// Fails open: if DNS itself is down or slow, never flag a real person.
const NOT_FOUND = new Set(["ENOTFOUND", "ENODATA", "NXDOMAIN"]);
async function lookup(fn, domain) {
  try { const r = await withTimeout(fn(domain), 3000); return r && r.length ? "yes" : "no"; }
  catch (e) { return e && NOT_FOUND.has(e.code) ? "no" : "unknown"; }
}
async function domainCanReceive(domain) {
  const mx = await lookup(resolveMx, domain);
  if (mx !== "no") return true;
  const a = await lookup(resolve4, domain);
  if (a !== "no") return true;
  // Both said not found. Confirm DNS works at all before blaming the domain.
  return (await lookup(resolveMx, "gmail.com")) !== "yes";
}

async function flags(d) {
  const f = [];
  const msg = String(d.message || "");
  const all = [d.first_name, d.last_name, d.company, msg].join(" ");
  const email = String(d.email || "").trim().toLowerCase();
  if ((msg.match(/https?:\/\/|www\./gi) || []).length > 0) f.push("link in message");
  if (/[Ѐ-ӿ一-鿿]/.test(all)) f.push("foreign script");
  if (/\bseo\b|backlink|crypto|casino|\bloan|viagra|guest post|rank your|first page of google|web design services/i.test(msg)) f.push("sales or spam words");
  if (PITCH_STRONG.test(msg) || PITCH_SOFT.filter(r => r.test(msg)).length >= 2) f.push("vendor or partnership pitch");
  if (JOB_SEEKER.test(msg)) f.push("job seeker or make money message");
  if (COUNTRY.test(String(d.company || "").trim())) f.push("company is not a business");
  const phone = String(d.phone || "").replace(/[\s().-]/g, "");
  if (/^(\+|00)/.test(phone) && !/^(\+|00)1/.test(phone)) f.push("phone outside US and Canada");
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { f.push("bad email"); return f; }
  const domain = email.split("@")[1];
  if (LOOKALIKE.test(domain)) f.push("lookalike email domain");
  if (DISPOSABLE.has(domain)) f.push("throwaway email");
  if (!(await domainCanReceive(domain))) f.push("email domain cannot receive mail");
  return f;
}

export const handler = async (event) => {
  try {
    if (!HOOK || !KEY) { console.log("relay not configured"); return { statusCode: 200, body: "not configured" }; }
    const p = JSON.parse(event.body || "{}").payload || {};
    if (p.form_name !== "contact") return { statusCode: 200, body: "skip" };
    const d = p.data || {};
    const body = new URLSearchParams({
      source: "verified",
      key: KEY,
      first_name: d.first_name || "",
      last_name: d.last_name || "",
      email: d.email || "",
      phone: d.phone || "",
      company: d.company || "",
      interest: d.interest || "",
      message: d.message || "",
      site: p.site_url || "https://www.thesocialdm.com",
      sid: p.id || "",
      received: p.created_at || new Date().toISOString(),
      ip: d.ip || "",
      referrer: d.referrer || "",
      flags: (await flags(d)).join(", ")
    });
    await fetch(HOOK, { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body });
    return { statusCode: 200, body: "ok" };
  } catch (e) {
    console.log("relay error", e && e.message);
    return { statusCode: 200, body: "error logged" };
  }
};
