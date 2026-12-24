#!/usr/bin/env python3
"""Builds the static Ha Giang With Matt site (English) into the parent folder."""
import html, os, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from content_en import *

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WA = "84983648362"
e = html.escape

SINGLE = {"trekking": "trekking-1200", "clouds": "clouds-1600", "clouds-wide": "clouds-wide-1920", "riders-night": "riders-night-1200",
          "valley": "valley-1200", "flag-group": "flag-group-1200", "dao-family": "dao-family-1200", "cliff-sit": "cliff-sit-800",
          "meal": "meal-800", "hmong-dress": "hmong-dress-800", "matt-portrait": "matt-portrait-900"}

from PIL import Image as _I
def realw(name, w):
    return _I.open(os.path.join(OUT, "img", f"{name}-{w}.webp")).size[0]

def img(name, alt, sizes="100vw", cls="", lazy=True, big=False, mobile=None):
    l = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    if name in SINGLE:
        return f'<img{c} src="img/{SINGLE[name]}.webp" alt="{e(alt)}"{l}>'
    ws = [w for w in (800, 1600, 2400) if os.path.exists(os.path.join(OUT, "img", f"{name}-{w}.webp"))]
    srcset = ", ".join(f"img/{name}-{w}.webp {realw(name, w)}w" for w in ws)
    tag = f'<img{c} src="img/{name}-{1600 if big and 1600 in ws else 800}.webp" srcset="{srcset}" sizes="{sizes}" alt="{e(alt)}"{l}>'
    if mobile:
        mset = ", ".join(f"img/{mobile}-{w}.webp {realw(mobile, w)}w" for w in (800, 1600, 2400) if os.path.exists(os.path.join(OUT, "img", f"{mobile}-{w}.webp")))
        return f'<picture><source media="(max-width:700px) and (orientation:portrait)" srcset="{mset}" sizes="100vw">{tag}</picture>'
    return tag

def wa(text=""):
    return f"https://wa.me/{WA}" + (f"?text={quote(text)}" if text else "")

WA_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>')

NAV = [("tours.html", "Tours"), ("about.html", "About Matt"), ("motorbike-rental.html", "Motorbike rental"),
       ("gallery.html", "Gallery"), ("reviews.html", "Reviews"), ("faq.html", "FAQ"), ("contact.html", "Contact")]

TAG_EMOJI = [("Đồng Văn","📍"),("Who is Matt","🧭"),("Four ways","🏍️"),("Why travel","⛰️"),("Gallery","📸"),("Reviews","⭐"),("Extra services","🛵"),
 ("Before you ask","💬"),("Contact","✉️"),("Next step","👉"),("Overview","🗺️"),("Why this one","✨"),("The route","🛣️"),("Before you book","📋"),
 ("Good to know","🎒"),("The price","💵"),("Other trips","🔁"),("Every trip is private","🤝"),("About Matt","👋"),("Motorbike rental","🏍️"),
 ("The bikes","🔧"),("Rental terms","📜"),("Before you ride","🪪"),("In their words","💬"),("Straight answers","❓"),
 ("On the bike + on foot","⛰️"),("On foot","🌲"),("one guest per rider","🌊"),("On the bike","🏍️")]
TOUR_ACC = {"classic-loop":("#1e8c76","#5fd0b4"),"off-the-map":("#b4532a","#f08a5d"),"cao-bang":("#2f6fa3","#7fb8e6"),"forest-and-stone":("#6f7d2a","#c3d06a")}

def decorate(body, cycle=True):
    import re as _re
    n = [0]
    def rep(m):
        txt = m.group(1)
        emo = next((em for k, em in TAG_EMOJI if k in txt), "")
        n[0] += 1
        cls = f"tag c{(n[0] - 1) % 5 + 1}" if cycle else "tag"
        return f'<span class="{cls}">{emo + " " if emo else ""}{txt}</span>'
    return _re.sub(r'<span class="tag">(.*?)</span>', rep, body)

SITE = "https://hagiangwithmatt.com/"
import json as _json
OG = {"index.html":"og-home","classic-loop.html":"og-classic-loop","off-the-map.html":"og-off-the-map","cao-bang.html":"og-cao-bang",
      "forest-and-stone.html":"og-forest-and-stone","motorbike-rental.html":"og-motorbike-rental","about.html":"og-about"}
PROVIDER = {"@type":"TravelAgency","name":"Ha Giang With Matt","url":SITE,"telephone":"+84983648362"}
PAGES = []

def page(fname, title, desc, body, solid=False, acc=None, schema=None):
    PAGES.append(fname)
    url = SITE if fname == "index.html" else SITE + fname
    ogimg = SITE + "img/" + OG.get(fname, "og-home") + ".jpg"
    blocks = schema or []
    crumbs = [{"@type":"ListItem","position":1,"name":"Home","item":SITE}]
    if fname != "index.html":
        crumbs.append({"@type":"ListItem","position":2,"name":title.split(" — ")[0].split(" | ")[0],"item":url})
        blocks = blocks + [{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":crumbs}]
    ld = "".join(f'<script type="application/ld+json">{_json.dumps(b, ensure_ascii=False)}</script>' for b in blocks)
    seo = (f'<link rel="canonical" href="{url}"><meta property="og:type" content="website"><meta property="og:url" content="{url}">'
           f'<meta property="og:site_name" content="Ha Giang With Matt"><meta name="twitter:card" content="summary_large_image">'
           f'<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="apple-touch-icon.png">'
           f'<meta name="theme-color" content="#0c110f">{ld}')
    body = decorate(body, cycle=acc is None)
    if acc:
        body = f"<style>:root{{--acc:{acc[0]};--acc2:{acc[1]}}}</style>" + body
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
    tours = "".join(f'<a href="{t["slug"]}.html">{e(t["name"])}</a>' for t in TOURS)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Ha Giang With Matt, a small private tour website for motorbike and trekking trips in Ha Giang, northern Vietnam. {e(desc)} Dark green and stone travel site with large photos and WhatsApp booking.">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{ogimg}">{seo}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Barlow+Condensed:wght@500;600&family=Manrope:wght@400;500;600&family=Edu+VIC+WA+NT+Hand:wght@500..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<header class="nav{' always' if solid else ''}" id="nav"><div class="wrap">
 <a class="logo" href="index.html"><b>Matt</b><span>HA GIANG</span></a>
 <nav class="links" id="links" aria-label="Main">{links}</nav>
 <div class="lang"><a class="on" href="{fname}">EN</a><a href="{fname}" title="Vietnamese version comes with the full build">VI</a></div>
 <a class="btn wa" href="{wa()}" target="_blank" rel="noopener">WhatsApp</a>
 <button class="burger" id="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
 <div><a class="logo" href="index.html"><b>Matt</b><span>HA GIANG</span></a><p style="margin:0;max-width:36ch">Private motorbike and trekking trips from Đồng Văn, Hà Giang, Việt Nam. I answer my own phone.</p></div>
 <div><h4>Trips</h4>{tours}<a href="motorbike-rental.html">Motorbike rental</a></div>
 <div><h4>Site</h4><a href="about.html">About Matt</a><a href="gallery.html">Gallery</a><a href="reviews.html">Reviews</a><a href="faq.html">FAQ</a><a href="contact.html">Contact</a></div>
 <div><h4>Contact</h4><a href="{wa()}" target="_blank" rel="noopener">WhatsApp {WA_NUMBER}</a><a href="https://m.me/bigtsosadbro" target="_blank" rel="noopener">Messenger</a><a href="https://www.facebook.com/bigtsosadbro/" target="_blank" rel="noopener">Facebook</a><a href="https://www.tiktok.com/@matthewtour" target="_blank" rel="noopener">TikTok</a></div>
 <div class="copy">© 2026 Ha Giang With Matt · Photographs taken on real trips in Hà Giang and Cao Bằng.</div>
</div></footer>
<a class="float" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat with Matt on WhatsApp">{WA_SVG}<span>Chat with Matt</span></a>
<script src="js/site.js"></script>
</body>
</html>"""
    open(os.path.join(OUT, fname), "w", encoding="utf-8").write(doc)

# ---------- shared blocks ----------
def lvl(n):
    words = ["", "Easy", "Moderate", "Active"]
    return f'<span><span class="lvl">{"".join(f"<i class={chr(34)}on{chr(34)}></i>" if i <= n else "<i></i>" for i in (1,2,3))}</span>{words[n]}</span>'

def cards():
    out = []
    for t in TOURS:
        lis = "".join(f"<li>{e(p)}</li>" for p in t["card"])
        out.append(f'''<a class="card" href="{t["slug"]}.html" style="--c1:{TOUR_ACC[t['slug']][0]};--c2:{TOUR_ACC[t['slug']][1]}">
 <div class="ph">{img(t["img"], t["name"], "(max-width:600px) 92vw, (max-width:1100px) 70vw, 40vw")}<span class="days">{e(t["days"])}</span></div>
 <div class="body"><div class="kind">{e(t["kind"])}</div><h3>{e(t["name"])}</h3><ul>{lis}</ul>
 <div class="price"><span>from</span><b>${t["from_"]}</b><span>/ person</span></div>
 <div class="go">See itinerary &amp; price<i>→</i></div></div></a>''')
    return f'<div class="grid4">{"".join(out)}</div>'

def compare():
    rows = "".join(f'<tr><td><a href="{t["slug"]}.html">{e(t["name"])}</a></td><td>{e(t["days"])}</td><td>{e(t["mostly"])}</td><td>{lvl(t["effort"])}</td><td>{e(t["cmp_price"])}</td></tr>' for t in TOURS)
    return f'''<div class="compare"><h3 style="font-size:28px;margin-bottom:16px">Which trip fits you?</h3>
<div style="overflow-x:auto"><table class="stack"><thead><tr><th>Trip</th><th>Days</th><th>Mostly</th><th>Effort</th><th>Price</th></tr></thead><tbody>{rows}</tbody></table></div></div>'''

def next_band(text="I will tell you honestly whether it is a good time to come, and which trip fits you."):
    return f'''<section class="band dark" style="padding-block:clamp(56px,7vw,96px)"><div class="wrap next">
<div><span class="tag">Next step</span><h2 style="margin-top:10px">Tell me your dates</h2><p>{e(text)}</p></div>
<div class="cta"><a class="btn wa" href="{wa("Hi Matt, ")}" target="_blank" rel="noopener">{WA_SVG}Message Matt on WhatsApp</a><a class="btn ghost" href="contact.html">Use the short form</a></div>
</div></section>'''

def plan_form(intro_line="Hi Matt!", trip_select=True, extra=""):
    opts = "".join(f"<option>{e(t['name'])} · {e(t['days'])}</option>" for t in TOURS)
    sel = f'''<label class="full">Which trip?<select data-k="Trip"><option>Not sure yet — help me choose</option>{opts}</select></label>''' if trip_select else ""
    return f'''<form class="bookform" data-wa="{e(intro_line)}" novalidate>
{extra}{sel}
<label>When are you coming?<input type="month" data-k="When"></label>
<label>How many of you?<input type="number" min="1" max="5" value="2" inputmode="numeric" data-k="People"></label>
<div class="full"><div style="font:600 16px var(--label);letter-spacing:.03em;color:rgba(255,255,255,.72);margin-bottom:8px">How do you want to ride?</div>
<div class="seg" data-k="Riding"><label><input type="radio" name="ride" value="Easy rider (Matt drives)" checked>Easy rider</label><label><input type="radio" name="ride" value="Self-drive">Self-drive</label><label><input type="radio" name="ride" value="Not sure">Not sure</label></div></div>
<label class="full">Your name<input type="text" autocomplete="name" data-k="Name" placeholder="So I know who I'm talking to"></label>
<label class="full">Anything I should know? (optional)<textarea data-k="Note" placeholder="Riding experience, food needs, questions…"></textarea></label>
<div class="send"><a class="btn wa js-send" href="{wa()}" target="_blank" rel="noopener">{WA_SVG}Open WhatsApp with this</a><small>Nothing is stored on this website.</small></div>
</form>'''

def mosaic(items):
    sz = {"w": "(max-width:700px) 92vw, 50vw", "t": "(max-width:700px) 46vw, 25vw", "": "(max-width:700px) 60vw, 30vw"}
    figs = "".join(f'<figure class="{k}">{img(n, c, sz[k])}<figcaption>{e(c)}</figcaption></figure>' for n, c, k in items)
    return f'<div class="mosaic">{figs}</div>'


# ---------- schematic route map ----------
LABEL_OFF = {"Hanoi":(0,26,"middle"),"Ha Giang":(-12,22,"end"),"H'mong villa":(12,-8,"start"),"Thon Tha":(-12,8,"end"),"Quan Ba":(-12,-4,"end"),"Khau Lan":(-12,14,"end"),
 "Yen Minh":(0,26,"middle"),"Sa Phin":(-12,4,"end"),"Lung Cu":(-12,4,"end"),"Dong Van":(-12,-8,"end"),"Ma Pi Leng":(12,-10,"start"),
 "Meo Vac":(14,6,"start"),"Khau Vai":(14,10,"start"),"Du Gia":(14,16,"start"),"Ban An":(0,26,"middle"),"Lung Tam":(0,-14,"middle"),
 "Thuan Hoa":(0,26,"middle"),"Bao Lac":(0,26,"middle"),"Pac Bo":(0,-14,"middle"),"Phong Nam":(0,26,"middle"),"Ban Gioc":(0,-14,"middle"),"Cao Bang":(0,26,"middle")}

def _smooth(pts):
    if len(pts) < 2: return ""
    d = f"M{pts[0][0]},{pts[0][1]}"
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]; p1, p2 = pts[i], pts[i + 1]; p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.0f},{c1[1]:.0f} {c2[0]:.0f},{c2[1]:.0f} {p2[0]},{p2[1]}"
    return d

def route_map(slug):
    legs = MAPS[slug]; bus = BUS[slug]
    used = {n for _, ns, _ in legs for n in ns} | {"Hanoi"}
    xs = [NODES[n][0] for n in used]; ys = [NODES[n][1] for n in used]
    x0, y0, x1, y1 = min(xs) - 120, min(ys) - 40, max(xs) + 110, max(ys) + 44
    out = []
    for a, b, lab in bus:
        (ax, ay), (bx, by) = NODES[a], NODES[b]
        mx, my = (ax + bx) / 2, max(ay, by) + 10
        out.append(f'<path d="M{ax},{ay} Q{mx:.0f},{my:.0f} {bx},{by}" fill="none" stroke="#8a918b" stroke-width="2" stroke-dasharray="6 6"/>')
    for i, (day, ns, km) in enumerate(legs):
        col = "var(--acc,#1e8c76)" if i % 2 == 0 else "#10150f"
        out.append(f'<path d="{_smooth([NODES[n] for n in ns])}" fill="none" style="stroke:{col}" stroke-width="5" stroke-linecap="round"/>')
    import math
    for i, (day, ns, km) in enumerate(legs):
        pts = [NODES[n] for n in ns]
        seg = [math.dist(pts[j], pts[j + 1]) for j in range(len(pts) - 1)]
        half, acc, j = sum(seg) / 2, 0, 0
        while acc + seg[j] < half: acc += seg[j]; j += 1
        t_ = (half - acc) / seg[j]; (ax, ay), (bx, by) = pts[j], pts[j + 1]
        mx_, my_ = ax + (bx - ax) * t_, ay + (by - ay) * t_
        nx, ny = -(by - ay) / seg[j], (bx - ax) / seg[j]
        side = 1 if (nx * (mx_ - (x0 + x1) / 2) + ny * (my_ - (y0 + y1) / 2)) > 0 else -1
        cx, cy = mx_ + nx * 24 * side, my_ + ny * 24 * side
        col = "#1e8c76" if i % 2 == 0 else "#10150f"
    stops = [ns[0] for _, ns, _ in legs] + [legs[-1][1][-1]]
    for n in used:
        x, y = NODES[n]; dx, dy, an = LABEL_OFF.get(n, (12, -8, "start"))
        big = n in stops or n == "Hanoi"
        fill = "#10150f" if n == "Hanoi" else "#fff"
        out.append(f'<circle cx="{x}" cy="{y}" r="{7 if big else 4.5}" fill="{fill}" stroke="#10150f" stroke-width="2.5"/>')
        out.append(f'<text x="{x + dx}" y="{y + dy}" text-anchor="{an}" class="{"nb" if big else "ns"}">{e(n)}</text>')
    k = max(1, (x1 - x0) / 620)
    svg = (f'<svg viewBox="{x0} {y0} {x1 - x0} {y1 - y0}" role="img" aria-label="Schematic route map" class="rmap">'
           f'<style>.dn{{font:600 {15*k:.0f}px var(--label);fill:#fff}}.nb{{font:600 {17*k:.0f}px var(--label);fill:#10150f}}.ns{{font:500 {14*k:.0f}px var(--label);fill:#566059}}</style>{"".join(out)}</svg>')
    def kmv(k):
        import re as _r; m = _r.search(r"\d+", k); return int(m.group()) if m else 0
    mx = max(kmv(k) for _, _, k in legs)
    rows = [f'<li class="bus"><b>Before</b><span>{e(bus[0][0])} → {e(bus[0][1])}</span><em>{e(bus[0][2])}</em></li>']
    for day, ns, km in legs:
        rows.append(f'<li><b>Day {day}</b><span>{e(ns[0])} → {e(ns[-1])}<i style="width:{max(6, kmv(km) / mx * 100):.0f}%"></i></span><em>{e(km)}</em></li>')
    rows.append(f'<li class="bus"><b>After</b><span>{e(bus[1][0])} → {e(bus[1][1])}</span><em>{e(bus[1][2])}</em></li>')
    return (f'<div class="routebox"><figure>{svg}<figcaption>Schematic map, not to scale. Distances are approximate.</figcaption></figure>'
            f'<ol class="kms">{"".join(rows)}</ol></div>')

def book_form(t):
    opts = "".join(f'<option value="{e(n)}" data-p2="{a}" data-p3="{b}" data-group="{250 if "SUV" in n else 0}">{e(n)}</option>' for n, a, b in BOOK[t["slug"]])
    extra = ""
    if t["slug"] == "off-the-map":
        opts += '<option value="Mix — some ride, some sit" data-p2="0" data-p3="0">Mix — some ride, some sit</option>'
        extra = '<label class="full">Night 3<select data-k="Night 3"><option value="Homestay in Du Gia" data-vnd="0">Homestay in Du Gia</option><option value="Camp on the White Cliff" data-vnd="1200000">Camp on the White Cliff (+1,200,000₫ per person)</option></select></label>'
    if t["slug"] == "forest-and-stone":
        extra = '<label class="full">Night 4 in Ha Giang City<select data-k="Night 4"><option>Homestay</option><option>Hotel</option></select></label>'
    return f"""<form class="bookform" id="book" data-wa="{e(f"Hi Matt, I'd like to book {t['name']} ({t['days']}).")}" data-est novalidate>
<h3>Book this trip</h3><p class="hint">Pick your dates and group. Your request opens in WhatsApp, ready to send — nothing is paid here.</p>
<label class="full">How do you travel?<select data-k="Option" class="js-opt">{opts}</select></label>
{extra}
<label>When are you coming?<input type="month" data-k="When"></label>
<label>How many of you?<input type="number" min="1" max="5" value="2" inputmode="numeric" data-k="People" class="js-people"></label>
<label class="full">Your name<input type="text" autocomplete="name" data-k="Name" placeholder="So I know who I'm talking to"></label>
<label class="full">Anything I should know? (optional)<textarea data-k="Note" placeholder="Riding experience, children's ages, food needs, questions…"></textarea></label>
<div class="est full" aria-live="polite"><small>Estimated total</small><b class="js-est">—</b><span class="js-est-note"></span></div>
<div class="send"><a class="btn wa js-send" href="{wa()}" target="_blank" rel="noopener">{WA_SVG}Send booking request</a><small>Children aged 14–17 get 5–10% off — I will confirm the final price.</small></div>
</form>"""


SRC_ICON = {
 "Google": '<svg viewBox="0 0 48 48" width="18" height="18" aria-hidden="true"><path fill="#4285F4" d="M45 24.5c0-1.6-.1-3.1-.4-4.5H24v8.5h11.8c-.5 2.7-2.1 5-4.4 6.6v5.5h7.1C42.7 36.7 45 31.1 45 24.5z"/><path fill="#34A853" d="M24 46c5.9 0 10.9-2 14.5-5.4l-7.1-5.5c-2 1.3-4.5 2.1-7.4 2.1-5.7 0-10.5-3.8-12.2-9H4.5v5.7C8.1 41 15.5 46 24 46z"/><path fill="#FBBC05" d="M11.8 28.2c-.4-1.3-.7-2.7-.7-4.2s.3-2.9.7-4.2v-5.7H4.5C3 17.1 2 20.4 2 24s1 6.9 2.5 9.9l7.3-5.7z"/><path fill="#EA4335" d="M24 10.8c3.2 0 6.1 1.1 8.4 3.3l6.3-6.3C34.9 4.2 29.9 2 24 2 15.5 2 8.1 7 4.5 14.1l7.3 5.7c1.7-5.2 6.5-9 12.2-9z"/></svg>',
 "Facebook": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="#1877F2" d="M24 12a12 12 0 1 0-13.9 11.9v-8.4h-3V12h3V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.2 2.7.2v3h-1.5c-1.5 0-2 .9-2 1.9V12h3.4l-.5 3.5h-2.9v8.4A12 12 0 0 0 24 12z"/></svg>',
 "Messenger": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="#0A7CFF" d="M12 2C6.4 2 2 6.1 2 11.7c0 2.9 1.2 5.5 3.2 7.3v3.5l3.1-1.7c1.1.3 2.3.5 3.7.5 5.6 0 10-4.1 10-9.6S17.6 2 12 2zm1 12.9-2.5-2.7-5 2.7 5.5-5.8 2.6 2.7 4.9-2.7-5.5 5.8z"/></svg>',
}
AV_COLORS = ["#1e8c76", "#a14a3b", "#3c5a99", "#8a6d1e", "#5b4b8a"]

def reviews_block(head=True):
    G = GOOGLE
    cards = ""
    for i, r in enumerate(REVIEWS):
        when = f' · {e(r["date"])}' if r.get("date") else ""
        src = f'<a href="{e(r["url"])}" target="_blank" rel="noopener">{SRC_ICON[r["source"]]} {e(r["source"])}</a>' if r.get("url") else f'<span>{SRC_ICON[r["source"]]} {e(r["source"])}</span>'
        cards += (f'<figure class="rcard"><div class="rhead"><i style="background:{AV_COLORS[i % 5]}">{e(r["name"][:1])}</i>'
                  f'<div><b>{e(r["name"])}</b><small>Traveller{when}</small></div><div class="rsrc">{src}</div></div>'
                  f'<div class="stars" aria-label="5 stars">★★★★★</div><blockquote>{e(r["text"])}</blockquote></figure>')
    if G["rating"] and G["count"]:
        summary = f'<div class="gsum">{SRC_ICON["Google"]}<b>{e(str(G["rating"]))}</b><span class="stars">★★★★★</span><span>{e(str(G["count"]))} reviews on Google</span></div>'
    else:
        summary = f'<div class="gsum">{SRC_ICON["Google"]}<span>Google reviews are just getting started — be one of the first.</span></div>'
    see = (f'<a class="btn ghost" href="{e(G["maps_url"])}" target="_blank" rel="noopener">See all reviews on Google</a>' if G["maps_url"]
           else '<span class="btn ghost off" aria-disabled="true">Google link coming soon</span>')
    write = (f'<a class="btn wa" href="{e(G["review_url"])}" target="_blank" rel="noopener">Write a Google review</a>' if G["review_url"]
             else f'<a class="btn wa" href="{wa("Hi Matt, here is my review: ")}" target="_blank" rel="noopener">{WA_SVG}Send me your review</a>')
    others = "".join(f'<a href="{e(url)}" target="_blank" rel="noopener">{SRC_ICON.get(n, "")} {e(n)}</a>' for n, _, url in REVIEW_LINKS if url and n != "Google")
    h = ('<div class="head"><div><span class="tag">Reviews</span><h2>What travellers say</h2></div>'
         '<p class="lede">Real words from real trips, copied exactly as they were written. Nothing here is written by me.</p></div>') if head else ""
    return f"""<section class="band"><div class="wrap">{h}
<style>.gbar{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin-bottom:20px}}
.gsum{{display:flex;flex-wrap:wrap;align-items:center;gap:10px;font-size:15.5px;color:var(--mute)}}.gsum svg{{width:26px;height:26px}}.gsum b{{font:600 34px/1 var(--label);color:var(--ink)}}.gsum .stars{{color:#f4b400;letter-spacing:2px}}
.gbtns{{display:flex;flex-wrap:wrap;gap:10px}}.gbtns .btn{{min-height:44px;font-size:17px;padding:0 18px}}.btn.off{{opacity:.55;cursor:default}}
.rgrid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}}
.rcard{{margin:0;background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px;display:flex;flex-direction:column;gap:12px}}
.rhead{{display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:12px;align-items:center}}
.rhead i{{width:44px;height:44px;border-radius:50%;color:#fff;display:grid;place-items:center;font:600 20px var(--body);font-style:normal}}
.rhead b{{display:block;font:600 18px var(--label)}}.rhead small{{color:var(--mute);font-size:13.5px}}
.rsrc a,.rsrc span{{display:inline-flex;align-items:center;gap:6px;font:600 15px var(--label);color:var(--mute);text-decoration:none}}
.rcard .stars{{color:#f4b400;letter-spacing:3px}}.rcard blockquote{{margin:0;font-size:16.5px;line-height:1.6}}
.rmore{{margin-top:16px;display:flex;flex-wrap:wrap;gap:16px;font:600 16px var(--label)}}.rmore a{{display:inline-flex;gap:6px;align-items:center;text-decoration:none;color:var(--mute)}}</style>
<div class="gbar">{summary}<div class="gbtns">{see}{write}</div></div>
<div class="rgrid">{cards}</div>
<div class="rmore">{others}</div>
</div></section>"""

# ---------- home ----------
def home():
    why = "".join(f"<div><h3>{e(h)}</h3><p>{e(p)}</p></div>" for h, p in WHY)
    faqs = "".join(f'<details{"" if i else " open"}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(FAQ[:5]))
    body = f'''
<style>
.hero{{background:var(--deep);color:#fff;padding-top:72px}}
.hero .frame{{position:relative}}
.hero .vid{{position:relative;width:100%;aspect-ratio:16/9;max-height:calc(100svh - 72px);overflow:hidden;background:#000}}
.hero video,.hero .poster{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.hero .vid::after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,12,10,.7),rgba(8,12,10,.15) 55%,rgba(8,12,10,0)),linear-gradient(0deg,rgba(8,12,10,.6),transparent 40%)}}
.hero .copy{{position:absolute;inset:auto 0 0 0;z-index:2;padding-bottom:clamp(28px,5vw,64px);text-shadow:0 1px 18px rgba(0,0,0,.3)}}
.hero .tag{{font-size:19px;color:var(--jade2)}}
.hero h1{{max-width:13ch;margin:14px 0 0}}
.hero p.sub{{font-size:clamp(17px,1.5vw,20px);max-width:46ch;margin:18px 0 26px;opacity:.92}}
.hero .cta{{display:flex;flex-wrap:wrap;gap:12px}}
.facts{{border-top:1px solid var(--dline)}}
.facts ul{{list-style:none;margin:0 auto;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));padding-block:20px}}
.facts li{{font-size:14px;color:rgba(255,255,255,.65)}}.facts b{{display:block;font:600 34px/1.1 var(--label);color:#fff}}
@media(max-width:900px){{.hero .vid::after{{background:linear-gradient(0deg,rgba(8,12,10,.35),transparent 50%)}}.hero .copy{{position:static;padding-top:28px;text-shadow:none}}.hero h1{{font-size:clamp(36px,9vw,52px)}}}}
@media(max-width:700px){{.facts ul{{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:16px}}}}
.intro{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(32px,6vw,96px);align-items:center}}
.intro figure{{margin:0}}.intro img{{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:70% 20%;border-radius:6px}}
.intro figcaption{{font:500 17px var(--label);color:var(--mute);margin-top:10px}}
.intro h2{{margin:12px 0 22px}}.intro p{{max-width:58ch;margin:0 0 16px}}
.quote{{font:500 italic clamp(22px,2.2vw,28px)/1.3 var(--display);border-left:3px solid var(--jade);padding-left:20px;margin:26px 0}}
@media(max-width:800px){{.intro{{grid-template-columns:1fr}}.intro img{{aspect-ratio:1/1}}}}
.why{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(32px,5vw,80px);align-items:start}}
.why figure{{margin:0;position:sticky;top:96px}}.why figure img{{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:6px}}
.why figcaption{{font:500 17px var(--label);color:var(--mute);margin-top:10px}}
.points{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:30px 34px;margin-top:30px}}
.points h3{{font-size:24px;margin-bottom:8px}}.points p{{margin:0;font-size:15.5px;color:var(--mute)}}
.promise{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-top:clamp(48px,6vw,80px);padding-top:30px;border-top:1px solid var(--line)}}
.promise b{{display:block;font:600 clamp(36px,4vw,52px)/1 var(--label);color:var(--jade)}}.promise span{{font-size:15px;color:var(--mute)}}
@media(max-width:900px){{.why{{grid-template-columns:1fr}}.why figure{{position:static}}.why figure img{{aspect-ratio:16/10}}.promise{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:520px){{.points{{grid-template-columns:1fr}}}}
.rev{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(32px,5vw,80px);align-items:center}}
.rev blockquote{{margin:0;font:500 clamp(26px,3vw,38px)/1.25 var(--display)}}
.rev .stars{{color:var(--jade);letter-spacing:4px;margin-bottom:18px;font-size:20px}}
.rev cite{{display:block;font:600 19px var(--label);font-style:normal;margin-top:22px}}.rev cite span{{color:var(--mute);font-weight:500}}
.rev aside{{background:var(--stone);padding:32px;border-radius:8px}}.rev aside h3{{margin-bottom:10px}}.rev aside p{{margin:0 0 20px;color:var(--mute);font-size:15.5px}}
@media(max-width:900px){{.rev{{grid-template-columns:1fr}}}}
.ex2{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}}
.ex{{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);background:#fff;border-radius:8px;overflow:hidden;border:1px solid var(--line)}}
.ex img{{width:100%;height:100%;object-fit:cover;min-height:280px}}
.ex div{{padding:26px;display:flex;flex-direction:column}}.ex h3{{margin-bottom:8px}}.ex p{{margin:0 0 16px;color:var(--mute);font-size:15.5px}}
.ex .p{{margin-top:auto;margin-bottom:14px;font:500 18px var(--label);color:var(--mute)}}.ex .p b{{font:600 34px var(--label);color:var(--ink)}}
@media(max-width:1000px){{.ex2{{grid-template-columns:1fr}}}}@media(max-width:520px){{.ex{{grid-template-columns:1fr}}.ex img{{min-height:0;aspect-ratio:16/10}}}}
.faqGrid{{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:clamp(28px,5vw,80px)}}
@media(max-width:800px){{.faqGrid{{grid-template-columns:1fr}}}}
</style>
<section class="hero" id="top">
 <div class="frame"><div class="vid"><img class="poster" src="video/hero-poster.webp" alt="" fetchpriority="high">
  <video id="heroVid" autoplay muted loop playsinline preload="metadata" aria-hidden="true" data-large="video/hero-wide.mp4" data-small="video/hero-720.mp4"></video></div>
  <div class="copy wrap"><span class="tag">Đồng Văn · Hà Giang · Vietnam</span>
   <h1>These are the mountains I grew up in. <em>Come and see them properly.</em></h1>
   <p class="sub">Private motorbike and trekking trips through Ha Giang with a local guide. Small roads, family kitchens, no convoys.</p>
   <div class="cta"><a class="btn light" href="tours.html">See the four trips</a><a class="btn wa" href="#plan">{WA_SVG}Plan on WhatsApp</a></div>
  </div>
 </div>
 <div class="facts"><ul class="wrap"><li><b>From $190</b>per person</li><li><b>3–5 days</b>four ways to travel</li><li><b>2–5 guests</b>never merged</li><li><b>Easy rider</b>or ride yourself</li></ul></div>
</section>

<section class="band"><div class="wrap intro">
 <figure>{img("matt-portrait", "Matt, a local guide from Đồng Văn")}<figcaption>Matt — a local guide from Đồng Văn</figcaption></figure>
 <div><span class="tag">Who is Matt</span><h2>A local who came back home</h2>
 <p>My mother's family is Tày, and my grandmother traded goods across the Chinese border and sold them in the villages around here. I grew up in these markets, hearing different languages and learning how life in the mountains really works.</p>
 <p>I started guiding in 2018. Later I left to build websites in Hanoi — but I missed the villages, the food and the people. So I came back, and in 2026 I am back on these roads full time.</p>
 <p class="quote">“I don't want to show you Ha Giang from the road. I want to show you the Ha Giang I know.”</p>
 <a class="textlink" href="about.html">Read Matt's full story →</a></div>
</div></section>

<section class="band dark" id="tours"><div class="wrap">
 <div class="head"><div><span class="tag">Four ways to travel</span><h2>Choose your trip</h2></div><p class="lede">Every trip is private: two to five people, never merged with strangers. Open a trip for the full day-by-day plan, what's included and the price.</p></div>
 {cards()}
 <div style="margin-top:clamp(48px,6vw,80px)">{compare()}</div>
</div></section>

<section class="band"><div class="wrap">
 <div class="why">
  <figure>{img("matt-guests-canyon", "Matt with guests on a boat in the Nho Que canyon", "(max-width:900px) 92vw, 40vw")}<figcaption>With guests on the Nho Que river</figcaption></figure>
  <div><span class="tag">Why travel with Matt</span><h2 style="margin-top:12px">What you are actually paying for</h2><div class="points">{why}</div></div>
 </div>
 <div class="promise"><div><b>5</b><span>guests at most, ever</span></div><div><b>0</b><span>groups merged with strangers</span></div><div><b>Full-face</b><span>helmets, insured bikes</span></div><div><b>7 days</b><span>free cancellation before you start</span></div></div>
</div></section>

<section class="band stone"><div class="wrap">
 <div class="head"><div><span class="tag">Gallery</span><h2>No stock photos, no filters</h2></div><a class="textlink" href="gallery.html">See the full gallery →</a></div>
 {mosaic(GALLERY)}
</div></section>

{reviews_block()}

<section class="band stone"><div class="wrap">
 <div class="head"><div><span class="tag">Extra services</span><h2>Also from Ha Giang</h2></div><p class="lede">Riding on your own, or want to take the mountains home?</p></div>
 <div class="ex2">
  <article class="ex">{img("bikes-wr", "Yamaha WR155 motorbikes ready for rental", "(max-width:520px) 92vw, 40vw")}<div><h3>Motorbike rental</h3><p>Wave, Exciter, XR150, WR155 and CFMoto 450MT — serviced before every trip, delivered free to your hotel, helmet and raincoat included.</p><div class="p">from <b>180,000₫</b> / day</div><a class="btn dark" href="motorbike-rental.html">See bikes &amp; prices</a></div></article>
  <article class="ex">{img("homestay-meal", "Ha Giang family-style meal")}<div><h3>Local produce</h3><p>Mèo Vạc mint honey and specialities from the stone plateau — homemade, no preservatives, vacuum-sealed and delivered across Vietnam in 2–3 days.</p><div class="p">Gift set of four · <b>1,089,000₫</b></div><a class="btn ghost" href="{wa("Hi Matt, I'd like to order local produce.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div></article>
 </div>
</div></section>

<section class="band"><div class="wrap faqGrid">
 <div><span class="tag">Before you ask</span><h2 style="margin-top:12px">Questions</h2><p class="lede" style="margin:18px 0 22px">Straight answers to what people ask most.</p><a class="textlink" href="faq.html">All questions →</a></div>
 <div>{faqs}</div>
</div></section>

<section class="band dark" id="plan"><div class="wrap two">
 <div><span class="tag">Contact</span><h2 style="margin-top:12px">Tell me your dates</h2>
 <p class="lede" style="margin:22px 0 26px">A few quick questions. Your answers open in WhatsApp as a ready-made message — I reply myself and tell you honestly whether it's a good time to come.</p>
 <p style="color:rgba(255,255,255,.7);line-height:2;margin:0">WhatsApp / Zalo: <a href="{wa()}" target="_blank" rel="noopener">{WA_NUMBER}</a></p></div>
 {plan_form()}
</div></section>'''
    page("index.html", "Ha Giang Loop Tours with a Local Guide | Ha Giang With Matt",
         "Private Ha Giang Loop tours by motorbike and on foot with Matt, a local guide raised in Dong Van. Easy rider or self-drive, 2–5 guests, never merged. From $190.", body,
         schema=[{"@context":"https://schema.org", **PROVIDER, "image":SITE+"img/og-home.jpg", "priceRange":"$190–$549",
                  "address":{"@type":"PostalAddress","addressLocality":"Ha Giang","addressCountry":"VN"},"areaServed":["Ha Giang","Cao Bang"],
                  "sameAs":["https://www.facebook.com/bigtsosadbro/","https://www.tiktok.com/@matthewtour"]}])

# ---------- tour pages ----------
def tour(t):
    facts = "".join(f"<div><small>{e(a)}</small><b>{e(b)}</b><span>{e(c)}</span></div>" for a, b, c in t["facts"])
    intro = "".join(f"<p>{e(p)}</p>" for p in t["intro"])
    diff = "".join(f"<div><h3>{e(h)}</h3><p>{e(p)}</p></div>" for h, p in t["diff"])
    days = ""
    for i, (lab, title, summ, stops) in enumerate(t["route"]):
        lis = "".join(f"<li><b>{e(h)}</b><p>{e(p)}</p></li>" for h, p in stops)
        days += f'<article class="day"><div><div class="n">{e(lab)}</div><h3>{e(title)}</h3><div class="sum">{e(summ)}</div></div><ol>{lis}</ol></article>'
    eff = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in t["effort_rows"])
    months = "".join(f'<div class="{"good" if g else ""}"><b>{e(m)}</b><span>{e(d)}</span></div>' for m, d, g in MONTHS)
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    prices = "".join(f"<div><small>{e(a)}</small><b>{e(b)}</b><span>{e(c)}</span></div>" for a, b, c in t["prices"])
    notes = ([t["extra_note"]] if t["extra_note"] else []) + RESERVE
    form = book_form(t)
    others = [o for o in TOURS if o is not t]
    other_cards = "".join(f'<a class="card" href="{o["slug"]}.html"><div class="ph" style="aspect-ratio:16/10">{img(o["img"], o["name"], "(max-width:600px) 92vw, 30vw")}<span class="days">{e(o["days"])}</span></div><div class="body"><h3 style="font-size:26px">{e(o["name"])}</h3><div class="price" style="margin:6px 0 0"><span>from</span><b style="font-size:38px">${o["from_"]}</b></div></div></a>' for o in others)
    photos = "".join(f"<figure style='margin:0'>{img(p, t['name'], '(max-width:700px) 92vw, 33vw')}</figure>" for p in t["photos"])
    body = f'''
<section class="phero">{img(t["hero"], t["name"], "(max-width:700px) 260vw, 100vw", lazy=False, big=True, mobile=t.get("hero_m"))}
 <div class="wrap"><span class="tag">{e(t["kind"])} · {e(t["days"].split(" · ")[0])}</span><h1>{e(t["name"])}</h1>
 <div class="meta">{e(t["meta"])}</div><p class="sub">{e(t["lede"])}</p>
 <div class="cta"><a class="btn wa" href="#book">Book this trip — from ${t["from_"]}</a><a class="btn ghost" href="#route">See the day-by-day</a></div></div>
</section>
<nav class="subnav" aria-label="On this page"><div class="wrap"><a href="#overview">Overview</a><a href="#route">Route</a><a href="#numbers">Honest numbers</a><a href="#included">What's included</a><a href="#price">Price</a><a class="btn wa" href="#book">Book</a></div></nav>

<section class="band" id="overview"><div class="wrap">
 <div class="two"><div><span class="tag">Overview</span><h2 style="margin-top:12px">The experience</h2></div><div class="lede" style="color:var(--ink)">{intro}</div></div>
 <div class="facts4" style="margin-top:clamp(36px,5vw,56px)">{facts}</div>
 <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:20px" class="tphotos">{photos}</div>
 <style>.tphotos img{{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:6px}}@media(max-width:700px){{.tphotos{{grid-template-columns:1fr 1fr!important}}.tphotos figure:first-child{{grid-column:1/-1}}}}</style>
</div></section>

<section class="band dark" style="padding-block:clamp(56px,7vw,96px)"><div class="wrap">
 <span class="tag">Why this one</span><h2 style="margin:12px 0 36px">What makes it different</h2><div class="diff">{diff}</div>
</div></section>

<section class="band stone" id="route"><div class="wrap">
 <div class="head"><div><span class="tag">The route</span><h2>Daily distances</h2></div><p class="lede">The plan bends around the sky. Times are a guide, not a timetable.</p></div>
 {route_map(t["slug"])}
 <h2 style="margin:clamp(48px,6vw,72px) 0 28px">Day by day</h2>
 <div class="days">{days}</div>
</div></section>

<section class="band" id="numbers"><div class="wrap two">
 <div><span class="tag">Before you book</span><h2 style="margin:12px 0 26px">Honest numbers</h2>
  <table class="effort"><thead><tr><th>Day</th><th>What it involves</th><th>Effort</th></tr></thead><tbody>{eff}</tbody></table></div>
 <div><h3 style="margin-bottom:12px">Is this the right trip for me?</h3><p style="color:var(--mute);margin:0 0 34px">{e(t["right"])}</p>
  <h3 style="margin-bottom:6px">When to come</h3><div class="months">{months}</div></div>
</div></section>

<section class="band stone" id="included"><div class="wrap">
 <div class="head"><div><span class="tag">Good to know</span><h2>Trip essentials</h2></div></div>
 <div class="ess"><div class="yes"><h3>Included</h3><ul>{li(t["incl"])}</ul></div><div class="no"><h3>Not included</h3><ul>{li(t["excl"])}</ul></div><div class="bring"><h3>What to bring</h3><ul>{li(t["bring"])}</ul></div></div>
</div></section>

<section class="band dark" id="price"><div class="wrap two">
 <div><span class="tag">The price</span><h2 style="margin:12px 0 16px">Everything in, one number</h2><p class="lede" style="margin:0 0 22px">{e(t["price_intro"])}</p>
  <div class="prices">{prices}</div><ul class="notes">{li(notes)}</ul></div>
 {form}
</div></section>

<section class="band"><div class="wrap">
 <div class="head"><div><span class="tag">Other trips</span><h2>Not quite right?</h2></div><a class="textlink" href="tours.html">Compare all four →</a></div>
 <div class="grid4" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{other_cards}</div>
</div></section>'''
    page(f'{t["slug"]}.html', f'{t["name"]} — {t["days"]} | Ha Giang With Matt', t["lede"], body, acc=TOUR_ACC[t["slug"]],
         schema=[{"@context":"https://schema.org","@type":"TouristTrip","name":t["name"],"description":t["lede"],"url":SITE+t["slug"]+".html",
                  "image":SITE+"img/"+OG[t["slug"]+".html"]+".jpg","provider":PROVIDER,
                  "itinerary":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":r[0]+" — "+r[1]} for i, r in enumerate(t["route"])]},
                  "offers":{"@type":"Offer","price":t["from_"],"priceCurrency":"USD","url":SITE+t["slug"]+".html","availability":"https://schema.org/InStock"}}])

# ---------- tours overview ----------
def tours_page():
    body = f'''<section class="phero short"><div class="wrap"><span class="tag">Every trip is private</span><h1>Four ways through Ha Giang</h1>
<p class="sub">Maximum five guests. I never merge groups. Two people is enough to depart.</p></div></section>
<section class="band dark" style="padding-top:20px"><div class="wrap">{cards()}<div style="margin-top:clamp(48px,6vw,80px)">{compare()}</div></div></section>
{next_band()}'''
    page("tours.html", "Ha Giang Tours — Easy Rider, Off-Road & Trekking | Matt", "Compare four private Ha Giang tours: The Classic Loop, Off The Map, Ha Giang to Cao Bang and Forest & Stone. 3 to 5 days, 2–5 guests, sleeper bus from Hanoi included.", body, solid=True)

# ---------- about ----------
def about():
    parts = []
    for kind, *rest in ABOUT:
        if kind == "h": parts.append(f"<h2>{e(rest[0])}</h2>")
        elif kind == "p": parts.append(f"<p>{e(rest[0])}</p>")
        elif kind == "pull": parts.append(f'<p class="pull">{e(rest[0])}</p>')
        elif kind == "img": parts.append(f'<figure>{img(rest[0], rest[1], "(max-width:760px) 92vw, 720px")}<figcaption>{e(rest[1])}</figcaption></figure>')
    body = f'''
<section class="dark" style="padding-top:72px"><div class="wrap ahero">
 <div><span class="tag">About Matt</span><h1>I grew up in Đồng Văn, back when it was still a village</h1>
 <p class="sub">Born in Thanh Hóa, raised in Hà Giang, and still living here — which is the part that matters.</p></div>
 <figure>{img("matt-portrait", "Matt beside a roadside fire between Đồng Văn and Mèo Vạc", lazy=False)}<figcaption>A roadside fire between Đồng Văn and Mèo Vạc</figcaption></figure>
</div></section>
<style>.ahero{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(28px,5vw,80px);align-items:end;padding-block:clamp(40px,6vw,80px)}}
.ahero h1{{margin:14px 0 18px;font-size:clamp(38px,5vw,68px)}}.ahero .sub{{font-size:clamp(17px,1.5vw,20px);color:rgba(255,255,255,.8);max-width:46ch;margin:0}}
.ahero figure{{margin:0}}.ahero img{{width:100%;height:auto;border-radius:6px}}.ahero figcaption{{font:500 17px var(--label);color:rgba(255,255,255,.6);margin-top:10px}}
@media(max-width:800px){{.ahero{{grid-template-columns:1fr}}}}</style>
<section class="band"><div class="wrap"><div class="prose">
  {"".join(parts)}
 <p style="margin-top:30px"><a class="btn dark" href="tours.html">See the four trips</a></p>
</div></div></section>
{next_band()}'''
    page("about.html", "About Matt — A Local Guide From Đồng Văn, Hà Giang", "The story of Matt, born in Thanh Hoa and raised in Dong Van, Ha Giang: markets, a night lost on Ma Pi Leng, and why he rides slowly. Private tours since 2018.", body, solid=True)

# ---------- rental ----------
def rental():
    perks = "".join(f"<div><h3>{e(h)}</h3><p>{e(p)}</p></div>" for h, p in RENTAL["perks"])
    bikes = ""
    for b in RENTAL["bikes"]:
        ph = img(b["img"], b["name"], "(max-width:600px) 92vw, 34vw") if b["img"] else '<div class="nophoto">Photo coming soon</div>'
        price = f'<b>{e(b["price"])}</b><span>/ day</span>' if b["price"] else '<b class="tbc">Price on request</b>'
        bikes += f"""<article class="bike"><div class="ph">{ph}</div><div class="body"><div class="kind">{e(b["kind"])} · {e(b["sub"])}</div><h3>{e(b["name"])}</h3><p>{e(b["fit"])}</p>
<div class="bp">{price}</div><a class="btn wa" href="{wa(f"Hi Matt, I'd like to rent a {b['name']}.")}" target="_blank" rel="noopener">Ask for this bike</a></div></article>"""
    terms = "".join(f"<div><h3>{e(h)}</h3><p>{e(p)}</p></div>" for h, p in RENTAL["terms"])
    needs = "".join(f"<li>{e(n)}</li>" for n in RENTAL["needs"])
    opts = "".join(f"<option>{e(b['name'])} ({e(b['kind'])})</option>" for b in RENTAL["bikes"])
    body = f"""
<section class="phero">{img("bikes-wr", "Yamaha WR155 rental motorbikes", "(max-width:700px) 260vw, 100vw", lazy=False, big=True, mobile="cfmoto-angel-eye")}
 <div class="wrap"><span class="tag">Motorbike rental · Ha Giang City</span><h1>Pick a bike, ride the pass</h1>
 <p class="sub">{e(RENTAL["intro"])}</p>
 <div class="cta"><a class="btn wa" href="#rent">Book a bike</a><a class="btn ghost" href="#bikes">See the bikes</a></div></div></section>
<style>
.perks,.terms{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}}.terms{{grid-template-columns:repeat(3,minmax(0,1fr))}}
.perks div,.terms div{{border-top:2px solid var(--jade);padding-top:16px}}.perks h3,.terms h3{{font-size:22px;margin-bottom:6px}}.perks p,.terms p{{margin:0;color:var(--mute);font-size:15.5px}}
.bikes{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}}
.bike{{background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden;display:flex;flex-direction:column}}
.bike .ph{{aspect-ratio:4/3;background:var(--stone)}}.bike .ph img{{width:100%;height:100%;object-fit:cover}}
.nophoto{{height:100%;display:grid;place-items:center;font:600 18px var(--label);color:var(--mute)}}
.bike .body{{padding:22px;display:flex;flex-direction:column;flex:1}}.bike .kind{{font:600 17px var(--label);color:var(--jade);margin-bottom:6px}}.bike h3{{font-size:28px;margin-bottom:10px}}
.bike p{{margin:0 0 18px;color:var(--mute);font-size:15.5px}}.bp{{margin-top:auto;margin-bottom:14px;display:flex;align-items:baseline;gap:8px}}.bp b{{font:600 40px var(--label)}}.bp b.tbc{{font-size:24px;color:var(--mute)}}.bp span{{font:500 17px var(--label);color:var(--mute)}}
@media(max-width:1100px){{.bikes,.perks,.terms{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}@media(max-width:560px){{.bikes,.perks,.terms{{grid-template-columns:1fr}}}}
.need{{margin:0;padding:0;list-style:none}}.need li{{padding:14px 0;border-top:1px solid var(--line)}}
</style>
<section class="band"><div class="wrap"><div class="perks">{perks}</div></div></section>
<section class="band stone" id="bikes"><div class="wrap">
 <div class="head"><div><span class="tag">The bikes</span><h2>Choose your bike</h2></div><p class="lede">Rental from 180,000₫ a day. Each bike has its own daily rate — ask for the one you want and your dates.</p></div>
 <div class="bikes">{bikes}</div>
</div></section>
<section class="band"><div class="wrap">
 <div class="head"><div><span class="tag">Rental terms</span><h2>Read before you ride</h2></div></div>
 <div class="terms">{terms}</div>
</div></section>
<section class="band stone"><div class="wrap two">
 <div><span class="tag">Before you ride</span><h2 style="margin:12px 0 20px">What you need</h2><ul class="need">{needs}</ul>
 <p style="margin-top:24px;color:var(--mute)">Rather not ride yourself? <a class="textlink" href="tours.html">Go with an easy rider →</a></p></div>
 <div class="dark" style="border-radius:10px">
 <form class="bookform" id="rent" data-wa="Hi Matt, I'd like to rent a motorbike." novalidate>
  <h3>Book a bike</h3><p class="hint">Your request opens in WhatsApp, ready to send.</p>
  <label class="full">Bike<select data-k="Bike">{opts}</select></label>
  <label>Pick-up date<input type="date" data-k="From"></label>
  <label>Number of days<input type="number" min="1" value="3" inputmode="numeric" data-k="Days"></label>
  <label>How many bikes?<input type="number" min="1" value="1" inputmode="numeric" data-k="Bikes"></label>
  <label>Hotel in Ha Giang<input type="text" data-k="Deliver to" placeholder="Hotel name"></label>
  <label class="full">Bike insurance<select data-k="Insurance"><option>Yes, add insurance (200,000–250,000₫ / day)</option><option>No insurance</option></select></label>
  <label class="full">Return the bike in<select data-k="Return in"><option>Ha Giang City</option><option>Hanoi (extra fee)</option><option>Another province (extra fee)</option></select></label>
  <label class="full">Add a local guide?<select data-k="Guide"><option>No, I'll ride on my own</option><option>Yes, send me the guide price</option></select></label>
  <label class="full">Your name<input type="text" autocomplete="name" data-k="Name"></label>
  <div class="send"><a class="btn wa js-send" href="{wa()}" target="_blank" rel="noopener">{WA_SVG}Open WhatsApp with this</a><small>Nothing is stored on this website.</small></div>
 </form></div>
</div></section>"""
    page("motorbike-rental.html", "Motorbike Rental in Ha Giang | Ha Giang With Matt",
         "Motorbike rental in Ha Giang City from 180,000₫ a day: Honda Wave, Yamaha Exciter, Honda XR150, Yamaha WR155 and CFMoto 450MT, delivered free to your hotel.", body,
         schema=[{"@context":"https://schema.org","@type":"Service","serviceType":"Motorbike rental","provider":PROVIDER,"areaServed":"Ha Giang",
                  "offers":{"@type":"Offer","price":"180000","priceCurrency":"VND","url":SITE+"motorbike-rental.html"}}])

# ---------- gallery / reviews / faq / contact ----------
def gallery():
    body = f'''<section class="phero short"><div class="wrap"><span class="tag">Gallery</span><h1>No stock photos, no filters</h1><p class="sub">Every picture here was taken on a trip with Matt.</p></div></section>
<section class="band stone"><div class="wrap">{mosaic(GALLERY + GALLERY_MORE)}</div></section>{next_band()}'''
    page("gallery.html", "Gallery — Ha Giang With Matt", "Real photographs from private tours with Matt: the Nho Que river, Ma Pi Leng, off-road ridges, pine forest treks, Ban Gioc Waterfall and homestay meals in Ha Giang.", body, solid=True)

def reviews():
    body = f'''<section class="phero short"><div class="wrap"><span class="tag">In their words</span><h1>Traveller reviews</h1><p class="sub">Real reviews from real trips. Nothing here is written by me.</p></div></section>
{reviews_block(head=False)}{next_band()}'''
    page("reviews.html", "Traveller Reviews — Ha Giang With Matt", "Real reviews from travellers who rode and trekked Ha Giang with Matt, copied word for word, with links to Google and Facebook. Nothing here is written by Matt.", body, solid=True)

def faq_page():
    faqs = "".join(f'<details{"" if i else " open"}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(FAQ))
    faq_ld = [{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in FAQ]}]
    body = f'''<section class="phero short"><div class="wrap"><span class="tag">Straight answers</span><h1>Frequently asked questions</h1><p class="sub">If the answer you need is not here, message me. I reply myself.</p></div></section>
<section class="band"><div class="wrap" style="max-width:900px">{faqs}</div></section>{next_band()}'''
    page("faq.html", "Ha Giang Loop FAQ — Safety, Licences, Weather & Booking", "Straight answers about the Ha Giang Loop: solo female safety, licences, easy rider vs self-drive, best months, group size, deposit and payment, and the bus from Hanoi.", body, solid=True, schema=faq_ld)

def contact():
    body = f'''<section class="phero short"><div class="wrap"><span class="tag">Contact</span><h1>Before you write to me</h1>
<p class="sub">I am not going to tell you this is the best tour in Vietnam. I do not know that, and neither does anyone who says it.</p></div></section>
<section class="band dark" style="padding-top:20px"><div class="wrap two">
 <div><p class="lede" style="margin-top:0">Here is what I will tell you. I read the weather before I read the itinerary — the landslides here are not a rumour. I do not ride fast to save an hour; I have seen what that hour costs. If the mountain says no, we wait, and I will not be annoyed about it.</p>
 <p class="lede">If that sounds like the kind of trip you want, tell me when you are coming and I will tell you honestly whether it is a good time to come.</p>
 <h3 style="margin:34px 0 12px">Reach me directly</h3>
 <ul class="notes"><li>WhatsApp / Zalo — <a href="{wa()}" target="_blank" rel="noopener">{WA_NUMBER}</a></li><li>Messenger — <a href="https://m.me/bigtsosadbro" target="_blank" rel="noopener">Matthew Lee</a></li><li>Facebook — <a href="https://www.facebook.com/bigtsosadbro/" target="_blank" rel="noopener">Matthew Lee</a></li><li>TikTok — <a href="https://www.tiktok.com/@matthewtour" target="_blank" rel="noopener">@matthewtour</a></li></ul>
 <p style="color:rgba(255,255,255,.6);font-size:15px;margin-top:18px">Based in Đồng Văn, Hà Giang. I answer my own phone — usually within a few hours, slower when I am on a pass.</p></div>
 {plan_form()}
</div></section>'''
    page("contact.html", "Contact Matt — Ha Giang Local Guide", "Plan a private Ha Giang tour with Matt. Send your dates on WhatsApp (+84 983 648 362) or Messenger and get an honest answer on whether it is a good time to come.", body, solid=True)

home(); tours_page(); about(); rental(); gallery(); reviews(); faq_page(); contact()
for t in TOURS: tour(t)
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE if p == 'index.html' else SITE + p}</loc></url>\n" for p in PAGES) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
print("built", sorted(f for f in os.listdir(OUT) if f.endswith(".html")))
