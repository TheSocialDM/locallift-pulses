import type { Config, Context } from "@netlify/functions"
import { getStore } from "@netlify/blobs"

// Card tracking for Michael's digital business cards (live.thesocialdm.com/michael...).
// POST /api/card  {c: card, e: event, s: source, t: tag/person, v: anonymous visitor id, l: label}
// GET  /api/card?k=<private key>  private stats page (only the key's hash is in this file)

const ORIGINS = new Set([
  "https://live.thesocialdm.com",
  "https://thesocialdm.github.io",
  "https://www.thesocialdm.com",
  "https://thesocialdm.com",
])

const clean = (x: unknown, n = 60) =>
  String(x ?? "").replace(/[^\w .:/@?&=#+-]/g, "").slice(0, n)

const hits = new Map<string, { n: number; t: number }>()
const limited = (ip: string) => {
  const now = Date.now()
  const r = hits.get(ip)
  if (!r || now - r.t > 60_000) { hits.set(ip, { n: 1, t: now }); return false }
  r.n++
  return r.n > 60
}

const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]!))

export default async (req: Request, context: Context) => {
  const store = getStore("card-events")
  // Launch film QR scans live in their own store so they can never crowd out card activity
  const filmStore = getStore("film-events")
  const origin = req.headers.get("origin")
  const h: Record<string, string> =
    origin && ORIGINS.has(origin)
      ? { "Access-Control-Allow-Origin": origin, "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "Content-Type", Vary: "Origin" }
      : {}

  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: h })

  if (req.method === "POST") {
    if (!origin || !ORIGINS.has(origin)) return new Response("Forbidden", { status: 403 })
    if (limited(context.ip || "x")) return new Response("Slow down", { status: 429, headers: h })
    let j: Record<string, unknown> = {}
    try { j = JSON.parse((await req.text()).slice(0, 2000)) } catch { return new Response("Bad", { status: 400, headers: h }) }
    const ev = {
      at: new Date().toISOString(),
      c: clean(j.c, 30), e: clean(j.e, 40), s: clean(j.s, 30), t: clean(j.t, 40), l: clean(j.l, 80), v: clean(j.v, 16),
      city: clean(context.geo?.city, 40), region: clean(context.geo?.subdivision?.code, 10), country: clean(context.geo?.country?.code, 4),
      dev: /iPhone|iPad|Android|Mobile/i.test(req.headers.get("user-agent") || "") ? "phone" : "computer",
    }
    if (!ev.c || !ev.e) return new Response("Bad", { status: 400, headers: h })
    if (ev.c === "film-test") return new Response("ok", { headers: { ...h, "Cache-Control": "no-store" } })
    if (ev.c.startsWith("film-") && !["film-wide", "film-vertical"].includes(ev.c)) return new Response("Bad", { status: 400, headers: h })
    await (ev.c.startsWith("film-") ? filmStore : store).setJSON(`${ev.at}-${Math.random().toString(36).slice(2, 8)}`, ev)
    return new Response("ok", { headers: { ...h, "Cache-Control": "no-store" } })
  }

  // Private stats page
  // Only the SHA-256 of the private key is stored here; the key itself is never in the repo.
  const KEY_HASH = "fe87efaa261b81f64425007d0232d68f23ac60f1ecf255097c403d1d4d5ca57a"
  const url = new URL(req.url)
  const given = url.searchParams.get("k") || ""
  const dig = Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(given)))).map((b) => b.toString(16).padStart(2, "0")).join("")
  if (!given || dig !== KEY_HASH) return new Response("Not found", { status: 404 })

  const { blobs } = await store.list()
  const keys = blobs.map((b) => b.key).sort().reverse().slice(0, 1500)
  const evs = (await Promise.all(keys.map((k) => store.get(k, { type: "json" })))).filter(Boolean) as Record<string, string>[]

  const filmKeys = (await filmStore.list()).blobs.map((b) => b.key).sort().reverse()
  const film = (await Promise.all(filmKeys.slice(0, 1500).map((k) => filmStore.get(k, { type: "json" })))).filter(Boolean) as Record<string, string>[]
  const filmNote = filmKeys.length > 1500 ? "<p>All scans is the full count. The other rows use the newest 1,500 scans.</p>" : ""

  if (url.searchParams.get("format") === "json") {
    return new Response(JSON.stringify(evs), { headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } })
  }

  const count = (f: (e: Record<string, string>) => string) => {
    const m = new Map<string, number>()
    for (const e of evs) { const k = f(e); if (k) m.set(k, (m.get(k) || 0) + 1) }
    return [...m.entries()].sort((a, b) => b[1] - a[1])
  }
  const opens = evs.filter((e) => e.e === "open")
  const visitors = new Set(opens.map((e) => e.v)).size
  const table = (title: string, rows: [string, number][]) =>
    `<h2>${title}</h2><table>${rows.map(([k, n]) => `<tr><td>${esc(k)}</td><td>${n}</td></tr>`).join("") || "<tr><td>None yet</td><td></td></tr>"}</table>`
  const fmt = (iso: string) => new Date(iso).toLocaleString("en-US", { timeZone: "America/Phoenix", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" })

  const html = `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Card activity</title>
<style>body{margin:0;font:15px/1.45 -apple-system,system-ui,sans-serif;background:#fff;color:#1d1d1f}.w{max-width:640px;margin:0 auto;padding:20px 16px 40px}
h1{font-size:28px;margin:0 0 4px}h2{font-size:18px;margin:26px 0 8px}p{color:#6e6e73;margin:0}.k{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:16px}
.k div{background:#f5f5f7;border-radius:14px;padding:14px}.k b{display:block;font-size:26px}table{width:100%;border-collapse:collapse}td{padding:8px 4px;border-top:1px solid #e5e5ea;vertical-align:top}td:last-child{text-align:right;white-space:nowrap}
.log td:last-child{text-align:left;white-space:normal;color:#6e6e73}</style></head><body><div class="w">
<h1>Card activity</h1><p>Michael Shad digital cards. Times in Phoenix. Newest first.</p>
<div class="k"><div><b>${opens.length}</b>Opens</div><div><b>${visitors}</b>People (devices)</div><div><b>${evs.filter((e) => e.e === "video_play").length}</b>Video plays</div></div>
${table("Which card", count((e) => (e.e === "open" ? e.c : "")))}
${table("How they got it", count((e) => (e.e === "open" ? e.s || "direct link" : "")))}
${table("Tagged people or events", count((e) => (e.e === "open" ? e.t : "")))}
${table("What they tapped", count((e) => (e.e !== "open" ? e.e + (e.l ? ": " + e.l : "") : "")))}
${table("LocalLift Live film, QR scans", [
  ["All scans", filmKeys.length],
  ["People (devices)", new Set(film.map((e) => e.v)).size],
  ["From the wide video", film.filter((e) => e.c === "film-wide").length],
  ["From the vertical video", film.filter((e) => e.c === "film-vertical").length],
])}${filmNote}
<h2>Latest film scans</h2><table class="log">${film.slice(0, 100).map((e) => `<tr><td>${fmt(e.at)}</td><td>${e.c === "film-wide" ? "Wide video" : "Vertical video"}<br>${esc([e.city, e.region].filter(Boolean).join(", "))} · ${esc(e.dev)} · person ${esc(e.v)}</td></tr>`).join("") || "<tr><td>None yet</td><td></td></tr>"}</table>
<h2>Latest activity</h2><table class="log">${evs.slice(0, 200).map((e) => `<tr><td>${fmt(e.at)}<br><b>${esc(e.e)}</b>${e.l ? " " + esc(e.l) : ""}</td><td>${esc(e.c)}${e.t ? ", " + esc(e.t) : ""}${e.s ? ", via " + esc(e.s) : ""}<br>${esc([e.city, e.region].filter(Boolean).join(", "))} · ${esc(e.dev)} · person ${esc(e.v)}</td></tr>`).join("")}</table>
</div></body></html>`
  return new Response(html, { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } })
}

export const config: Config = { path: "/api/card" }
