#!/usr/bin/env python3
import re
"""Generates every SVG asset + README.md from data/*.json. No external services needed for assets."""
import json, math, pathlib, textwrap, datetime, random
from xml.sax.saxutils import escape as esc
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
import sys; sys.path.insert(0, str(ROOT / "generator/scripts")); import anim, i18n, i18n_art
from i18n_extra import E as _EX
import i18n_recs, recs, arte, achv
P = json.loads((ROOT / "generator/data/projects.json").read_text())
try: R = json.loads((ROOT / "generator/data/repos.json").read_text())
except FileNotFoundError: R = {"generated": "", "public_repos": [], "languages": {}}
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,'DejaVu Sans Mono',monospace"
SANS = "'Segoe UI',Helvetica,Arial,sans-serif"
C = dict(bg="#070b12", panel="#0c1420", line="#1b2a3d", cyan="#00d4ff", vio="#7c3aed", green="#34d399", amber="#fbbf24", txt="#eaf6ff", mute="#8aa4bd")
STATUS_COLOR = {"PUBLISHED": C["green"], "FINISHED": C["green"], "BUILDING": C["cyan"], "IN TESTING": C["amber"], "OPEN SOURCE": C["vio"], "EXPERIMENT": C["vio"]}
DEFS = f'''<defs>
<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C['cyan']}"/><stop offset="1" stop-color="{C['vio']}"/></linearGradient>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#070b12"/><stop offset=".55" stop-color="#0c1726"/><stop offset="1" stop-color="#070b12"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{C['line']}" stroke-width="1" opacity=".5"/></pattern>
</defs>'''
import json as _json, datetime as _dt
METRICS = _json.loads((ROOT / "generator/data/metrics.json").read_text(encoding="utf-8"))

def svg(w, h, body, label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">{DEFS}{body}</svg>'
import fx as FXL
FX_FULL = ("achievements", "radar", "terminal", "pipeline", "orbit", "journey", "cstats", "mapping", "stats", "standards", "telemetry-n", "gravity-n", "devlog-n", "mapping-n", "standards-n")
FX_LITE = ("assets/sections/", "ticker")
def write(rel, content):
    if "/ar/" in rel and rel.endswith(".svg"): content = re.sub(r' letter-spacing="[^"]*"', '', content)
    base = rel.rsplit("/", 1)[-1]
    if rel.endswith(".svg") and "products/" not in rel:
        if any(base.startswith(k) for k in FX_FULL): content = FXL.glam(content, rel)
        elif any(k in rel for k in FX_LITE): content = FXL.glam(content, rel, full=False, css=False)
    p = ROOT / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content, encoding="utf-8")
def hexpts(cx, cy, r): return " ".join(f"{cx + r*math.cos(math.radians(60*k-30)):.1f},{cy + r*math.sin(math.radians(60*k-30)):.1f}" for k in range(6))
def pill(x, y, t, c, h=30):
    w = int(len(t) * 9.4 + 40)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h//2}" fill="{C["bg"]}" stroke="{c}" stroke-opacity=".65"/>'
            f'<circle cx="{x+16}" cy="{y+h//2}" r="4.5" fill="{c}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>'
            f'<text x="{x+30}" y="{y+h//2+5}" font-family="{MONO}" font-size="13" fill="#cfe6f7">{esc(t)}</text>'), w

# ---------- logo ----------
def logo(animated):
    rot = f'<animateTransform attributeName="transform" type="rotate" from="0 100 100" to="360 100 100" dur="40s" repeatCount="indefinite"/>' if animated else ""
    b = (f'<polygon points="{hexpts(100,100,86)}" fill="#0b1220" stroke="url(#ac)" stroke-width="4"/>'
         f'<polygon points="{hexpts(100,100,72)}" fill="none" stroke="{C["cyan"]}" stroke-opacity=".35" stroke-dasharray="6 8">{rot}</polygon>'
         f'<text x="100" y="118" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="58" fill="{C["txt"]}" letter-spacing="-2">M<tspan fill="{C["cyan"]}">O</tspan></text>'
         f'<text x="100" y="148" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#65d9ff" letter-spacing="3">&lt;/BUILD&gt;</text>')
    return svg(200, 200, b, "MO monogram")

# ---------- hero ----------
LG = 'en'
def Xt(): return i18n_art.X[LG]
HOLA = {
 "en": "👋 Hi, I'm Maximiliano. Got an idea or a project? Let's build it together: apps, desktop software, web platforms and AI. Companies and clients: I'm open to new opportunities in Europe, Asia, the Americas and Oceania.  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
 "es": "👋 Hola, soy Maximiliano. ¿Tienes una idea o un proyecto? ¡La desarrollamos juntos!: apps, software de escritorio, webs e IA. Empresas y clientes: estoy abierto a nuevas oportunidades en Europa, Asia, América y Oceanía.  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
 "de": "👋 Hallo, ich bin Maximiliano. Du hast eine Idee oder ein Projekt? Lass es uns gemeinsam umsetzen: Apps, Desktop-Software, Webplattformen und KI. Unternehmen und Kunden: Ich bin offen für neue Chancen in Europa, Asien, Amerika und Ozeanien.  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
 "it": "👋 Ciao, sono Maximiliano. Hai un'idea o un progetto? Sviluppiamolo insieme: app, software desktop, piattaforme web e IA. Aziende e clienti: sono aperto a nuove opportunità in Europa, Asia, America e Oceania.  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
 "fr": "👋 Salut, je suis Maximiliano. Tu as une idée ou un projet ? Développons-le ensemble : apps, logiciels de bureau, plateformes web et IA. Entreprises et clients : je suis ouvert à de nouvelles opportunités en Europe, Asie, Amériques et Océanie.  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
 "zh": "👋 你好，我是 Maximiliano。你有想法或项目吗？我们一起把它做出来：应用、桌面软件、网站平台和 AI。企业与客户：我正在寻找欧洲、亚洲、美洲和大洋洲的新机会。  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
 "ar": "👋 مرحبًا، أنا ماكسيميليانو. لديك فكرة أو مشروع؟ لنطوّره معًا: تطبيقات وبرامج مكتبية ومنصات ويب وذكاء اصطناعي. للشركات والعملاء: أنا منفتح على فرص جديدة في أوروبا وآسيا والأمريكتين وأوقيانوسيا.  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
 "pt": "👋 Olá, sou o Maximiliano. Tens uma ideia ou um projeto? Vamos desenvolvê-lo juntos: apps, software de secretária, plataformas web e IA. Empresas e clientes: estou aberto a novas oportunidades na Europa, Ásia, Américas e Oceânia.  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
 "pl": "👋 Cześć, jestem Maximiliano. Masz pomysł albo projekt? Zrealizujmy go razem: aplikacje, oprogramowanie desktopowe, platformy webowe i AI. Firmy i klienci: jestem otwarty na nowe możliwości w Europie, Azji, obu Amerykach i Oceanii.  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
 "ru": "👋 Привет, я Максимилиано. Есть идея или проект? Давай создадим его вместе: приложения, десктопные программы, веб-платформы и ИИ. Компаниям и клиентам: я открыт для новых возможностей в Европе, Азии, Америке и Океании.  📲 WhatsApp +34 613 19 12 71 · ✉️ maximilianolmos89@gmail.com",
}


def hero():
    W, H = 1600, 540; random.seed(7); o = []
    cx, cy = 430, 270
    o.append(f'<defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
             f'<radialGradient id="g1" cx="{cx/W:.3f}" cy=".5" r=".45"><stop offset="0" stop-color="{C["cyan"]}" stop-opacity=".30"/><stop offset="1" stop-color="{C["cyan"]}" stop-opacity="0"/></radialGradient>'
             f'<linearGradient id="sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["cyan"]}" stop-opacity="0"/><stop offset="1" stop-color="{C["cyan"]}" stop-opacity=".18"/></linearGradient>'
             f'<linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C["cyan"]}" stop-opacity="0"/><stop offset="1" stop-color="{C["cyan"]}" stop-opacity=".55"/></linearGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/><rect width="{W}" height="{H}" fill="url(#g1)"><animate attributeName="opacity" values=".7;1;.7" dur="5s" repeatCount="indefinite"/></rect>')
    # data rain
    for i in range(16):
        x = 30 + i * 52 + random.randint(-8, 8); n = 9
        ts = "".join(f'<tspan x="{x}" dy="19">{random.choice("01")}</tspan>' for _ in range(n))
        o.append(f'<g opacity="{random.choice([.10,.14,.18,.22])}"><text font-family="{MONO}" font-size="15" fill="{C["cyan"]}">{ts}<animateTransform attributeName="transform" type="translate" from="0 -200" to="0 {H}" dur="{7+i%5*2}s" begin="-{i*1.3:.1f}s" repeatCount="indefinite"/></text></g>')
    # background network (right side, faint)
    pts = [(random.randint(820, 1580), random.randint(30, 510)) for _ in range(30)]
    k = 0
    for i, (x, y) in enumerate(pts):
        for (x2, y2) in pts[i+1:]:
            if (x-x2)**2 + (y-y2)**2 < 160**2:
                o.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{C["cyan"]}" stroke-opacity=".12"/>')
                if k < 18: o.append(f'<circle r="2.4" fill="#7cecff"><animateMotion path="M{x} {y} L{x2} {y2}" dur="{2+k%4}s" begin="{k*.4:.1f}s" repeatCount="indefinite"/></circle>'); k += 1
    for i, (x, y) in enumerate(pts):
        o.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{C["cyan"]}"><animate attributeName="opacity" values=".2;1;.2" dur="{3+i%4}s" begin="{i*.3:.1f}s" repeatCount="indefinite"/></circle>')
    # scan line
    o.append(f'<rect x="0" y="-70" width="{W}" height="70" fill="url(#sc)"><animate attributeName="y" from="-70" to="{H}" dur="6s" repeatCount="indefinite"/></rect>')
    # central tech core
    def rot(r, dur, rev=False): return f'<animateTransform attributeName="transform" type="rotate" from="{360 if rev else 0} {cx} {cy}" to="{0 if rev else 360} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/>'
    o.append(f'<circle cx="{cx}" cy="{cy}" r="215" fill="none" stroke="{C["line"]}" stroke-width="2"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="200" fill="none" stroke="{C["cyan"]}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="3 14">{rot(200, 60)}</circle>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="160" fill="none" stroke="url(#ac)" stroke-width="3" stroke-dasharray="90 40 20 40">{rot(160, 14, True)}</circle>')
    o.append(f'<polygon points="{hexpts(cx,cy,125)}" fill="none" stroke="{C["cyan"]}" stroke-opacity=".6" stroke-width="2" stroke-dasharray="10 10">{rot(125, 26)}</polygon>')
    o.append(f'<polygon points="{hexpts(cx,cy,92)}" fill="#0b1220" stroke="url(#ac)" stroke-width="4" filter="url(#glow)"><animate attributeName="stroke-opacity" values="1;.55;1" dur="2.4s" repeatCount="indefinite"/></polygon>')
    o.append(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-family="{MONO}" font-weight="800" font-size="50" fill="{C["cyan"]}" filter="url(#glow)">&lt;/&gt;</text>')
    # radar sweep
    o.append(f'<g>{rot(0, 5)}<path d="M{cx} {cy} L{cx+200} {cy-34} A203 203 0 0 1 {cx+200} {cy+34} Z" fill="url(#sw)"/></g>')
    # orbiting nodes
    for j, (r, d, rev, col) in enumerate([(200, 18, False, "#7cecff"), (160, 11, True, C["green"]), (125, 8, False, "#a78bfa"), (200, 25, True, C["amber"]), (160, 15, False, "#7cecff")]):
        a = j * 72
        o.append(f'<g transform="rotate({a} {cx} {cy})"><g>{rot(r, d, rev)}<circle cx="{cx+r}" cy="{cy}" r="6" fill="{col}" filter="url(#glow)"/><circle cx="{cx+r}" cy="{cy}" r="12" fill="none" stroke="{col}" stroke-opacity=".5"><animate attributeName="r" values="7;16;7" dur="2.2s" begin="{j*.4}s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".7;0;.7" dur="2.2s" begin="{j*.4}s" repeatCount="indefinite"/></circle></g></g>')
    # labels around the core
    for t, a in [("iOS", -90), ("ANDROID", -18), ("macOS", 54), ("WINDOWS", 126), ("AI", 198)]:
        import math as _m
        lx = cx + 232 * _m.cos(_m.radians(a)); ly = cy + 232 * _m.sin(_m.radians(a)) + 4
        o.append(f'<text x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#65d9ff" letter-spacing="2">{t}<animate attributeName="opacity" values=".4;1;.4" dur="3.5s" begin="{a%7}s" repeatCount="indefinite"/></text>')
    # text block (right)
    x0 = 900
    # saludo que va pasando (marquesina) + usuario de GitHub
    hola = HOLA.get(LG, HOLA["en"]); cw = 680
    o.append(f'<text x="{x0}" y="56" font-family="{MONO}" font-size="17" fill="{C["green"]}">@{P["owner"].lower()}<tspan fill="{C["cyan"]}"> ▍<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text>')
    o.append(f'<clipPath id="mq"><rect x="{x0}" y="70" width="{cw}" height="42"/></clipPath><rect x="{x0}" y="70" width="{cw}" height="42" rx="8" fill="#0b1726" stroke="{C["cyan"]}" stroke-opacity=".35"/>')
    tw = int(len(hola) * 13.2) + 120
    o.append(f'<g clip-path="url(#mq)"><g><animateTransform attributeName="transform" type="translate" from="{cw} 0" to="{-tw} 0" dur="{max(18, len(hola) // 7)}s" repeatCount="indefinite"/>'
             f'<text x="{x0}" y="98" font-family="{SANS}" font-weight="700" font-size="22" fill="{C["txt"]}">{esc(hola)}</text></g></g>')
    o.append(f'<text x="{x0}" y="190" font-family="{SANS}" font-weight="800" font-size="86" fill="{C["txt"]}" letter-spacing="-1" filter="url(#glow)">MAXIMILIANO</text>')
    o.append(f'<text x="{x0}" y="278" font-family="{SANS}" font-weight="800" font-size="86" fill="url(#ac)" letter-spacing="-1">OLMOS</text>')
    o.append(f'<text x="{x0}" y="366" font-family="{SANS}" font-weight="800" font-size="86" fill="url(#ac)" letter-spacing="-1">SÁNCHEZ</text>')
    o.append(f'<rect x="{x0}" y="384" width="120" height="4" fill="{C["cyan"]}"><animate attributeName="width" values="40;420;40" dur="4s" repeatCount="indefinite"/></rect>')
    o.append(f'<text x="{x0+2}" y="424" font-family="{MONO}" font-size="{min(20, (600/len(Xt()["sub"]) - 3) / 0.62):.1f}" fill="#9fb6cc" letter-spacing="3" textLength="{min(len(Xt()["sub"]) * (0.62 * 20 + 3), 600):.0f}" lengthAdjust="spacingAndGlyphs">{esc(Xt()["sub"])}</text>')
    lines = Xt()["tags"]
    for i, t in enumerate(lines):
        op = "1" if i == 0 else "0"
        o.append(f'<text x="{x0+2}" y="458" font-family="{MONO}" font-size="22" fill="{C["cyan"]}" opacity="{op}">&gt; {esc(t)}<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{i/3:.3f};{i/3+.03:.3f};{i/3+.30:.3f};{i/3+.33:.3f};1" dur="9s" repeatCount="indefinite"/></text>')
    x = x0 + 2
    for t, c in zip(Xt()["pills"], [C["cyan"], C["green"], "#a78bfa"]):
        s, w = pill(x, 482, t, c, 34); o.append(s); x += w + 14
    o.append(f'<rect width="{W}" height="6" fill="url(#ac)"/><rect y="{H-3}" width="{W}" height="3" fill="url(#ac)" opacity=".6"/>')
    o.append(f'<rect y="{H-3}" width="260" height="3" fill="#fff" opacity=".9"><animate attributeName="x" from="-260" to="{W}" dur="3.5s" repeatCount="indefinite"/></rect>')
    return svg(W, H, "".join(o), "Maximiliano Olmos Sánchez — Software Developer, Product Builder")

# ---------- section headers ----------
def section(num, title, right):
    W, H = 900, 64
    b = (f'<rect width="{W}" height="{H}" rx="10" fill="{C["bg"]}"/><rect x="14" y="22" width="14" height="14" fill="{C["cyan"]}"/>'
         f'<text x="44" y="38" font-family="{MONO}" font-size="18" fill="{C["cyan"]}" letter-spacing="2">{num}</text>'
         f'<text x="88" y="38" font-family="{SANS}" font-weight="800" font-size="28" fill="{C["txt"]}" letter-spacing="1">{esc(title)}</text>'
         f'<text x="{W-16}" y="38" text-anchor="end" font-family="{MONO}" font-size="12" fill="{C["mute"]}" letter-spacing="1">{esc(right)}</text>'
         f'<line x1="14" y1="54" x2="{W-14}" y2="54" stroke="{C["line"]}" stroke-width="2"/><rect x="14" y="52" width="220" height="4" fill="url(#ac)"/><rect x="14" y="51" width="90" height="6" rx="3" fill="#7cecff" opacity=".95"><animate attributeName="x" from="14" to="{W-104}" dur="4s" repeatCount="indefinite"/></rect><rect x="14" y="22" width="14" height="14" fill="#00d4ff"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></rect>')
    return svg(W, H, b, f"{num} {title}")

# ---------- project cards ----------
def card(p):
    W, H = 600, 270; col = STATUS_COLOR.get(p["status"], C["cyan"])
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/><rect width="{W}" height="{H}" rx="14" fill="url(#grid)" opacity=".6"/>',
         f'<rect x="0" y="0" width="7" height="{H}" rx="3" fill="{col}"/>']
    import base64
    ic = ROOT / f"assets/icons/{p['id']}.png"
    if ic.exists():
        uri = "data:image/png;base64," + base64.b64encode(ic.read_bytes()).decode()
        o.append(f'<clipPath id="ic"><rect x="26" y="28" width="70" height="70" rx="16"/></clipPath><image href="{uri}" x="26" y="28" width="70" height="70" clip-path="url(#ic)"/><rect x="26" y="28" width="70" height="70" rx="16" fill="none" stroke="{col}" stroke-opacity=".8" stroke-width="2"/>')
    else:
        o.append(f'<polygon points="{hexpts(60,62,32)}" fill="#0b1220" stroke="{col}" stroke-width="3"/><text x="60" y="71" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="24" fill="{C["txt"]}">{esc(p["name"][0])}</text>')
    nm = p["name"]; fs = 30 if len(nm) <= 16 else 21
    o.append(f'<text x="116" y="62" font-family="{SANS}" font-weight="800" font-size="{fs}" fill="{C["txt"]}">{esc(nm)}</text>')
    o.append(f'<text x="116" y="86" font-family="{MONO}" font-size="12" fill="{C["mute"]}" letter-spacing="2">{esc(i18n.CAT.get(p["category"],{}).get(LG,p["category"]))}</text>')
    _st = i18n.ST.get(p["status"],{}).get(LG,p["status"]); s, w = pill(W - 24 - int(len(_st)*9.4+40), 22, _st, col, 26); o.append(s)
    for i, line in enumerate(textwrap.wrap(p["tagline"], 56)[:4]):
        o.append(f'<text x="32" y="{132+i*24}" font-family="{SANS}" font-size="16" fill="#c6d6e6">{esc(line)}</text>')
    x = 32
    for t in p["tech"]:
        w = int(len(t) * 8.2 + 22)
        o.append(f'<rect x="{x}" y="{H-62}" width="{w}" height="26" rx="6" fill="#0b1220" stroke="{C["line"]}"/><text x="{x+w/2}" y="{H-44}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#9fd8ee">{esc(t)}</text>')
        x += w + 8
    o.append(f'<text x="32" y="{H-18}" font-family="{MONO}" font-size="12" fill="{C["mute"]}">{esc(p["access"])}</text>')
    o.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="70 1700" pathLength="1770"><animate attributeName="stroke-dashoffset" from="0" to="-1770" dur="{5+len(p["id"])%4}s" repeatCount="indefinite"/></rect>')
    o.append(f'<rect x="8" y="-40" width="{W-16}" height="40" fill="{col}" opacity=".07"><animate attributeName="y" from="-40" to="{H}" dur="5s" repeatCount="indefinite"/></rect>')
    return svg(W, H, "".join(o), f'{p["name"]} — {p["status"]}')

# ---------- radar ----------
def radar():
    W, H = 1200, 640; cx, cy = 368, 322; DUR = 10
    X_ = Xt()
    rings = [(k, X_["rings"][i], r, c) for i, (k, r, c) in enumerate([("building", 82, C["cyan"]), ("published", 150, C["green"]), ("open", 218, C["vio"]), ("next", 282, C["mute"])])]
    items = {k: [] for k, *_ in rings}
    for p in P["projects"]: items[p["ring"]].append(p["name"].split(" ·")[0])
    for p in P["radar_extra"]: items[p["ring"]].append(p["name"])
    total = sum(len(v) for v in items.values()) or 1
    o = [f'<defs><clipPath id="rc"><rect width="{W}" height="{H}" rx="14"/></clipPath><filter id="rg" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
         f'<radialGradient id="rbg" cx="{cx/W:.3f}" cy="{cy/H:.3f}" r=".5"><stop offset="0" stop-color="#0d2236"/><stop offset="1" stop-color="{C["panel"]}"/></radialGradient>'
         f'<linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C["cyan"]}" stop-opacity="0"/><stop offset="1" stop-color="{C["cyan"]}" stop-opacity=".45"/></linearGradient></defs><g clip-path="url(#rc)">',
         f'<rect width="{W}" height="{H}" fill="url(#rbg)"/><rect width="{W}" height="{H}" fill="url(#grid)" opacity=".5"/>']
    # outer tick ring (rotating slowly)
    R0 = 305
    ticks = "".join(f'<line x1="{cx+R0*math.cos(math.radians(a)):.1f}" y1="{cy+R0*math.sin(math.radians(a)):.1f}" x2="{cx+(R0+(12 if a%30==0 else 6))*math.cos(math.radians(a)):.1f}" y2="{cy+(R0+(12 if a%30==0 else 6))*math.sin(math.radians(a)):.1f}" stroke="{C["cyan"]}" stroke-opacity="{.8 if a%30==0 else .35}"/>' for a in range(0, 360, 5))
    o.append(f'<g>{ticks}<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="-360 {cx} {cy}" dur="90s" repeatCount="indefinite"/></g>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="none" stroke="{C["cyan"]}" stroke-opacity=".25"/>')
    for k, lab, r, c in rings:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" fill-opacity=".035" stroke="{c}" stroke-opacity=".55" stroke-dasharray="2 7"/>')
    o.append(f'<line x1="{cx-R0}" y1="{cy}" x2="{cx+R0}" y2="{cy}" stroke="{C["line"]}"/><line x1="{cx}" y1="{cy-R0}" x2="{cx}" y2="{cy+R0}" stroke="{C["line"]}"/>')
    for d in (45, 135):
        a = math.radians(d); o.append(f'<line x1="{cx-R0*math.cos(a):.1f}" y1="{cy-R0*math.sin(a):.1f}" x2="{cx+R0*math.cos(a):.1f}" y2="{cy+R0*math.sin(a):.1f}" stroke="{C["line"]}" stroke-opacity=".5" stroke-dasharray="2 8"/>')
    # sweep (wedge + leading beam)
    sw = 290; a2 = math.radians(-50)
    o.append(f'<g><path d="M{cx} {cy} L{cx+sw} {cy} A{sw} {sw} 0 0 0 {cx+sw*math.cos(a2):.1f} {cy+sw*math.sin(a2):.1f} Z" fill="url(#sw)"/><line x1="{cx}" y1="{cy}" x2="{cx+sw}" y2="{cy}" stroke="#7cecff" stroke-width="2" filter="url(#rg)"/><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{DUR}s" repeatCount="indefinite"/></g>')
    ang0 = {"building": -100, "published": -72, "open": -35, "next": -20}
    blips = []
    for k, lab, r, c in rings:
        n = len(items[k])
        for i, name in enumerate(items[k]):
            deg = ang0[k] + i * (360 / max(n, 1)); a = math.radians(deg)
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            t = ((deg % 360) / 360) * DUR
            o.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{c}" stroke-opacity=".10"/>')
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="none" stroke="{c}" stroke-width="2" opacity="0"><animate attributeName="r" values="7;26" dur="{DUR}s" begin="{t:.2f}s" repeatCount="indefinite" keyTimes="0;1" calcMode="linear"/><animate attributeName="opacity" values="0.9;0;0" keyTimes="0;.18;1" dur="{DUR}s" begin="{t:.2f}s" repeatCount="indefinite"/></circle>')
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{c}" filter="url(#rg)"><animate attributeName="opacity" values="1;.55;1" dur="{2+i%3}s" repeatCount="indefinite"/></circle><circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="#fff"/>')
            w = int(len(name) * 6.9 + 16); right = math.cos(a) >= -0.05
            bx = x + 13 if right else x - 13 - w
            blips.append(f'<g><rect x="{bx:.1f}" y="{y-10:.1f}" width="{w}" height="20" rx="6" fill="#07111d" fill-opacity=".92" stroke="{c}" stroke-opacity=".55"/><text x="{bx+w/2:.1f}" y="{y+4:.1f}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="#e6f6ff">{esc(name)}</text></g>')
    o += blips
    o.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{C["cyan"]}" filter="url(#rg)"/><circle cx="{cx}" cy="{cy}" r="16" fill="none" stroke="{C["cyan"]}" stroke-opacity=".6"><animate attributeName="r" values="9;30;9" dur="3s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0;.7" dur="3s" repeatCount="indefinite"/></circle>')
    # HUD brackets
    for bx, by, sx_, sy_ in ((14, 14, 1, 1), (W-14, 14, -1, 1), (14, H-14, 1, -1), (W-14, H-14, -1, -1)):
        o.append(f'<path d="M{bx} {by+sy_*26} L{bx} {by} L{bx+sx_*26} {by}" fill="none" stroke="{C["cyan"]}" stroke-width="2.5" opacity=".8"/>')
    # right dashboard
    lx = 735
    o.append(f'<line x1="{lx-34}" y1="40" x2="{lx-34}" y2="{H-40}" stroke="{C["line"]}"/>')
    o.append(f'<text x="{lx}" y="62" font-family="{MONO}" font-size="15" fill="{C["cyan"]}" letter-spacing="4">{esc(X_["r_title"])}</text><circle cx="{W-52}" cy="57" r="5" fill="{C["green"]}" filter="url(#rg)"><animate attributeName="opacity" values="1;.2;1" dur="1.4s" repeatCount="indefinite"/></circle><text x="{W-62}" y="62" text-anchor="end" font-family="{MONO}" font-size="11" fill="{C["green"]}" letter-spacing="3">LIVE</text>')
    o.append(f'<text x="{lx}" y="118" font-family="{SANS}" font-weight="800" font-size="54" fill="{C["txt"]}">{total}</text><text x="{lx+92}" y="118" font-family="{MONO}" font-size="12" fill="{C["mute"]}" letter-spacing="3">{esc(X_["items"]).upper()}</text>')
    bw = 380
    for i, (k, lab, r, c) in enumerate(rings):
        y = 168 + i * 88; n = len(items[k]); pct = round(100 * n / total)
        o.append(f'<rect x="{lx}" y="{y-24}" width="{bw+40}" height="72" rx="12" fill="#0b1220" stroke="{c}" stroke-opacity=".45"/><rect x="{lx}" y="{y-24}" width="5" height="72" rx="2" fill="{c}"/>')
        o.append(f'<circle cx="{lx+26}" cy="{y}" r="7" fill="{c}" filter="url(#rg)"/><text x="{lx+44}" y="{y+5}" font-family="{SANS}" font-weight="800" font-size="17" fill="{C["txt"]}">{esc(lab)}</text>')
        o.append(f'<text x="{lx+bw+22}" y="{y+5}" text-anchor="end" font-family="{MONO}" font-weight="700" font-size="16" fill="{c}">{n} · {pct}%</text>')
        o.append(f'<rect x="{lx+26}" y="{y+20}" width="{bw-10}" height="8" rx="4" fill="{C["line"]}"/><rect x="{lx+26}" y="{y+20}" width="0" height="8" rx="4" fill="{c}" filter="url(#rg)"><animate attributeName="width" from="0" to="{(bw-10)*n/total:.0f}" dur="1.4s" begin="{i*.2:.1f}s" fill="freeze"/></rect>')
    o.append(f'<text x="{lx}" y="{H-54}" font-family="{MONO}" font-size="11.5" fill="{C["mute"]}">{esc(X_["r_s1"])}</text><text x="{lx}" y="{H-36}" font-family="{MONO}" font-size="11.5" fill="{C["mute"]}">{esc(X_["r_s2"])}</text>')
    o.append(f'<rect y="{H-5}" width="{W}" height="5" fill="url(#ac)" opacity=".55"/><rect y="{H-5}" width="260" height="5" fill="#fff" opacity=".85"><animate attributeName="x" from="-260" to="{W}" dur="4s" repeatCount="indefinite"/></rect></g><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="{C["line"]}" stroke-width="2"/>')
    return svg(W, H, "".join(o), "Project radar")

# ---------- terminal ----------
def terminal():
    pub = sum(1 for p in P["projects"] if p["ring"] == "published"); bld = sum(1 for p in P["projects"] if p["ring"] == "building") + sum(1 for p in P["radar_extra"] if p["ring"] == "building")
    npub = len(R["public_repos"]); upd = R.get("generated", "n/a")
    lines = [(C["green"], f"{P['owner'].lower()}@lab:~$ system.status"), (C["txt"], f"[OK]     {Xt()['t_pub']}: {pub}"),
             (C["txt"], f"[ACTIVE] {Xt()['t_dev']}: {bld}"), (C["txt"], f"[OK]     {Xt()['t_repos']}: {npub}"),
             (C["txt"], f"[OK]     {Xt()['t_plat']}: {Xt()['t_plat_v']}"),
             (C["mute"], f"# {Xt()['t_data']} {upd}"), (C["green"], f"{P['owner'].lower()}@lab:~$ ")]
    W, H = 1000, 64 + len(lines) * 30 + 24
    o = [f'<rect width="{W}" height="{H}" rx="12" fill="#05080e" stroke="{C["line"]}" stroke-width="2"/><rect width="{W}" height="38" rx="12" fill="#0c1420"/><rect y="26" width="{W}" height="12" fill="#0c1420"/>',
         '<circle cx="24" cy="19" r="6" fill="#ff5f56"/><circle cx="46" cy="19" r="6" fill="#ffbd2e"/><circle cx="68" cy="19" r="6" fill="#27c93f"/>',
         f'<text x="{W/2}" y="24" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{C["mute"]}">{esc(Xt()["t_title"])}</text>']
    for i, (c, t) in enumerate(lines):
        y = 74 + i * 30
        o.append(f'<text x="24" y="{y}" font-family="{MONO}" font-size="15" fill="{c}" xml:space="preserve">{esc(t)}<animate attributeName="opacity" from="0" to="1" begin="{i*.7:.1f}s" dur=".3s" fill="freeze"/></text>')
    o.append(f'<rect x="{24+len(lines[-1][1])*9}" y="{74+(len(lines)-1)*30-15}" width="9" height="18" fill="{C["cyan"]}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    return svg(W, H, "".join(o), "System status terminal")

# ---------- stats (from real API data) ----------
def stats():
    W, H = 1000, 250; repos = R["public_repos"]; langs = R["languages"]; tot = sum(langs.values()) or 1
    rel = sum(1 for r in repos if r["release"])
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/>']
    kp = list(zip(Xt()["s_keys"], [len(repos), rel, len(langs), len(P["projects"])]))
    for i, (k, v) in enumerate(kp):
        x = 40 + i * 235
        o.append(f'<text x="{x}" y="70" font-family="{SANS}" font-weight="800" font-size="44" fill="{C["cyan"]}">{v}</text><text x="{x}" y="96" font-family="{MONO}" font-size="12" fill="{C["mute"]}" letter-spacing="2">{k}</text>')
    x = 40; cols = [C["cyan"], C["green"], C["vio"], C["amber"], "#fb7185", "#60a5fa"]
    top = list(langs.items())[:6]
    for i, (k, v) in enumerate(top):
        w = max(6, (W - 80) * v / tot)
        o.append(f'<rect x="{x:.1f}" y="130" width="{w:.1f}" height="14" fill="{cols[i%6]}" rx="3"/>'); x += w
    for i, (k, v) in enumerate(top):
        o.append(f'<circle cx="{46+(i%3)*300}" cy="{176+(i//3)*28}" r="6" fill="{cols[i%6]}"/><text x="{60+(i%3)*300}" y="{181+(i//3)*28}" font-family="{MONO}" font-size="13" fill="#cfe6f7">{esc(k)} {100*v/tot:.1f}%</text>')
    o.append(f'<text x="40" y="{H-14}" font-family="{MONO}" font-size="11" fill="{C["mute"]}">{esc(Xt()["s_note"])} {esc(R.get("generated",""))}</text>')
    return svg(W, H, "".join(o), "Verified GitHub metrics")

def footer(lg="en"):
    W, H = 1600, 120; ft = i18n.FT[lg]
    b = (f'<defs><linearGradient id="acf" gradientUnits="userSpaceOnUse" x1="300" y1="0" x2="{W-300}" y2="0"><stop offset="0" stop-color="#00d4ff"/><stop offset="1" stop-color="#a78bfa"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/><rect width="{W}" height="4" fill="url(#ac)"/><rect y="0" width="260" height="4" fill="#7cecff"><animate attributeName="x" from="-260" to="{W}" dur="5s" repeatCount="indefinite"/></rect>'
         f'<text x="{W/2}" y="62" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="30" fill="url(#acf)" letter-spacing="6">{esc(ft[0])}</text>'
         f'<text x="{W/2}" y="92" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{C["mute"]}" letter-spacing="3">MAXIMILIANO OLMOS SÁNCHEZ — {esc(ft[1])}</text>')
    return svg(W, H, b, "footer")

def repo_table():
    if not R["public_repos"]: return "_Repository data is generated by GitHub Actions._"
    rows = []
    for r in R["public_repos"]:
        rel = f" · [`{r['release']['tag'][:30]}`]({r['release']['url']})" if r["release"] else ""
        d = (r["description"] or "").strip(); d = "" if d == r["name"] else d
        rows.append(f"- [`{r['name']}`]({r['url']}) " + (f"— {d} " if d else "") + f"<sub>{r['language'] or '—'}{rel} · {r['pushed_at'][:10]}</sub>")
    return "\n".join(rows)


def career(lg):
    import textwrap as tw, base64, io
    title, roles, lines = i18n.CAREER[lg]
    W, H = 1200, 476
    def wr(t, n):
        if " " not in t.strip() and any("一" <= c <= "鿿" for c in t): return [t[i:i+n//2] for i in range(0, len(t), n//2)]
        return tw.wrap(t, n)
    def thumb(name, w=420):
        f = ROOT / "assets/screenshots" / name
        if not f.exists(): return None
        try:
            from PIL import Image
            im = Image.open(f).convert("RGB"); im.thumbnail((w, 700)); b = io.BytesIO(); im.save(b, "JPEG", quality=72); data = b.getvalue()
        except Exception: data = f.read_bytes()
        return "data:image/jpeg;base64," + base64.b64encode(data).decode()
    cards = [("SR TECHNICS · ZÜRICH", ["PT", "MT", "VT"], C["cyan"], thumb("sr-1-t.jpg"), "YMid"),
             ("PLD SPACE", ["RT", "NDT"], "#a78bfa", thumb("pld-1-t.jpg"), "YMid"),
             ("BUREAU VERITAS", ["ISO 9001", "QA"], C["green"], None, ""),
             ({"en": "NOW", "es": "AHORA", "de": "HEUTE", "it": "OGGI", "fr": "AUJOURD'HUI", "zh": "现在", "ar": "الآن", **{_k: _v["B_NOW"] for _k, _v in _EX.items()}}[lg], ["iOS", "macOS", "AI"], C["amber"], None, "")]
    o = [f'<defs><clipPath id="pc"><rect width="{W}" height="{H}" rx="14"/></clipPath><filter id="cg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
         f'<linearGradient id="ov" x1="0" y1="0" x2="0" y2="1"><stop offset=".35" stop-color="#0b1220" stop-opacity="0"/><stop offset="1" stop-color="#0b1220" stop-opacity=".95"/></linearGradient>'
         f'<linearGradient id="scn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#7cecff" stop-opacity=".35"/></linearGradient></defs><g clip-path="url(#pc)">',
         f'<rect width="{W}" height="{H}" fill="{C["panel"]}"/><rect width="{W}" height="{H}" fill="url(#grid)" opacity=".55"/>']
    # data rain background
    import random as _r; _r.seed(5)
    for i in range(12):
        x = 40 + i * 98 + _r.randint(-12, 12); ts = "".join(f'<tspan x="{x}" dy="17">{_r.choice("01")}</tspan>' for _ in range(8))
        o.append(f'<g opacity=".07"><text font-family="{MONO}" font-size="13" fill="{C["cyan"]}">{ts}<animateTransform attributeName="transform" type="translate" from="0 -150" to="0 {H}" dur="{10+i%4*3}s" begin="-{i*1.6:.1f}s" repeatCount="indefinite"/></text></g>')
    o.append(f'<text x="30" y="38" font-family="{MONO}" font-size="16" fill="{C["cyan"]}" letter-spacing="4">{esc(title)}</text><rect x="30" y="50" width="160" height="3" fill="url(#ac)"><animate attributeName="width" values="60;460;60" dur="5s" repeatCount="indefinite"/></rect>')
    cw, gap = 262, 40
    # rail
    o.append(f'<line x1="30" y1="78" x2="{W-30}" y2="78" stroke="{C["line"]}" stroke-width="2"/><circle r="5" cy="78" fill="#7cecff" filter="url(#cg)"><animate attributeName="cx" from="30" to="{W-30}" dur="6s" repeatCount="indefinite"/></circle>')
    for i, ((org, chips, col, img, pos), role, line) in enumerate(zip(cards, roles, lines)):
        x = 30 + i * (cw + gap); y = 98; ch = 360
        o.append(f'<circle cx="{x+cw/2}" cy="78" r="6" fill="{C["panel"]}" stroke="{col}" stroke-width="2.5"/><text x="{x+cw/2}" y="66" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{col}" letter-spacing="2">0{i+1}</text>')
        o.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="#0b1220" stroke="{col}" stroke-opacity="{".95" if i == 3 else ".6"}" stroke-width="2"{" stroke-dasharray=" + chr(34) + "10 6" + chr(34) if i == 3 else ""}>' + ('<animate attributeName="stroke-dashoffset" from="0" to="-32" dur="1.6s" repeatCount="indefinite"/>' if i == 3 else "") + '</rect>')
        # visual area
        vx, vy, vw, vh = x + 12, y + 12, cw - 24, 128
        o.append(f'<clipPath id="v{i}"><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="10"/></clipPath>')
        if img:
            o.append(f'<g clip-path="url(#v{i})"><image href="{img}" x="{vx}" y="{vy-20}" width="{vw}" height="{vh+60}" preserveAspectRatio="xMid{pos} slice"/><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="url(#ov)"/><rect x="{vx}" y="{vy-40}" width="{vw}" height="40" fill="url(#scn)"><animate attributeName="y" from="{vy-40}" to="{vy+vh}" dur="{3+i}s" repeatCount="indefinite"/></rect></g>')
        else:
            o.append(f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="10" fill="{col}" fill-opacity=".06"/>')
            cx0, cy0 = vx + vw / 2, vy + vh / 2
            if i == 2:  # audit checklist
                for k in range(3):
                    yy = vy + 24 + k * 32
                    o.append(f'<rect x="{vx+28}" y="{yy}" width="{vw-56}" height="22" rx="6" fill="#0b1220" stroke="{col}" stroke-opacity=".5"/><rect x="{vx+36}" y="{yy+6}" width="{[110,140,90][k]}" height="10" rx="3" fill="{col}" fill-opacity=".35"/>'
                             f'<path d="M{vx+vw-58} {yy+11} l5 5 l10 -11" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round" stroke-dasharray="30" stroke-dashoffset="30"><animate attributeName="stroke-dashoffset" values="30;0;0;30" keyTimes="0;.2;.8;1" dur="4s" begin="{k*.7}s" repeatCount="indefinite"/></path>')
            else:  # code core
                for r_, d_ in [(52, 18), (36, -12)]:
                    o.append(f'<circle cx="{cx0}" cy="{cy0}" r="{r_}" fill="none" stroke="{col}" stroke-opacity=".6" stroke-dasharray="4 8"><animateTransform attributeName="transform" type="rotate" from="0 {cx0} {cy0}" to="{360 if d_>0 else -360} {cx0} {cy0}" dur="{abs(d_)}s" repeatCount="indefinite"/></circle>')
                o.append(f'<polygon points="{hexpts(cx0,cy0,30)}" fill="#0b1220" stroke="{col}" stroke-width="3" filter="url(#cg)"/><text x="{cx0}" y="{cy0+7}" text-anchor="middle" font-family="{MONO}" font-weight="800" font-size="20" fill="{col}">&lt;/&gt;</text><g><animateTransform attributeName="transform" type="rotate" from="0 {cx0} {cy0}" to="360 {cx0} {cy0}" dur="6s" repeatCount="indefinite"/><circle cx="{cx0+52}" cy="{cy0}" r="5" fill="#7cecff" filter="url(#cg)"/></g>')
        o.append(f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="10" fill="none" stroke="{col}" stroke-opacity=".5"/>')
        o.append(f'<text x="{x+18}" y="{y+166}" font-family="{MONO}" font-size="12" fill="{col}" letter-spacing="2.5">{esc(org)}</text>')
        for k, ln in enumerate(wr(role, 20)[:3]): o.append(f'<text x="{x+18}" y="{y+192+k*25}" font-family="{SANS}" font-weight="800" font-size="20" fill="{C["txt"]}">{esc(ln)}</text>')
        cx_ = x + 18
        for chp in chips:
            w = int(len(chp) * 9.5 + 24)
            o.append(f'<rect x="{cx_}" y="{y+266}" width="{w}" height="26" rx="13" fill="{col}" fill-opacity=".14" stroke="{col}"><animate attributeName="fill-opacity" values=".1;.34;.1" dur="{2.4+i*.3:.1f}s" begin="{(cx_ % 5) * .2:.1f}s" repeatCount="indefinite"/></rect><text x="{cx_+w/2}" y="{y+284}" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="700" fill="#e6f6ff">{esc(chp)}</text>')
            cx_ += w + 8
        for k, ln in enumerate(wr(line, 29)[:3]): o.append(f'<text x="{x+18}" y="{y+316+k*18}" font-family="{SANS}" font-size="13.5" fill="#a9bfd4">{esc(ln)}</text>')
        if i < 3:
            ax = x + cw + 5
            o.append(f'<line x1="{ax}" y1="{y+170}" x2="{ax+gap-10}" y2="{y+170}" stroke="{C["line"]}" stroke-width="3"/><path d="M{ax+gap-20} {y+162} l10 8 l-10 8" fill="none" stroke="{C["cyan"]}" stroke-width="3"><animate attributeName="opacity" values=".2;1;.2" dur="1.4s" begin="{i*.4}s" repeatCount="indefinite"/></path><circle r="3.5" fill="#7cecff" filter="url(#cg)"><animateMotion path="M{ax} {y+170} L{ax+gap-10} {y+170}" dur="1.4s" begin="{i*.4}s" repeatCount="indefinite"/></circle>')
    o.append(f'<rect y="{H-5}" width="{W}" height="5" fill="url(#ac)" opacity=".55"/><rect y="{H-5}" width="260" height="5" fill="#fff" opacity=".85"><animate attributeName="x" from="-260" to="{W}" dur="4s" repeatCount="indefinite"/></rect></g>')
    o.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="{C["line"]}" stroke-width="2"/>')
    return svg(W, H, "".join(o), title)


def journey(lg):
    title, nt, st, roles, places, sw1, sw2, miura, srx = i18n.J[lg]; st = i18n.IND[lg]
    W, H = 1200, 450
    X = lambda y: 70 + (y - 2007) / 19.95 * 1060
    _cj = _json.loads((ROOT / "generator/data/career.json").read_text(encoding="utf-8"))
    _extra = {"miura": miura, "sr": srx}
    segs = [(s["name"], s["start"], s["end"], places[s["place"]], s["methods"], roles[s["role"]], C.get(s["color"], s["color"]), s["row"], _extra.get(s.get("extra"))) for s in _cj["stages"]]
    o = [f'<defs><filter id="jg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><defs><clipPath id="jc"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#jc)">',
         f'<rect width="{W}" height="{H}" fill="{C["panel"]}"/><rect width="{W}" height="{H}" fill="url(#grid)" opacity=".55"/>',
         f'<text x="30" y="38" font-family="{MONO}" font-size="16" fill="{C["cyan"]}" letter-spacing="4">{esc(title)}</text><rect x="30" y="48" width="160" height="3" fill="url(#ac)"><animate attributeName="width" values="60;460;60" dur="5s" repeatCount="indefinite"/></rect>']
    for yr in [2007, 2010, 2013, 2016, 2019, 2022, 2025]:
        x = X(yr); o.append(f'<line x1="{x:.0f}" y1="72" x2="{x:.0f}" y2="193" stroke="{C["line"]}" stroke-dasharray="2 6"/><text x="{x:.0f}" y="68" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{C["mute"]}">{yr}</text>')
    yb = 205
    o.append(f'<text x="30" y="{yb-22}" font-family="{MONO}" font-size="11" fill="{C["mute"]}" letter-spacing="3">{esc(nt)}</text>')
    o.append(f'<rect x="{X(2007)-4:.0f}" y="{yb+10}" width="{X(2026.5)-X(2007)+8:.0f}" height="4" rx="2" fill="{C["line"]}"/>')
    for k, (name, a, b, place, meth, role, col, row, extra) in enumerate(segs):
        x1, x2 = X(a), X(b); w = x2 - x1
        o.append(f'<rect x="{x1+1:.0f}" y="{yb-12}" width="{w-2:.0f}" height="24" rx="8" fill="{col}" fill-opacity=".22" stroke="{col}" stroke-width="2"/>'
                 f'<rect x="{x1+1:.0f}" y="{yb-12}" width="{w-2:.0f}" height="24" rx="8" fill="{col}" opacity="0"><animate attributeName="opacity" values="0;0;.45;0;0" keyTimes="0;{max(a-2007,0)/20-.02:.3f};{(a+b)/2-2007:.0f};{min((b-2007)/20+.03,.999):.3f};1" dur="12s" repeatCount="indefinite"/></rect>')
        cx = (x1 + x2) / 2
        if row == "U":
            o.append(f'<line x1="{cx:.0f}" y1="{yb-12}" x2="{cx:.0f}" y2="170" stroke="{col}" stroke-opacity=".6"/>')
            tx, anc, ty = 1048, "end", 108
            o += [f'<text x="{tx}" y="{ty+60}" text-anchor="{anc}" font-family="{SANS}" font-weight="800" font-size="15" fill="{C["txt"]}">{esc(name)}</text>',
                  f'<text x="{tx}" y="{ty+77}" text-anchor="{anc}" font-family="{MONO}" font-size="11" fill="{col}" letter-spacing="1">{esc(place)} · {meth}</text>',
                  f'<text x="{tx}" y="{ty+93}" text-anchor="{anc}" font-family="{SANS}" font-size="12.5" fill="#9fb6cc">{esc(role)}</text>']
            # nudge: place BV block between bar and software label
            continue
        base = 262 if row == "A" else 350
        anc = "start"; tx = x1
        if name == "SR TECHNICS": anc = "end"; tx = 1142
        o.append(f'<line x1="{cx:.0f}" y1="{yb+12}" x2="{cx:.0f}" y2="{base-16}" stroke="{col}" stroke-opacity=".55" stroke-dasharray="3 4"/><circle cx="{cx:.0f}" cy="{base-16}" r="3.5" fill="{col}" filter="url(#jg)"/>')
        o += [f'<text x="{tx:.0f}" y="{base}" text-anchor="{anc}" font-family="{SANS}" font-weight="800" font-size="16" fill="{C["txt"]}">{esc(name)}</text>',
              f'<text x="{tx:.0f}" y="{base+18}" text-anchor="{anc}" font-family="{MONO}" font-size="11.5" fill="{col}" letter-spacing="1">{esc(place)} · {meth}</text>',
              f'<text x="{tx:.0f}" y="{base+35}" text-anchor="{anc}" font-family="{SANS}" font-size="13" fill="#9fb6cc">{esc(role)}</text>']
        if extra: o.append(f'<text x="{tx:.0f}" y="{base+54}" text-anchor="{anc}" font-family="{SANS}" font-weight="700" font-size="13" fill="{C["amber"]}">{esc(extra)}</text>')
    # scanner + packet
    o.append(f'<line y1="72" y2="{yb+14}" stroke="{C["cyan"]}" stroke-width="2" opacity=".8" filter="url(#jg)"><animate attributeName="x1" from="{X(2007):.0f}" to="{X(2026.5):.0f}" dur="12s" repeatCount="indefinite"/><animate attributeName="x2" from="{X(2007):.0f}" to="{X(2026.5):.0f}" dur="12s" repeatCount="indefinite"/></line>')
    o.append(f'<circle r="5" cy="{yb}" fill="#fff" filter="url(#jg)"><animate attributeName="cx" from="{X(2007):.0f}" to="{X(2026.5):.0f}" dur="12s" repeatCount="indefinite"/></circle>')
    # software track (top right)
    sx = X(2025.8); yt = 130
    o.append(f'<line x1="{sx:.0f}" y1="{yb-12}" x2="{sx:.0f}" y2="{yt+12}" stroke="{C["amber"]}" stroke-width="2" stroke-dasharray="4 4"><animate attributeName="stroke-dashoffset" from="0" to="-16" dur="1s" repeatCount="indefinite"/></line><circle r="4" fill="#fff" filter="url(#jg)"><animateMotion path="M{sx:.0f} {yb-12} L{sx:.0f} {yt+12}" dur="1.6s" repeatCount="indefinite"/></circle>')
    o.append(f'<rect x="{sx:.0f}" y="{yt-12}" width="{X(2026.95)-sx:.0f}" height="24" rx="8" fill="{C["amber"]}" fill-opacity=".25" stroke="{C["amber"]}" stroke-width="2" filter="url(#jg)"><animate attributeName="fill-opacity" values=".15;.5;.15" dur="2.4s" repeatCount="indefinite"/></rect>')
    o.append(f'<path d="M{sx+10:.0f} {yt-6} l8 6 l-8 6 M{sx+26:.0f} {yt-6} l8 6 l-8 6" fill="none" stroke="#fff" stroke-width="2.5"><animate attributeName="opacity" values=".3;1;.3" dur="1.2s" repeatCount="indefinite"/></path>')
    o += [f'<text x="{sx-14:.0f}" y="{yt-20}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{C["amber"]}" letter-spacing="3">{esc(st)}</text>',
          f'<text x="{sx-14:.0f}" y="{yt-2}" text-anchor="end" font-family="{SANS}" font-weight="800" font-size="15" fill="{C["txt"]}">{esc(sw1)}</text>',
          f'<text x="{sx-14:.0f}" y="{yt+16}" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="#9fb6cc">{esc(sw2)}</text>']
    o.append(f'<rect y="{H-5}" width="{W}" height="5" fill="url(#ac)" opacity=".55"/><rect y="{H-5}" width="260" height="5" fill="#fff" opacity=".85"><animate attributeName="x" from="-260" to="{W}" dur="4s" repeatCount="indefinite"/></rect></g><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="{C["line"]}" stroke-width="2"/>')
    return svg(W, H, "".join(o), title)

def mapping(lg):
    title, hl, hr, L, R = i18n.M[lg]
    W, H = 1200, 520; cols = [C["cyan"], C["green"], "#a78bfa", C["amber"], "#fb7185", "#60a5fa", C["cyan"]]
    o = [f'<defs><clipPath id="mc"><rect width="{W}" height="{H}" rx="14"/></clipPath><filter id="mg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g clip-path="url(#mc)">',
         f'<rect width="{W}" height="{H}" fill="{C["panel"]}"/><rect width="{W}" height="{H}" fill="url(#grid)" opacity=".55"/>',
         f'<text x="30" y="38" font-family="{MONO}" font-size="16" fill="{C["cyan"]}" letter-spacing="4">{esc(title)}</text><rect x="30" y="48" width="160" height="3" fill="url(#ac)"><animate attributeName="width" values="60;460;60" dur="5s" repeatCount="indefinite"/></rect>',
         f'<text x="60" y="88" font-family="{MONO}" font-size="12" fill="{C["mute"]}" letter-spacing="3">{esc(hl)}</text><text x="{W-60}" y="88" text-anchor="end" font-family="{MONO}" font-size="12" fill="{C["mute"]}" letter-spacing="3">{esc(hr)}</text>']
    n = len(L); y0 = 104; rh = 58
    for i in range(n):
        y = y0 + i * rh; col = cols[i]; mid = y + 23
        o.append(f'<rect x="40" y="{y}" width="{W-80}" height="46" rx="12" fill="#0b1220" stroke="{col}" stroke-opacity=".35"/>'
                 f'<rect x="40" y="{y}" width="{W-80}" height="46" rx="12" fill="{col}" opacity="0"><animate attributeName="opacity" values="0;0;.22;0;0" keyTimes="0;{i/n:.3f};{(i+.5)/n:.3f};{(i+1)/n:.3f};1" dur="14s" repeatCount="indefinite"/></rect>')
        o.append(f'<circle cx="64" cy="{mid}" r="5" fill="{col}" filter="url(#mg)"/><text x="82" y="{mid+6}" font-family="{MONO}" font-weight="700" font-size="17" fill="#e6f6ff">{esc(L[i])}</text>')
        x1, x2 = 470, 730
        o.append(f'<line x1="{x1}" y1="{mid}" x2="{x2}" y2="{mid}" stroke="{col}" stroke-opacity=".5" stroke-dasharray="6 6"><animate attributeName="stroke-dashoffset" from="0" to="-24" dur="1.2s" repeatCount="indefinite"/></line>'
                 f'<path d="M{x2-12} {mid-7} l12 7 l-12 7" fill="none" stroke="{col}" stroke-width="3"/><circle r="4" fill="#fff" filter="url(#mg)"><animateMotion path="M{x1} {mid} L{x2} {mid}" dur="1.8s" begin="{i*.25:.2f}s" repeatCount="indefinite"/></circle>')
        o.append(f'<text x="{W-64}" y="{mid+6}" text-anchor="end" font-family="{SANS}" font-weight="800" font-size="19" fill="{col}">{esc(R[i])}</text>')
    o.append(f'<rect x="40" y="{y0-6}" width="{W-80}" height="4" fill="{C["cyan"]}" opacity=".7" filter="url(#mg)"><animate attributeName="y" values="{y0-6};{y0+n*rh-8};{y0-6}" dur="14s" repeatCount="indefinite"/></rect>')
    o.append(f'<rect y="{H-5}" width="{W}" height="5" fill="url(#ac)" opacity=".55"/><rect y="{H-5}" width="260" height="5" fill="#fff" opacity=".85"><animate attributeName="x" from="-260" to="{W}" dur="4s" repeatCount="indefinite"/></rect></g><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="{C["line"]}" stroke-width="2"/>')
    return svg(W, H, "".join(o), title)

def cstats(lg):
    W, H = 1200, 190; tiles = list(i18n.S[lg]); tiles[0] = (f"{_dt.date.today().year - METRICS['ndt_since']}+", tiles[0][1]); tiles[1] = (METRICS["aircraft_inspections"], tiles[1][1]); tiles[2] = (str(METRICS["countries_ndt"]), tiles[2][1]); tiles[4] = (str(METRICS["appstore_apps"]), tiles[4][1]); cols = [C["cyan"], C["green"], "#a78bfa", C["amber"], "#fb7185"]
    o = [f'<defs><clipPath id="sc5"><rect width="{W}" height="{H}" rx="14"/></clipPath><filter id="sg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g clip-path="url(#sc5)">',
         f'<rect width="{W}" height="{H}" fill="{C["panel"]}"/><rect width="{W}" height="{H}" fill="url(#grid)" opacity=".55"/>']
    tw = (W - 60 - 4 * 16) / 5
    import textwrap as tw_
    for i, (v, lab) in enumerate(tiles):
        x = 30 + i * (tw + 16); col = cols[i]
        o.append(f'<rect x="{x:.0f}" y="22" width="{tw:.0f}" height="146" rx="14" fill="#0b1220" stroke="{col}" stroke-opacity=".6" stroke-width="2"/><rect x="{x:.0f}" y="22" width="{tw:.0f}" height="4" fill="{col}"/>')
        r = 14; cx_, cy_ = x + tw - 30, 44
        o.append(f'<circle cx="{cx_:.0f}" cy="{cy_}" r="{r}" fill="none" stroke="{C["line"]}" stroke-width="4"/><circle cx="{cx_:.0f}" cy="{cy_}" r="{r}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-dasharray="{2*3.1416*r*.28:.0f} {2*3.1416*r:.0f}"><animateTransform attributeName="transform" type="rotate" from="0 {cx_:.0f} {cy_}" to="360 {cx_:.0f} {cy_}" dur="{4+i}s" repeatCount="indefinite"/></circle><circle cx="{cx_:.0f}" cy="{cy_}" r="4" fill="{col}" filter="url(#sg)"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>')
        fs = 44 if len(v) <= 3 else 34
        o.append(f'<text x="{x+20:.0f}" y="78" font-family="{SANS}" font-weight="800" font-size="{fs}" fill="{col}" filter="url(#sg)">{esc(v)}</text>')
        ls = [lab[k:k+13] for k in range(0, len(lab), 13)] if " " not in lab else tw_.wrap(lab, 19)
        for k, ln in enumerate(ls[:3]): o.append(f'<text x="{x+20:.0f}" y="{110+k*16}" font-family="{MONO}" font-size="11.5" fill="#9fb6cc" letter-spacing="1.2">{esc(ln)}</text>')
    o.append(f'<rect y="{H-4}" width="{W}" height="4" fill="url(#ac)" opacity=".55"/><rect y="{H-4}" width="240" height="4" fill="#fff" opacity=".85"><animate attributeName="x" from="-240" to="{W}" dur="4s" repeatCount="indefinite"/></rect></g><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="{C["line"]}" stroke-width="2"/>')
    return svg(W, H, "".join(o), "career stats")
def standards(lg):
    W, H = 1200, 150
    QL = {"en": "QUALIFICATIONS", "es": "CUALIFICACIONES", "de": "QUALIFIKATIONEN", "it": "QUALIFICHE", "fr": "QUALIFICATIONS", "zh": "资质", "ar": "المؤهلات", **{_k: _v["B_QL"] for _k, _v in _EX.items()}}
    rows = [(i18n.T[lg]["std_h"].upper(), ["EASA", "EN 4179", "EN 9100", "ISO 9001", "ASME", "VCA"], C["mute"]),
            (QL[lg], ["PT · LEVEL 2", "MT · LEVEL 1+2", "CSN · RADIATION OPERATOR · 2023–2028"], C["cyan"])]
    o = [f'<rect width="{W}" height="{H}" rx="12" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/><rect width="{W}" height="{H}" rx="12" fill="url(#grid)" opacity=".5"/>']
    for r, (lab, chips, col) in enumerate(rows):
        y = 40 + r * 56
        o.append(f'<text x="28" y="{y-14}" font-family="{MONO}" font-size="11" fill="{col}" letter-spacing="3">{esc(lab)}</text>')
        x = 28
        for k, ch in enumerate(chips):
            w = int(len(ch) * 8.6 + 28)
            o.append(f'<rect x="{x}" y="{y-4}" width="{w}" height="30" rx="8" fill="#0b1220" stroke="{col}" stroke-opacity=".7"/><text x="{x+w/2}" y="{y+16}" text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="13" fill="#e6f6ff">{esc(ch)}</text>')
            x += w + 10
    o.append(f'<rect x="0" y="{H-3}" width="{W}" height="3" fill="url(#ac)" opacity=".5"/>')
    return svg(W, H, "".join(o), i18n.T[lg]["std_h"])

TL = {"en": ("DEVELOPMENT TELEMETRY", "COMMITS · LAST 12 WEEKS", "ACTIVE REPOS · 30D", "RELEASES", "TOP LANGUAGES", "SNAPSHOT · REFRESHED DAILY"),
      "es": ("TELEMETRÍA DE DESARROLLO", "COMMITS · ÚLTIMAS 12 SEMANAS", "REPOS ACTIVOS · 30D", "RELEASES", "LENGUAJES", "INSTANTÁNEA · ACTUALIZADA A DIARIO"),
      "de": ("ENTWICKLUNGS-TELEMETRIE", "COMMITS · LETZTE 12 WOCHEN", "AKTIVE REPOS · 30T", "RELEASES", "SPRACHEN", "SNAPSHOT · TÄGLICH AKTUALISIERT"),
      "it": ("TELEMETRIA DI SVILUPPO", "COMMIT · ULTIME 12 SETTIMANE", "REPO ATTIVI · 30G", "RELEASE", "LINGUAGGI", "SNAPSHOT · AGGIORNATO OGNI GIORNO"),
      "fr": ("TÉLÉMÉTRIE DE DÉVELOPPEMENT", "COMMITS · 12 DERNIÈRES SEMAINES", "DÉPÔTS ACTIFS · 30J", "RELEASES", "LANGAGES", "INSTANTANÉ · MIS À JOUR CHAQUE JOUR"),
      "zh": ("开发遥测", "提交 · 最近12周", "活跃仓库 · 30天", "发布", "语言", "快照 · 每日更新"),
      "ar": ("قياسات التطوير", "الالتزامات · آخر 12 أسبوعًا", "المستودعات النشطة · 30 يومًا", "الإصدارات", "اللغات", "لقطة · تُحدَّث يوميًا")}
def telemetry(lg):
    W, H = 1200, 330; t = TL[lg]; repos = R.get("public_repos", [])
    wk = [sum((r.get("weekly") or [0]*12)[i] for r in repos) for i in range(12)]
    mx = max(wk + [1]); now = _dt.datetime.now(_dt.timezone.utc)
    active = sum(1 for r in repos if (now - _dt.datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))).days <= 30)
    rels = sum(1 for r in repos if r.get("release"))
    langs = list(R.get("languages", {}).items())[:4]; tot = sum(R.get("languages", {}).values()) or 1
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/><rect width="{W}" height="{H}" rx="14" fill="url(#grid)" opacity=".5"/>',
         f'<text x="30" y="40" font-family="{MONO}" font-weight="700" font-size="16" fill="{C["cyan"]}" letter-spacing="3">{esc(t[0])}</text>',
         f'<circle cx="{W-34}" cy="34" r="5" fill="{C["green"]}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle><text x="{W-50}" y="39" text-anchor="end" font-family="{MONO}" font-size="12" fill="{C["mute"]}">{esc(t[5])} · {esc(R.get("generated",""))}</text>',
         f'<text x="30" y="82" font-family="{MONO}" font-size="12" fill="{C["mute"]}" letter-spacing="2">{esc(t[1])}</text>']
    bw, gap, x0, base, ch = 38, 14, 34, 280, 150
    for i, v in enumerate(wk):
        h = max(3, v / mx * ch) if v else 3; x = x0 + i * (bw + gap)
        col = C["cyan"] if v else C["line"]
        o.append(f'<rect x="{x}" y="{base-h:.0f}" width="{bw}" height="{h:.0f}" rx="5" fill="{col}" opacity=".9"><animate attributeName="height" from="0" to="{h:.0f}" dur="1.2s" begin="{i*0.08:.2f}s" fill="freeze"/><animate attributeName="y" from="{base}" to="{base-h:.0f}" dur="1.2s" begin="{i*0.08:.2f}s" fill="freeze"/></rect>')
        if v: o.append(f'<text x="{x+bw/2}" y="{base-h-8:.0f}" text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="13" fill="#e6f6ff">{v}</text>')
    o.append(f'<line x1="30" y1="{base+4}" x2="{x0+12*(bw+gap)-gap+4}" y2="{base+4}" stroke="{C["line"]}" stroke-width="2"/>')
    kx = 760
    for j, (lab, val, col) in enumerate([(t[2], active, C["green"]), (t[3], rels, C["amber"])]):
        x = kx + j * 210
        o.append(f'<rect x="{x}" y="70" width="190" height="104" rx="12" fill="#0b1220" stroke="{col}" stroke-opacity=".6" stroke-width="2"/><text x="{x+18}" y="125" font-family="{SANS}" font-weight="800" font-size="46" fill="{col}">{val}</text><text x="{x+18}" y="154" font-family="{MONO}" font-size="11" fill="#9fb6cc" letter-spacing="1.2">{esc(lab)}</text>')
    o.append(f'<text x="{kx}" y="212" font-family="{MONO}" font-size="12" fill="{C["mute"]}" letter-spacing="2">{esc(t[4])}</text>')
    for j, (n, v) in enumerate(langs):
        y = 232 + j * 22; pct = v / tot; w = max(4, pct * 260)
        o.append(f'<text x="{kx}" y="{y+11}" font-family="{MONO}" font-size="12" fill="#cfe6f7">{esc(n)}</text><rect x="{kx+110}" y="{y}" width="260" height="12" rx="6" fill="{C["line"]}"/><rect x="{kx+110}" y="{y}" width="{w:.0f}" height="12" rx="6" fill="url(#ac)"/><text x="{kx+382}" y="{y+11}" font-family="{MONO}" font-size="12" fill="{C["mute"]}">{pct*100:.0f}%</text>')
    return svg(W, H, "".join(o), t[0])
GT = {"en": "SOFTWARE GRAVITY · EACH PUBLIC REPOSITORY IS A BODY", "es": "GRAVEDAD DE SOFTWARE · CADA REPOSITORIO PÚBLICO ES UN CUERPO", "de": "SOFTWARE-GRAVITATION · JEDES ÖFFENTLICHE REPO IST EIN KÖRPER", "it": "GRAVITÀ DEL SOFTWARE · OGNI REPO PUBBLICO È UN CORPO", "fr": "GRAVITÉ LOGICIELLE · CHAQUE DÉPÔT PUBLIC EST UN CORPS", "zh": "软件引力 · 每个公开仓库都是一个天体", "ar": "جاذبية البرمجيات · كل مستودع عام جرم سماوي"}
GL = {"en": ("closer = more recent", "size = commits, 12 weeks", "dots = languages"), "es": ("más cerca = más reciente", "tamaño = commits, 12 semanas", "puntos = lenguajes"), "de": ("näher = aktueller", "Größe = Commits, 12 Wochen", "Punkte = Sprachen"), "it": ("più vicino = più recente", "dimensione = commit, 12 settimane", "punti = linguaggi"), "fr": ("plus proche = plus récent", "taille = commits, 12 semaines", "points = langages"), "zh": ("越近 = 越新", "大小 = 提交数，12周", "圆点 = 语言"), "ar": ("الأقرب = الأحدث", "الحجم = الالتزامات، 12 أسبوعًا", "النقاط = اللغات")}
LCOL = ["#00d4ff", "#34d399", "#fbbf24", "#a78bfa", "#fb7185", "#60a5fa", "#f97316", "#e879f9"]
def gravity(lg):
    import hashlib
    W, H = 1200, 560; cx, cy = 600, 292; repos = R.get("public_repos", []); now = _dt.datetime.now(_dt.timezone.utc)
    alll = list(R.get("languages", {}).keys()); col = {k: LCOL[i % len(LCOL)] for i, k in enumerate(alll)}
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="#060a11" stroke="{C["line"]}" stroke-width="2"/><rect width="{W}" height="{H}" rx="14" fill="url(#grid)" opacity=".35"/>',
         f'<text x="30" y="38" font-family="{MONO}" font-weight="700" font-size="14" fill="{C["cyan"]}" letter-spacing="3">{esc(GT[lg])}</text>']
    days = [max(0, (now - _dt.datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))).days) for r in repos]
    dmax = max(days + [1]); n = max(1, len(repos))
    for rr in (110, 170, 230):
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rr*1.9:.0f}" ry="{rr:.0f}" fill="none" stroke="{C["line"]}" stroke-width="1.2" stroke-dasharray="3 7" opacity=".8"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="30" fill="url(#ac)" opacity=".9"><animate attributeName="r" values="28;33;28" dur="4s" repeatCount="indefinite"/></circle><circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{C["cyan"]}" stroke-opacity=".35"/><text x="{cx}" y="{cy+5}" text-anchor="middle" font-family="{MONO}" font-weight="800" font-size="13" fill="#04101a">MG</text>')
    for i, r in enumerate(sorted(range(n), key=lambda k: days[k])):
        p = repos[r]; seed = int(hashlib.md5(p["name"].encode()).hexdigest()[:6], 16)
        ring = 70 + (days[r] / dmax) ** .6 * 160; ang = (i / n) * 2 * math.pi + (seed % 100) / 100 * .5
        wk = sum(p.get("weekly") or [0]); pr = 9 + min(wk, 40) ** .5 * 2.2
        rx, ry = ring * 1.9, ring; dur = 40 + ring * .5 + i * 3
        px, py = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" stroke="{C["cyan"]}" stroke-opacity=".12"/>')
        lg_ = list((p.get("langs") or {}).items()); lt = sum(v for _, v in lg_) or 1
        sat = "".join(f'<circle cx="{(pr+9+k*7):.0f}" cy="0" r="3" fill="{col.get(nm, "#999")}"/>' for k, (nm, v) in enumerate(lg_[:4]))
        o.append(f'<g transform="translate({px:.1f},{py:.1f})"><a href="{esc(p["url"])}"><circle r="{pr+7:.0f}" fill="{C["cyan"]}" opacity=".08"/><circle r="{pr:.1f}" fill="#0b1626" stroke="{C["cyan"]}" stroke-width="2"/><circle r="{pr*.45:.1f}" fill="{C["cyan"]}" opacity=".85"/><g>{sat}<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{6+i}s" repeatCount="indefinite"/></g><text y="{pr+22:.0f}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="#e6f6ff" stroke="#060a11" stroke-width="4" paint-order="stroke">{esc(p["name"])}</text></a></g>')
    x = 30
    for k, t in enumerate(GL[lg]):
        o.append(f'<text x="{x}" y="{H-22}" font-family="{MONO}" font-size="12" fill="{C["mute"]}">{esc(t)}</text>'); x += 300
    for k, (nm, c_) in enumerate(list(col.items())[:4]):
        o.append(f'<circle cx="{W-30-k*100}" cy="{H-26}" r="4" fill="{c_}"/><text x="{W-40-k*100}" y="{H-22}" text-anchor="end" font-family="{MONO}" font-size="11" fill="#9fb6cc">{esc(nm)}</text>')
    return svg(W, H, "".join(o), GT[lg])
DL = {"en": ("DEVELOPMENT LOG · LATEST REAL SIGNALS", "COMMIT", "RELEASE"), "es": ("REGISTRO DE DESARROLLO · ÚLTIMAS SEÑALES REALES", "COMMIT", "RELEASE"), "de": ("ENTWICKLUNGSPROTOKOLL · AKTUELLE ECHTE SIGNALE", "COMMIT", "RELEASE"), "it": ("REGISTRO DI SVILUPPO · ULTIMI SEGNALI REALI", "COMMIT", "RELEASE"), "fr": ("JOURNAL DE DÉVELOPPEMENT · DERNIERS SIGNAUX RÉELS", "COMMIT", "RELEASE"), "zh": ("开发日志 · 最新真实信号", "提交", "发布"), "ar": ("سجل التطوير · أحدث الإشارات الحقيقية", "التزام", "إصدار")}
def devlog(lg):
    ev = []
    for r in R.get("public_repos", []):
        for c in r.get("recent") or []: ev.append((c["date"], "c", r["name"], c["msg"], c["url"]))
        if r.get("release"): ev.append((r["release"]["date"], "r", r["name"], r["release"]["name"][:90], r["release"]["url"]))
    ev = sorted(set(ev), reverse=True)[:7]; t = DL[lg]; W = 1200; H = 80 + 44 * max(1, len(ev))
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/><text x="30" y="40" font-family="{MONO}" font-weight="700" font-size="15" fill="{C["cyan"]}" letter-spacing="3">{esc(t[0])}</text>',
         f'<line x1="44" y1="64" x2="44" y2="{H-24}" stroke="{C["line"]}" stroke-width="2"/><circle r="5" fill="#fff"><animateMotion dur="6s" repeatCount="indefinite" path="M44 64 V{H-24}"/></circle>']
    for i, (d, k, n, m, u) in enumerate(ev):
        y = 90 + i * 44; col = C["amber"] if k == "r" else C["cyan"]
        o.append(f'<a href="{esc(u)}"><circle cx="44" cy="{y}" r="6" fill="{col}"/><text x="68" y="{y+5}" font-family="{MONO}" font-size="12" fill="{C["mute"]}">{esc(d[:10])}</text><rect x="160" y="{y-11}" width="82" height="22" rx="6" fill="none" stroke="{col}" stroke-opacity=".7"/><text x="201" y="{y+4}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{col}">{esc(t[2] if k == "r" else t[1])}</text><text x="260" y="{y+5}" font-family="{MONO}" font-size="13" font-weight="700" fill="#e6f6ff">{esc(n)}</text><text x="500" y="{y+5}" font-family="{MONO}" font-size="13" fill="#b8cde0">{esc(m if len(m) <= 68 else m[:67] + "…")}</text></a>')
    return svg(W, H, "".join(o), t[0])
WH = {"en": "PRODUCT WORLDS · REAL SCREENSHOTS OF LIVE SITES", "es": "MUNDOS DE PRODUCTO · CAPTURAS REALES DE SITIOS EN VIVO", "de": "PRODUKTWELTEN · ECHTE SCREENSHOTS LIVE-SEITEN", "it": "MONDI DI PRODOTTO · SCREENSHOT REALI DI SITI ATTIVI", "fr": "MONDES PRODUIT · CAPTURES RÉELLES DE SITES EN LIGNE", "zh": "产品世界 · 在线网站真实截图", "ar": "عوالم المنتجات · لقطات حقيقية لمواقع حية"}
WORLDS = [("enodeus", "ENODEUS", "enodeus.ch", "#fbbf24", "https://enodeus.ch"), ("islandcrew", "ISLAND CREW", "islandcrew.es", "#facc15", "https://islandcrew.es"),
          ("carbonuxis", "CARBONUXIS", "enodeus.ch · carbonuxis", "#34d399", "https://enodeus.ch"), ("lebenslaufy", "LEBENSLAUFY", "lebenslaufy.com", "#ef4444", "https://lebenslaufy.com")]
def worlds(lg):
    import base64, hashlib, glob
    rows = []
    for k, nm, dom, col, url in WORLDS:
        img = base64.b64encode((ROOT / f"assets/products/src/{k}.jpg").read_bytes()).decode()
        W, H = 600, 420
        body = (f'<rect width="{W}" height="{H}" rx="14" fill="#060a11" stroke="{col}" stroke-opacity=".7" stroke-width="2"/>'
                f'<rect x="1" y="1" width="{W-2}" height="40" rx="13" fill="#0c1420"/><circle cx="22" cy="21" r="5" fill="#ef4444"/><circle cx="40" cy="21" r="5" fill="#fbbf24"/><circle cx="58" cy="21" r="5" fill="#34d399"/>'
                f'<rect x="84" y="9" width="{W-110}" height="24" rx="12" fill="#0b1626" stroke="{C["line"]}"/><text x="{W/2+0:.0f}" y="26" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#9fb6cc">{esc(dom)}</text>'
                f'<clipPath id="wc{k}"><rect x="1" y="41" width="{W-2}" height="{H-41-48}"/></clipPath><image href="data:image/jpeg;base64,{img}" x="1" y="41" width="{W-2}" height="{(W-2)*0.5406:.0f}" preserveAspectRatio="xMidYMin slice" clip-path="url(#wc{k})"/>'
                f'<rect x="1" y="41" width="{W-2}" height="2" fill="{col}" opacity=".8"><animate attributeName="y" values="41;{H-48-2};41" dur="7s" repeatCount="indefinite"/></rect>'
                f'<rect x="1" y="{H-48}" width="{W-2}" height="47" rx="13" fill="#0c1420"/><text x="22" y="{H-19}" font-family="{MONO}" font-weight="800" font-size="16" fill="{col}" letter-spacing="2">{esc(nm)}</text>')
        content = svg(W, H, body, nm); [pathlib.Path(f).unlink() for f in glob.glob(str(ROOT / "assets/products" / (f"world-{k}-*.svg")))]
        pth = f"assets/products/world-{k}-{hashlib.md5(content.encode()).hexdigest()[:8]}.svg"; write(pth, content)
        rows.append(f'<a href="{url}"><img src="{pth}" alt="{nm}" width="100%"></a>')
    return rows
# ---- narrow (mobile) variants, 600 wide, large type -------------------------------------------------
def _wrapn(t, n): return textwrap.wrap(t, n) or [t]
def mapping_n(lg):
    title, hl, hr, L, Rr = i18n.M[lg]; W = 600; rh = 74; H = 92 + len(L) * rh + 14
    cols = [C["cyan"], C["green"], "#a78bfa", C["amber"], "#fb7185", "#60a5fa", C["cyan"]]
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/><rect width="{W}" height="{H}" rx="14" fill="url(#grid)" opacity=".5"/>']
    for k, ln in enumerate(_wrapn(title, 34)[:2]): o.append(f'<text x="24" y="{34+k*22}" font-family="{MONO}" font-weight="700" font-size="17" fill="{C["cyan"]}" letter-spacing="2">{esc(ln)}</text>')
    for i, l in enumerate(L):
        y = 86 + i * rh; col = cols[i]
        o.append(f'<rect x="16" y="{y}" width="{W-32}" height="64" rx="12" fill="#0b1220" stroke="{col}" stroke-opacity=".5" stroke-width="1.5"/><rect x="16" y="{y}" width="6" height="64" rx="3" fill="{col}"/>'
                 f'<text x="38" y="{y+27}" font-family="{MONO}" font-weight="700" font-size="19" fill="#e6f6ff">{esc(l)}</text>'
                 f'<text x="38" y="{y+53}" font-family="{SANS}" font-weight="800" font-size="19" fill="{col}">→ {esc(Rr[i])}</text>')
    return svg(W, H, "".join(o), title)
def standards_n(lg):
    W = 600; QL = {"en": "QUALIFICATIONS", "es": "CUALIFICACIONES", "de": "QUALIFIKATIONEN", "it": "QUALIFICHE", "fr": "QUALIFICATIONS", "zh": "资质", "ar": "المؤهلات", **{_k: _v["B_QL"] for _k, _v in _EX.items()}}
    rows = [(i18n.T[lg]["std_h"].upper(), ["EASA", "EN 4179", "EN 9100", "ISO 9001", "ASME", "VCA"], C["mute"]), (QL[lg], ["PT L2", "MT L1+2", "CSN RADIATION OPERATOR 2023–2028"], C["cyan"])]
    o = []; y = 34
    for lab, chips, col in rows:
        o.append(f'<text x="22" y="{y}" font-family="{MONO}" font-size="15" fill="{col}" letter-spacing="2">{esc(lab[:40])}</text>'); y += 14; x = 22
        for ch in chips:
            w = int(len(ch) * 11.5 + 28)
            if x + w > W - 16: x = 22; y += 46
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="9" fill="#0b1220" stroke="{col}" stroke-opacity=".8"/><text x="{x+w/2}" y="{y+24}" text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="18" fill="#e6f6ff">{esc(ch)}</text>'); x += w + 10
        y += 76
    H = y - 16
    return svg(W, H, f'<rect width="{W}" height="{H}" rx="12" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/>' + "".join(o), "qualifications")
def devlog_n(lg):
    ev = []
    for r in R.get("public_repos", []):
        for c in r.get("recent") or []: ev.append((c["date"], "c", r["name"], c["msg"], c["url"]))
        if r.get("release"): ev.append((r["release"]["date"], "r", r["name"], r["release"]["name"], r["release"]["url"]))
    ev = sorted(set(ev), reverse=True)[:5]; t = DL[lg]; W = 600; rh = 92; H = 76 + rh * max(1, len(ev))
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/>']
    for k, ln in enumerate(_wrapn(t[0], 30)[:2]): o.append(f'<text x="22" y="{34+k*22}" font-family="{MONO}" font-weight="700" font-size="16" fill="{C["cyan"]}" letter-spacing="2">{esc(ln)}</text>')
    for i, (d, k, n, m, u) in enumerate(ev):
        y = 84 + i * rh; col = C["amber"] if k == "r" else C["cyan"]
        o.append(f'<a href="{esc(u)}"><circle cx="30" cy="{y+8}" r="7" fill="{col}"/><text x="50" y="{y+13}" font-family="{MONO}" font-size="16" fill="{C["mute"]}">{esc(d[:10])} · {esc(t[2] if k == "r" else t[1])}</text>'
                 f'<text x="50" y="{y+38}" font-family="{MONO}" font-weight="700" font-size="19" fill="#e6f6ff">{esc(n[:30])}</text><text x="50" y="{y+62}" font-family="{MONO}" font-size="15" fill="#b8cde0">{esc(m if len(m) <= 44 else m[:43] + "…")}</text></a>')
    return svg(W, H, "".join(o), t[0])
def telemetry_n(lg):
    W, H = 600, 596; t = TL[lg]; repos = R.get("public_repos", [])
    wk = [sum((r.get("weekly") or [0]*12)[i] for r in repos) for i in range(12)]; mx = max(wk + [1]); now = _dt.datetime.now(_dt.timezone.utc)
    active = sum(1 for r in repos if (now - _dt.datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))).days <= 30); rels = sum(1 for r in repos if r.get("release"))
    langs = list(R.get("languages", {}).items())[:4]; tot = sum(R.get("languages", {}).values()) or 1
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/>']
    for k, ln in enumerate(_wrapn(t[0], 26)[:2]): o.append(f'<text x="22" y="{34+k*24}" font-family="{MONO}" font-weight="700" font-size="19" fill="{C["cyan"]}" letter-spacing="2">{esc(ln)}</text>')
    for j, (lab, val, col) in enumerate([(t[2], active, C["green"]), (t[3], rels, C["amber"])]):
        x = 16 + j * 288
        o.append(f'<rect x="{x}" y="76" width="280" height="86" rx="12" fill="#0b1220" stroke="{col}" stroke-opacity=".7" stroke-width="2"/><text x="{x+16}" y="130" font-family="{SANS}" font-weight="800" font-size="46" fill="{col}">{val}</text><text x="{x+86}" y="126" font-family="{MONO}" font-size="14" fill="#9fb6cc">{esc(lab[:20])}</text>')
    o.append(f'<text x="22" y="196" font-family="{MONO}" font-size="14" fill="{C["mute"]}" letter-spacing="1">{esc(t[1])}</text>')
    bw, gap, base, ch = 34, 12, 372, 140
    for i, v in enumerate(wk):
        h = max(3, v / mx * ch) if v else 3; x = 22 + i * (bw + gap) * 0.98 * 0.97
        o.append(f'<rect x="{x:.0f}" y="{base-h:.0f}" width="{bw*0.9:.0f}" height="{h:.0f}" rx="4" fill="{C["cyan"] if v else C["line"]}"/>' + (f'<text x="{x+bw*0.45:.0f}" y="{base-h-6:.0f}" text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="15" fill="#e6f6ff">{v}</text>' if v else ""))
    for j, (n, v) in enumerate(langs):
        y = 410 + j * 36; pct = v / tot
        o.append(f'<text x="22" y="{y+14}" font-family="{MONO}" font-size="16" fill="#cfe6f7">{esc(n)}</text><rect x="150" y="{y}" width="340" height="16" rx="8" fill="{C["line"]}"/><rect x="150" y="{y}" width="{max(5, pct*340):.0f}" height="16" rx="8" fill="url(#ac)"/><text x="{W-22}" y="{y+14}" text-anchor="end" font-family="{MONO}" font-size="16" fill="{C["mute"]}">{pct*100:.0f}%</text>')
    o.append(f'<text x="22" y="{H-14}" font-family="{MONO}" font-size="12" fill="{C["mute"]}">{esc(t[5][:44])}</text>')
    return svg(W, H, "".join(o), t[0])
def gravity_n(lg):
    import hashlib
    W, H = 600, 640; cx, cy = 300, 330; repos = R.get("public_repos", []); now = _dt.datetime.now(_dt.timezone.utc)
    alll = list(R.get("languages", {}).keys()); col = {k: LCOL[i % len(LCOL)] for i, k in enumerate(alll)}
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="#060a11" stroke="{C["line"]}" stroke-width="2"/>']
    for k, ln in enumerate(_wrapn(GT[lg], 36)[:2]): o.append(f'<text x="20" y="{32+k*22}" font-family="{MONO}" font-weight="700" font-size="15" fill="{C["cyan"]}" letter-spacing="2">{esc(ln)}</text>')
    days = [max(0, (now - _dt.datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))).days) for r in repos]; dmax = max(days + [1]); n = max(1, len(repos))
    for rr in (80, 140, 200): o.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{C["line"]}" stroke-dasharray="3 7"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="url(#ac)"/><text x="{cx}" y="{cy+5}" text-anchor="middle" font-family="{MONO}" font-weight="800" font-size="14" fill="#04101a">MG</text>')
    for i, r in enumerate(sorted(range(n), key=lambda k: days[k])):
        p = repos[r]; seed = int(hashlib.md5(p["name"].encode()).hexdigest()[:6], 16)
        ring = 60 + (days[r] / dmax) ** .6 * 120; ang = (i / n) * 2 * math.pi + (seed % 100) / 100 * .4 - 1.2
        pr = 9 + min(sum(p.get("weekly") or [0]), 40) ** .5 * 2; px, py = cx + ring * math.cos(ang), cy + ring * math.sin(ang)
        left = px < cx; lx = px - (pr + 8) if left else px + pr + 8; nm_ = p["name"] if len(p["name"]) <= 15 else p["name"][:14] + "…"
        o.append(f'<a href="{esc(p["url"])}"><circle cx="{px:.0f}" cy="{py:.0f}" r="{pr:.0f}" fill="#0b1626" stroke="{C["cyan"]}" stroke-width="2.5"/><circle cx="{px:.0f}" cy="{py:.0f}" r="{pr*.45:.0f}" fill="{C["cyan"]}"/><text x="{(max(10, px - len(nm_) * 4.3) if (left and lx - len(nm_) * 8.6 < 10) else lx):.0f}" y="{(py + pr + 22 if (left and lx - len(nm_) * 8.6 < 10) else py + 5):.0f}" text-anchor="{"start" if (left and lx - len(nm_) * 8.6 < 10) else ("end" if left else "start")}" font-family="{MONO}" font-size="14" font-weight="700" fill="#e6f6ff" stroke="#060a11" stroke-width="4" paint-order="stroke">{esc(nm_)}</text></a>')
    for k, (nm, c_) in enumerate(list(col.items())[:4]):
        o.append(f'<circle cx="{W-30-k*100}" cy="{H-26}" r="4" fill="{c_}"/><text x="{W-40-k*100}" y="{H-22}" text-anchor="end" font-family="{MONO}" font-size="11" fill="#9fb6cc">{esc(nm)}</text>')
    return svg(W, H, "".join(o), GT[lg])
DL = {"en": ("DEVELOPMENT LOG · LATEST REAL SIGNALS", "COMMIT", "RELEASE"), "es": ("REGISTRO DE DESARROLLO · ÚLTIMAS SEÑALES REALES", "COMMIT", "RELEASE"), "de": ("ENTWICKLUNGSPROTOKOLL · AKTUELLE ECHTE SIGNALE", "COMMIT", "RELEASE"), "it": ("REGISTRO DI SVILUPPO · ULTIMI SEGNALI REALI", "COMMIT", "RELEASE"), "fr": ("JOURNAL DE DÉVELOPPEMENT · DERNIERS SIGNAUX RÉELS", "COMMIT", "RELEASE"), "zh": ("开发日志 · 最新真实信号", "提交", "发布"), "ar": ("سجل التطوير · أحدث الإشارات الحقيقية", "التزام", "إصدار")}
def devlog(lg):
    ev = []
    for r in R.get("public_repos", []):
        for c in r.get("recent") or []: ev.append((c["date"], "c", r["name"], c["msg"], c["url"]))
        if r.get("release"): ev.append((r["release"]["date"], "r", r["name"], r["release"]["name"][:90], r["release"]["url"]))
    ev = sorted(set(ev), reverse=True)[:7]; t = DL[lg]; W = 1200; H = 80 + 44 * max(1, len(ev))
    o = [f'<rect width="{W}" height="{H}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/><text x="30" y="40" font-family="{MONO}" font-weight="700" font-size="15" fill="{C["cyan"]}" letter-spacing="3">{esc(t[0])}</text>',
         f'<line x1="44" y1="64" x2="44" y2="{H-24}" stroke="{C["line"]}" stroke-width="2"/><circle r="5" fill="#fff"><animateMotion dur="6s" repeatCount="indefinite" path="M44 64 V{H-24}"/></circle>']
    for i, (d, k, n, m, u) in enumerate(ev):
        y = 90 + i * 44; col = C["amber"] if k == "r" else C["cyan"]
        o.append(f'<a href="{esc(u)}"><circle cx="44" cy="{y}" r="6" fill="{col}"/><text x="68" y="{y+5}" font-family="{MONO}" font-size="12" fill="{C["mute"]}">{esc(d[:10])}</text><rect x="160" y="{y-11}" width="82" height="22" rx="6" fill="none" stroke="{col}" stroke-opacity=".7"/><text x="201" y="{y+4}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{col}">{esc(t[2] if k == "r" else t[1])}</text><text x="260" y="{y+5}" font-family="{MONO}" font-size="13" font-weight="700" fill="#e6f6ff">{esc(n)}</text><text x="500" y="{y+5}" font-family="{MONO}" font-size="13" fill="#b8cde0">{esc(m if len(m) <= 68 else m[:67] + "…")}</text></a>')
    return svg(W, H, "".join(o), t[0])
WH = {"en": "PRODUCT WORLDS · REAL SCREENSHOTS OF LIVE SITES", "es": "MUNDOS DE PRODUCTO · CAPTURAS REALES DE SITIOS EN VIVO", "de": "PRODUKTWELTEN · ECHTE SCREENSHOTS LIVE-SEITEN", "it": "MONDI DI PRODOTTO · SCREENSHOT REALI DI SITI ATTIVI", "fr": "MONDES PRODUIT · CAPTURES RÉELLES DE SITES EN LIGNE", "zh": "产品世界 · 在线网站真实截图", "ar": "عوالم المنتجات · لقطات حقيقية لمواقع حية"}
WORLDS = [("enodeus", "ENODEUS", "enodeus.ch", "#fbbf24", "https://enodeus.ch"), ("islandcrew", "ISLAND CREW", "islandcrew.es", "#facc15", "https://islandcrew.es"),
          ("carbonuxis", "CARBONUXIS", "enodeus.ch · carbonuxis", "#34d399", "https://enodeus.ch"), ("lebenslaufy", "LEBENSLAUFY", "lebenslaufy.com", "#ef4444", "https://lebenslaufy.com")]
def worlds(lg):
    import base64, hashlib, glob
    rows = []
    for k, nm, dom, col, url in WORLDS:
        img = base64.b64encode((ROOT / f"assets/products/src/{k}.jpg").read_bytes()).decode()
        W, H = 600, 420
        body = (f'<rect width="{W}" height="{H}" rx="14" fill="#060a11" stroke="{col}" stroke-opacity=".7" stroke-width="2"/>'
                f'<rect x="1" y="1" width="{W-2}" height="40" rx="13" fill="#0c1420"/><circle cx="22" cy="21" r="5" fill="#ef4444"/><circle cx="40" cy="21" r="5" fill="#fbbf24"/><circle cx="58" cy="21" r="5" fill="#34d399"/>'
                f'<rect x="84" y="9" width="{W-110}" height="24" rx="12" fill="#0b1626" stroke="{C["line"]}"/><text x="{W/2+0:.0f}" y="26" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#9fb6cc">{esc(dom)}</text>'
                f'<clipPath id="wc{k}"><rect x="1" y="41" width="{W-2}" height="{H-41-48}"/></clipPath><image href="data:image/jpeg;base64,{img}" x="1" y="41" width="{W-2}" height="{(W-2)*0.5406:.0f}" preserveAspectRatio="xMidYMin slice" clip-path="url(#wc{k})"/>'
                f'<rect x="1" y="41" width="{W-2}" height="2" fill="{col}" opacity=".8"><animate attributeName="y" values="41;{H-48-2};41" dur="7s" repeatCount="indefinite"/></rect>'
                f'<rect x="1" y="{H-48}" width="{W-2}" height="47" rx="13" fill="#0c1420"/><text x="22" y="{H-19}" font-family="{MONO}" font-weight="800" font-size="16" fill="{col}" letter-spacing="2">{esc(nm)}</text>')
        content = svg(W, H, body, nm); [pathlib.Path(f).unlink() for f in glob.glob(str(ROOT / "assets/products" / (f"world-{k}-*.svg")))]
        pth = f"assets/products/world-{k}-{hashlib.md5(content.encode()).hexdigest()[:8]}.svg"; write(pth, content)
        rows.append(f'<a href="{url}"><img src="{pth}" alt="{nm}" width="100%"></a>')
    return rows
def navchip(label, num, col):
    w = max(120, int(len(label) * 10.5 + 70)) if all(ord(c) < 0x2e80 for c in label) else max(120, len(label) * 20 + 70)
    h = 44
    body = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="#0b1220" stroke="{col}" stroke-opacity=".6" stroke-width="1.5"/>'
            f'<text x="14" y="{h/2+4}" font-family="{MONO}" font-size="11" fill="{col}">{num}</text>'
            f'<text x="{w/2+8}" y="{h/2+5}" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="14" fill="#e6f6ff">{esc(label)}</text>'
            f'<rect x="12" y="{h-5}" width="22" height="2" rx="1" fill="{col}"><animate attributeName="width" values="22;{w-24};22" dur="6s" repeatCount="indefinite"/></rect>')
    return svg(w, h, body, label), w

def pulse():
    W, H = 1200, 40
    d = "M0 20 H300 l10 -14 l12 28 l10 -24 l8 10 H700 l10 -14 l12 28 l10 -24 l8 10 H1200"
    b = (f'<path d="{d}" fill="none" stroke="{C["line"]}" stroke-width="2"/>'
         f'<path d="{d}" fill="none" stroke="{C["cyan"]}" stroke-width="3" stroke-dasharray="120 1400" stroke-linecap="round"><animate attributeName="stroke-dashoffset" from="1520" to="0" dur="4s" repeatCount="indefinite"/></path>'
         f'<circle r="5" fill="#7cecff"><animateMotion path="{d}" dur="4s" repeatCount="indefinite"/></circle>')
    return svg(W, H, b, "pulse divider")
def prune_assets():
    import re as _re
    refs = "".join((ROOT / f).read_text(encoding="utf-8") for _, _, f in i18n.LANGS)
    for d in ("assets/generated", "assets/sections", "assets/branding", "assets/projects"):
        for f in (ROOT / d).rglob("*.svg"):
            if _re.search(r"-[0-9a-f]{8}\.svg$", f.name) and f.name not in refs: f.unlink()
    for f in (ROOT / "assets/generated").rglob("career-*.svg"): f.unlink()

for _k, _v in _EX.items():
    GT[_k] = _v["B_GT"]; GL[_k] = _v["B_GL"]; DL[_k] = _v["B_DL"]; WH[_k] = _v["B_WH"]; TL[_k] = _v["B_TL"]

REPO_STUDIO = [("islandcreativestudio", True), ("island-crew-ai-office", False), ("virtual-office", True), ("cabrasbeat", False),
               ("island-crew-downloads", True), ("MyBrain", True), ("meeting-booker-repo", True), ("island-crew-web", False)]
def studio_grid(T):
    cells = []
    for name, public in REPO_STUDIO:
        link = f'<a href="https://github.com/{P["owner"]}/{name}"><b>{name} →</b></a>' if public else f'<b>{name}</b> · <sub>{T["private"]}</sub>'
        cells.append(f'<td width="50%" valign="top"><img src="assets/repos/{name.lower()}.svg" alt="{name}" width="100%"><br>{link}</td>')
    return "<table>\n" + "".join("<tr>" + "".join(cells[i:i+2]) + "</tr>\n" for i in range(0, len(cells), 2)) + "</table>"

def main():
    global LG
    from urllib.parse import quote
    write("assets/branding/logo.svg", logo(False)); write("assets/branding/logo-animated.svg", logo(True))
    write("assets/branding/footer.svg", footer())
    for _lg, _, _ in i18n.LANGS: write(f"assets/branding/{_lg}/footer.svg", footer(_lg))
    order = [("01", "about"), ("02", "products"), ("03", "radar"), ("04", "building"), ("05", "pipeline"), ("06", "stack"), ("07", "metrics"), ("08", "studio"), ("09", "lab"), ("10", "connect")]
    for lg, _, _ in i18n.LANGS:
        for n, k in order:
            t, r = i18n.SEC[k][lg]
            write(("assets/sections/" if lg == "en" else f"assets/sections/{lg}/") + f"{k}.svg", section(n, t, r))
    base_p = [dict(p) for p in P["projects"]]
    for lg, _, _ in i18n.LANGS:
        for p in base_p:
            q = dict(p); LG = lg
            if lg != "en" and p["id"] in i18n.PROJ: q["tagline"], q["access"] = i18n.PROJ[p["id"]][lg]
            write(("assets/projects/" if lg == "en" else f"assets/projects/{lg}/") + f"{p['id']}.svg", card(q))
        write("assets/generated/pulse.svg", pulse())
    ACH = {}; HERO, ORB, CAR, MAP, CST, RAD, STD, TEL, GRV, DLG, NAR = {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}
    for lg, _, _ in i18n.LANGS:
        LG = lg; bd = "assets/branding/" + ("" if lg == "en" else lg + "/"); gd = "assets/generated/" + ("" if lg == "en" else lg + "/")
        import hashlib, glob
        def hashed(d, base, content):
            for f in glob.glob(str(ROOT / d / (base + "*.svg"))): pathlib.Path(f).unlink()
            name = f"{base}-{hashlib.md5(content.encode()).hexdigest()[:8]}.svg"; write(d + name, content); return d + name
        HERO[lg] = hashed(bd, "hero", hero())
        CAR[lg] = hashed(gd, "journey", journey(lg)); MAP[lg] = hashed(gd, "mapping", mapping(lg)); STD[lg] = hashed(gd, "standards", standards(lg)); CST[lg] = hashed(gd, "cstats", cstats(lg)); ACH[lg] = hashed(gd, "achievements", achv.svg(lg, n_recs=len(list((ROOT / "assets/recommendations").glob("rec-*.jpg"))), n_albums=len(arte.DISCOS), n_pods=len(arte.PODS)))
        npub = sum(1 for q in P['projects'] if q['ring'] == 'published')
        write(gd + "ticker.svg", anim.ticker([t.format(n=METRICS["appstore_apps"]) for t in Xt()["ticker"]]))
        ORB[lg] = hashed(gd, "orbit", anim.orbit(Xt()["o_sub"], Xt()["o_cap"]))
        write(gd + "pipeline.svg", anim.pipeline(Xt()["p_subs"]))
        TEL[lg] = hashed(gd, "telemetry", telemetry(lg)); GRV[lg] = hashed(gd, "gravity", gravity(lg)); DLG[lg] = hashed(gd, "devlog", devlog(lg)); NAR[lg] = {"MAPPING_N": hashed(gd, "mapping-n", mapping_n(lg)), "STANDARDS_N": hashed(gd, "standards-n", standards_n(lg)), "DEVLOG_N": hashed(gd, "devlog-n", devlog_n(lg)), "TELE_N": hashed(gd, "telemetry-n", telemetry_n(lg)), "GRAV_N": hashed(gd, "gravity-n", gravity_n(lg))}; RAD[lg] = hashed(gd, "radar", radar()); write(gd + "terminal.svg", terminal()); write(gd + "stats.svg", stats())
    WORLD_ROWS = worlds('en')
    snake = ""
    if (ROOT / "assets/generated/snake.svg").exists() and (ROOT / "assets/generated/snake-dark.svg").exists():
        snake = '<picture><source media="(prefers-color-scheme: dark)" srcset="assets/generated/snake-dark.svg"><img alt="Contribution snake" src="assets/generated/snake.svg" width="100%"></picture>'
    recs.build(); arte.build()
    for _l, _v in i18n_recs.R.items():
        if _l in i18n.T: i18n.T[_l].update(_v)
    tpl0 = (ROOT / "generator/templates/README.tpl.md").read_text(encoding="utf-8")
    for lg, short, fname in i18n.LANGS:
        T = i18n.T[lg]; pd = "" if lg == "en" else lg + "/"
        cards = [P["projects"][i:i+2] for i in range(0, len(P["projects"]), 2)]
        def cell(p):
            link = (f'<a href="{p["url"]}"><b>{T["open"].format(p["name"].split(" ·")[0].title())}</b></a>') if p["url"] else f'<sub>{T["private"]}</sub>'
            return f'<td width="50%" valign="top"><img src="assets/projects/{pd}{p["id"]}.svg" alt="{esc(p["name"])} — {p["status"]}" width="100%"><br>{link}</td>\n'
        grid = "<table>\n" + "".join("<tr>\n" + "".join(cell(p) for p in row) + "</tr>\n" for row in cards) + "</table>"
        lab = "\n".join(f"- **{l['name']}** `{i18n.ST.get(l['status'],{}).get(lg,l['status'])}` — {i18n.LABT.get(l['name'], {}).get(lg, l['text'])} · [{T['site'] if l.get('url') else T['repo']}]({l.get('url') or 'https://github.com/' + P['owner'] + '/' + l['repo']})" for l in P["lab"])
        navk = [("about", "n_about", "161B22", "githubsponsors", "00D4FF"), ("products", "n_products", "00D4FF", "github", "black"), ("radar", "n_radar", "161B22", "target", "00D4FF"), ("building", "n_building", "161B22", "rocket", "00D4FF"), ("metrics", "n_metrics", "161B22", "graphql", "00D4FF"), ("connect", "n_connect", "161B22", "linkedin", "00D4FF")]
        _nk = [("about", "n_about"), ("products", "n_products"), ("radar", "n_radar"), ("building", "n_building"), ("career", "n_career"), ("metrics", "n_metrics"), ("connect", "n_connect")]
        _nv = []
        for _i, (_a, _k) in enumerate(_nk):
            _s, _w = navchip(T[_k], f"{_i+1:02d}", C["cyan"])
            _p = hashed("assets/generated/" + ("" if lg == "en" else lg + "/"), f"nav-{_a}", _s)
            _nv.append(f'<a href="#{_a}"><img src="{_p}" alt="{T[_k]}" height="44"></a>')
        nav = "&nbsp;".join(_nv)
        bar = ["<p>🌐"]
        for l2, sh, f2 in i18n.LANGS:
            nm = i18n.NAMES[l2]; col = "00D4FF" if l2 == lg else "161B22"; fc = "black" if l2 == lg else "00D4FF"
            bar.append(f'<a href="{f2}"><img src="https://img.shields.io/badge/{quote(nm)}-{col}?style=flat-square&labelColor=0D1117&logoColor={fc}" alt="{nm}"></a>')
        bar.append("</p>")
        rtl = lg == "ar"
        out = tpl0
        for k, v in {"{{LANGBAR}}": " ".join(bar), "{{NAV}}": nav, "{{DIR_OPEN}}": '<div dir="rtl">' if rtl else "", "{{DIR_CLOSE}}": "</div>" if rtl else "", "{{SD}}": "" if lg == "en" else lg + "/", "{{HERO}}": HERO[lg], "{{CAREER}}": CAR[lg], "{{RADAR}}": RAD[lg], "{{TELE}}": TEL[lg], "{{GRAV}}": GRV[lg], **{"{{" + k + "}}": v for k, v in NAR[lg].items()}, "{{WORLDS}}": "<p align=\"center\"><sub><b>" + WH[lg] + "</b></sub></p>\n<table><tr><td width=\"50%\">" + WORLD_ROWS[0] + "</td><td width=\"50%\">" + WORLD_ROWS[1] + "</td></tr><tr><td>" + WORLD_ROWS[2] + "</td><td>" + WORLD_ROWS[3] + "</td></tr></table>", "{{DEVLOG}}": DLG[lg], "{{STANDARDS}}": STD[lg], "{{MAPPING}}": MAP[lg], "{{CSTATS}}": CST[lg], "{{ACH}}": ACH[lg], "{{NRECS}}": str(len(list((ROOT / "assets/recommendations").glob("rec-*.jpg")))), "{{NAPPS}}": str(METRICS["appstore_apps"]), "{{ORBIT}}": ORB[lg], "{{BD}}": "assets/branding/" + ("" if lg == "en" else lg + "/"), "{{GD}}": "assets/generated/" + ("" if lg == "en" else lg + "/"),
                     "{{GRID}}": grid, "{{STUDIO}}": studio_grid(T), "{{LAB}}": lab, "{{REPOS}}": repo_table(), "{{SNAKE}}": snake, "{{UPDATED}}": R.get("generated", "pending first workflow run"), "{{OWNER}}": P["owner"], "{{PODCAST}}": arte.podcast_md(T), "{{ARTE}}": arte.arte_md(T), "{{RECS_ALL}}": "<table>\n" + "".join(f'<tr><td><img src="assets/recommendations/rec-{i:02d}.jpg" alt="LinkedIn recommendation {i}" width="100%"></td></tr>\n' for i in range(1, len(list((ROOT / 'assets/recommendations').glob('rec-*.jpg'))) + 1)) + "</table>",
                     "{{LINKEDIN}}": P["contact"]["linkedin"], "{{SITE}}": P["contact"]["site"]}.items(): out = out.replace(k, v)
        out = re.sub(r"\{\{t\.(\w+)\}\}", lambda m: T[m.group(1)], out)
        if "/" in fname:  # traducciones en lang/: rutas relativas un nivel arriba
            out = re.sub(r'((?:src|srcset|href)=")(assets/)', r'\1../\2', out)
            out = re.sub(r'(srcset="[^"]*?), (assets/)', r'\1, ../\2', out)
            out = out.replace('href="README.md"', 'href="../README.md"').replace('href="lang/', 'href="')
            out = re.sub(r'\]\((assets/)', r'](../\1', out)
        _k = [0]
        def _snk(m):
            _k[0] += 1; return f'{m.group(1)}snake-{_k[0]:02d}.svg'
        out = re.sub(r'((?:\.\./)?assets/generated/)pulse\.svg', _snk, out)
        write(fname, out)
    print("built", len(i18n.LANGS), "languages")
# ===== Versión 2 de los paneles: luces, color y movimiento (sustituye a telemetry/gravity/devlog de escritorio) =====
NEON = ["#00d4ff", "#a855f7", "#f472b6", "#fbbf24", "#34d399", "#60a5fa", "#fb7185", "#22d3ee"]
def _fx(W, H, uid):
    """Fondo vivo: aurora que se desplaza, estrellas que parpadean, barrido de luz y borde con gradiente animado."""
    import random as _r; rr = _r.Random(uid)
    stars = "".join(f'<circle cx="{rr.uniform(0, W):.0f}" cy="{rr.uniform(0, H):.0f}" r="{rr.choice([0.8, 1, 1.4]):.1f}" fill="#fff"><animate attributeName="opacity" values="0.1;{rr.uniform(.5, 1):.2f};0.1" dur="{rr.uniform(2, 5):.1f}s" begin="{rr.uniform(0, 4):.1f}s" repeatCount="indefinite"/></circle>' for _ in range(70))
    blobs = "".join(f'<circle cx="{x}" cy="{y}" r="{r_}" fill="{c}" opacity=".22" filter="url(#bl{uid})"><animate attributeName="cx" values="{x};{x + dx};{x}" dur="{d}s" repeatCount="indefinite"/><animate attributeName="cy" values="{y};{y + dy};{y}" dur="{d * 1.3:.0f}s" repeatCount="indefinite"/></circle>'
                    for x, y, r_, c, dx, dy, d in [(W * .15, H * .3, 160, "#7c3aed", 180, 40, 14), (W * .8, H * .25, 180, "#00d4ff", -200, 60, 17), (W * .55, H * .85, 150, "#f472b6", 120, -50, 19), (W * .3, H * .9, 120, "#fbbf24", 160, -30, 23)])
    defs = (f'<defs><filter id="bl{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>'
            f'<filter id="gw{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            f'<linearGradient id="rb{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#00d4ff"/><stop offset=".33" stop-color="#a855f7"/><stop offset=".66" stop-color="#f472b6"/><stop offset="1" stop-color="#fbbf24"/>'
            f'<animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;-1 0" dur="8s" repeatCount="indefinite"/></linearGradient>'
            f'<linearGradient id="sw{uid}" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#9eeaff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="cl{uid}"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>')
    bg = (f'<rect width="{W}" height="{H}" rx="16" fill="#050816"/><g clip-path="url(#cl{uid})">{blobs}<rect width="{W}" height="{H}" fill="url(#grid)" opacity=".35"/>{stars}'
          f'<rect x="-300" y="0" width="300" height="{H}" fill="url(#sw{uid})"><animate attributeName="x" values="-300;{W};{W}" keyTimes="0;.6;1" dur="7s" repeatCount="indefinite"/></rect></g>')
    border = f'<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="15" fill="none" stroke="url(#rb{uid})" stroke-width="3" filter="url(#gw{uid})"/>'
    return defs + bg, border
def _title(x, y, txt, uid, size=16):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-weight="800" font-size="{size}" fill="url(#rb{uid})" letter-spacing="3" filter="url(#gw{uid})">{esc(txt)}</text>')
def _hc(name): import hashlib; return NEON[int(hashlib.md5(name.encode()).hexdigest()[:4], 16) % len(NEON)]

def telemetry(lg):
    W, H = 1200, 360; t = TL[lg]; repos = R.get("public_repos", []); u = "tl"
    wk = [sum((r.get("weekly") or [0]*12)[i] for r in repos) for i in range(12)]
    mx = max(wk + [1]); now = _dt.datetime.now(_dt.timezone.utc)
    active = sum(1 for r in repos if (now - _dt.datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))).days <= 30)
    rels = sum(1 for r in repos if r.get("release"))
    langs = list(R.get("languages", {}).items())[:4]; tot = sum(R.get("languages", {}).values()) or 1
    bg, border = _fx(W, H, u); o = [bg, _title(30, 42, t[0], u),
         f'<circle cx="{W-34}" cy="36" r="6" fill="#34d399" filter="url(#gw{u})"><animate attributeName="r" values="4;8;4" dur="1.6s" repeatCount="indefinite"/></circle><text x="{W-50}" y="41" text-anchor="end" font-family="{MONO}" font-size="12" fill="#9fb6cc">{esc(t[5])} · {esc(R.get("generated",""))}</text>',
         f'<text x="30" y="84" font-family="{MONO}" font-size="12" fill="#9fb6cc" letter-spacing="2">{esc(t[1])}</text>']
    o.append('<defs>' + "".join(f'<linearGradient id="bg{i}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{NEON[i % 8]}" stop-opacity=".35"/><stop offset="1" stop-color="{NEON[(i + 1) % 8]}"/></linearGradient>' for i in range(12)) + '</defs>')
    bw, gap, x0, base, ch = 38, 14, 34, 300, 160; pts = []
    for i, v in enumerate(wk):
        h = max(4, v / mx * ch) if v else 4; x = x0 + i * (bw + gap); pts.append((x + bw / 2, base - h))
        o.append(f'<rect x="{x}" y="{base - ch}" width="{bw}" height="{ch}" rx="6" fill="#ffffff" opacity=".03"/>')
        o.append(f'<rect x="{x}" y="{base-h:.0f}" width="{bw}" height="{h:.0f}" rx="6" fill="url(#bg{i})" filter="url(#gw{u})" opacity="{1 if v else .35}">'
                 f'<animate attributeName="height" values="0;{h:.0f};{h:.0f};{h*.86:.0f};{h:.0f}" keyTimes="0;.15;.6;.8;1" dur="5s" begin="{i*0.1:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{base};{base-h:.0f};{base-h:.0f};{base-h*.86 - (base - base):.0f};{base-h:.0f}" keyTimes="0;.15;.6;.8;1" dur="5s" begin="{i*0.1:.1f}s" repeatCount="indefinite"/></rect>')
        if v: o.append(f'<text x="{x+bw/2}" y="{base-h-10:.0f}" text-anchor="middle" font-family="{MONO}" font-weight="800" font-size="14" fill="#fff" filter="url(#gw{u})">{v}</text>')
    path = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    o.append(f'<path d="{path}" fill="none" stroke="#fbbf24" stroke-width="2.5" stroke-dasharray="8 6" opacity=".9" filter="url(#gw{u})"><animate attributeName="stroke-dashoffset" values="0;-140" dur="3s" repeatCount="indefinite"/></path>'
             f'<circle r="6" fill="#fff" filter="url(#gw{u})"><animateMotion dur="6s" repeatCount="indefinite" path="{path}"/></circle>')
    o.append(f'<line x1="30" y1="{base+4}" x2="{x0+12*(bw+gap)-gap+4}" y2="{base+4}" stroke="url(#rb{u})" stroke-width="2"/>')
    kx = 760
    for j, (lab, val, col) in enumerate([(t[2], active, "#34d399"), (t[3], rels, "#fbbf24")]):
        x = kx + j * 210
        o.append(f'<rect x="{x}" y="72" width="190" height="108" rx="14" fill="#0b1220" opacity=".85"/>'
                 f'<rect x="{x}" y="72" width="190" height="108" rx="14" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="60 20" filter="url(#gw{u})"><animate attributeName="stroke-dashoffset" values="0;-320" dur="4s" repeatCount="indefinite"/></rect>'
                 f'<text x="{x+18}" y="130" font-family="{SANS}" font-weight="900" font-size="50" fill="{col}" filter="url(#gw{u})">{val}<animate attributeName="opacity" values="1;.6;1" dur="2.4s" repeatCount="indefinite"/></text>'
                 f'<text x="{x+18}" y="160" font-family="{MONO}" font-size="11" fill="#cfe6f7" letter-spacing="1.2">{esc(lab)}</text>')
    o.append(f'<text x="{kx}" y="218" font-family="{MONO}" font-size="12" fill="#9fb6cc" letter-spacing="2">{esc(t[4])}</text>')
    for j, (n, v) in enumerate(langs):
        y = 236 + j * 26; pct = v / tot; w = max(6, pct * 260); c = NEON[j * 2 % 8]
        o.append(f'<text x="{kx}" y="{y+11}" font-family="{MONO}" font-size="12" fill="#eaf6ff">{esc(n)}</text><rect x="{kx+110}" y="{y}" width="260" height="13" rx="6.5" fill="#1b2a3d"/>'
                 f'<rect x="{kx+110}" y="{y}" width="{w:.0f}" height="13" rx="6.5" fill="{c}" filter="url(#gw{u})"><animate attributeName="width" values="0;{w:.0f};{w:.0f}" keyTimes="0;.3;1" dur="6s" begin="{j*0.3:.1f}s" repeatCount="indefinite"/></rect>'
                 f'<rect x="{kx+110}" y="{y}" width="30" height="13" rx="6.5" fill="#fff" opacity=".45"><animate attributeName="x" values="{kx+110};{kx+110+max(0, w-30):.0f};{kx+110}" dur="2.5s" begin="{j*0.4:.1f}s" repeatCount="indefinite"/></rect>'
                 f'<text x="{kx+382}" y="{y+11}" font-family="{MONO}" font-size="12" fill="{c}" font-weight="700">{pct*100:.0f}%</text>')
    o.append(border)
    return svg(W, H, "".join(o), t[0])

def gravity(lg):
    import hashlib
    W, H = 1200, 600; cx, cy = 600, 305; u = "gv"; repos = R.get("public_repos", []); now = _dt.datetime.now(_dt.timezone.utc)
    alll = list(R.get("languages", {}).keys()); col = {k: NEON[i % len(NEON)] for i, k in enumerate(alll)}
    bg, border = _fx(W, H, u); o = [bg, _title(30, 40, GT[lg], u, 15)]
    days = [max(0, (now - _dt.datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))).days) for r in repos]
    dmax = max(days + [1]); n = max(1, len(repos))
    # sol central con rayos que giran
    rays = "".join(f'<line x1="0" y1="-44" x2="0" y2="-74" stroke="{NEON[k % 8]}" stroke-width="3" stroke-linecap="round" transform="rotate({k*30})" opacity=".8"/>' for k in range(12))
    o.append(f'<g transform="translate({cx},{cy})"><g>{rays}<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/></g>'
             f'<circle r="60" fill="url(#rb{u})" opacity=".25" filter="url(#bl{u})"/><circle r="34" fill="url(#rb{u})" filter="url(#gw{u})"><animate attributeName="r" values="31;38;31" dur="3s" repeatCount="indefinite"/></circle>'
             f'<circle r="34" fill="none" stroke="#fff" stroke-opacity=".6"><animate attributeName="r" values="34;90" dur="3s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="3s" repeatCount="indefinite"/></circle>'
             f'<text y="6" text-anchor="middle" font-family="{MONO}" font-weight="900" font-size="16" fill="#050816">MG</text></g>')
    # cometas
    for k, (y0, d) in enumerate([(90, 7), (480, 11), (200, 15)]):
        o.append(f'<g opacity=".9"><line x1="0" y1="0" x2="-90" y2="-18" stroke="url(#rb{u})" stroke-width="2" stroke-linecap="round"/><circle r="3" fill="#fff" filter="url(#gw{u})"/>'
                 f'<animateMotion dur="{d}s" begin="{k*2}s" repeatCount="indefinite" path="M-100 {y0} L{W+120} {y0+90}"/></g>')
    for i, r in enumerate(sorted(range(n), key=lambda k: days[k])):
        p = repos[r]; seed = int(hashlib.md5(p["name"].encode()).hexdigest()[:6], 16)
        ring = 80 + (days[r] / dmax) ** .6 * 160; rx, ry = ring * 1.85, ring
        wk = sum(p.get("weekly") or [0]); pr = 9 + min(wk, 40) ** .5 * 2.2
        lg_ = list((p.get("langs") or {}).items()); pc = col.get(lg_[0][0], "#00d4ff") if lg_ else _hc(p["name"])
        dur = 70 + ring * .5 + i * 9; start = (i / n + (seed % 100) / 400) % 1
        th = start * 2 * math.pi; ax, ay = cx + rx * math.cos(th), cy + ry * math.sin(th); bx, by_ = cx - rx * math.cos(th), cy - ry * math.sin(th)
        orbit = f"M{ax:.1f} {ay:.1f} A{rx:.0f} {ry:.0f} 0 1 1 {bx:.1f} {by_:.1f} A{rx:.0f} {ry:.0f} 0 1 1 {ax:.1f} {ay:.1f}"
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" stroke="{pc}" stroke-opacity=".28" stroke-width="1.4" stroke-dasharray="4 10"><animate attributeName="stroke-dashoffset" values="0;-140" dur="{6 + i}s" repeatCount="indefinite"/></ellipse>')
        sat = "".join(f'<circle cx="{(pr+10+k*7):.0f}" cy="0" r="3" fill="{col.get(nm, "#999")}" filter="url(#gw{u})"/>' for k, (nm, v) in enumerate(lg_[:4]))
        o.append(f'<a href="{esc(p["url"])}"><g><animateMotion dur="{dur:.0f}s" repeatCount="indefinite" path="{orbit}"/>'
                 f'<circle r="{pr+12:.0f}" fill="{pc}" opacity=".18" filter="url(#gw{u})"><animate attributeName="r" values="{pr+8:.0f};{pr+16:.0f};{pr+8:.0f}" dur="{2.5 + i % 3}s" repeatCount="indefinite"/></circle>'
                 f'<circle r="{pr:.1f}" fill="#0b1626" stroke="{pc}" stroke-width="2.5" filter="url(#gw{u})"/><circle r="{pr*.5:.1f}" fill="{pc}"/>'
                 f'<g>{sat}<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{5+i}s" repeatCount="indefinite"/></g>'
                 f'<text y="{pr+22:.0f}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="800" fill="#ffffff" stroke="#050816" stroke-width="4" paint-order="stroke">{esc(p["name"])}</text></g></a>')
    x = 30
    for t in GL[lg]:
        o.append(f'<text x="{x}" y="{H-22}" font-family="{MONO}" font-size="12" fill="#9fb6cc">{esc(t)}</text>'); x += 300
    for k, (nm, c_) in enumerate(list(col.items())[:4]):
        o.append(f'<circle cx="{W-30-k*100}" cy="{H-26}" r="5" fill="{c_}" filter="url(#gw{u})"/><text x="{W-42-k*100}" y="{H-22}" text-anchor="end" font-family="{MONO}" font-size="11" fill="#cfe6f7">{esc(nm)}</text>')
    o.append(border)
    return svg(W, H, "".join(o), GT[lg])

def devlog(lg):
    ev = []
    for r in R.get("public_repos", []):
        for c in r.get("recent") or []: ev.append((c["date"], "c", r["name"], c["msg"], c["url"]))
        if r.get("release"): ev.append((r["release"]["date"], "r", r["name"], r["release"]["name"][:90], r["release"]["url"]))
    ev = sorted(set(ev), reverse=True)[:7]; t = DL[lg]; W = 1200; H = 96 + 48 * max(1, len(ev)); u = "dl"
    bg, border = _fx(W, H, u); o = [bg, _title(30, 42, t[0], u, 15)]
    o.append(f'<line x1="44" y1="70" x2="44" y2="{H-26}" stroke="url(#rb{u})" stroke-width="3" filter="url(#gw{u})"/>')
    for k in range(3):
        o.append(f'<circle r="5" fill="#fff" filter="url(#gw{u})"><animateMotion dur="4s" begin="{k*1.33:.2f}s" repeatCount="indefinite" path="M44 70 V{H-26}"/></circle>')
    T = 12.0
    for i, (d, k, n, m, url) in enumerate(ev):
        y = 100 + i * 48; col = "#fbbf24" if k == "r" else _hc(n); b0 = i * 0.25
        o.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;1" keyTimes="0;.06;.9;1" dur="{T}s" begin="{b0:.2f}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" values="40 0;0 0;0 0" keyTimes="0;.06;1" dur="{T}s" begin="{b0:.2f}s" repeatCount="indefinite"/><a href="{esc(url)}">'
                 f'<rect x="64" y="{y-19}" width="{W-94}" height="38" rx="10" fill="{col}" opacity=".06"/>'
                 f'<rect x="64" y="{y-19}" width="0" height="38" rx="10" fill="{col}" opacity=".18"><animate attributeName="width" values="0;{W-94};{W-94};0" keyTimes="0;.12;.2;.3" dur="{T}s" begin="{b0 + 0.3:.2f}s" repeatCount="indefinite"/></rect>'
                 f'<circle cx="44" cy="{y}" r="8" fill="{col}" filter="url(#gw{u})"><animate attributeName="r" values="6;10;6" dur="2s" begin="{i*0.3:.1f}s" repeatCount="indefinite"/></circle>'
                 f'<text x="80" y="{y+5}" font-family="{MONO}" font-size="12" fill="#9fb6cc">{esc(d[:10])}</text>'
                 f'<rect x="172" y="{y-12}" width="86" height="24" rx="7" fill="{col}" opacity=".18"/><rect x="172" y="{y-12}" width="86" height="24" rx="7" fill="none" stroke="{col}" filter="url(#gw{u})"/>'
                 f'<text x="215" y="{y+5}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="800" fill="{col}">{esc(t[2] if k == "r" else t[1])}</text>'
                 f'<text x="276" y="{y+5}" font-family="{MONO}" font-size="14" font-weight="800" fill="{col}" filter="url(#gw{u})">{esc(n)}</text>'
                 f'<text x="520" y="{y+5}" font-family="{MONO}" font-size="13" fill="#e6f1ff">{esc(m if len(m) <= 72 else m[:71] + "…")}</text></a></g>')
    o.append(border)
    return svg(W, H, "".join(o), t[0])

main(); prune_assets()
