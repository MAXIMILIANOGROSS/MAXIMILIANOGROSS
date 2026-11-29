"""Animated SVG components (SMIL, GitHub-compatible, static fallback = fully visible)."""
import math
from xml.sax.saxutils import escape as esc
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,'DejaVu Sans Mono',monospace"
SANS = "'Segoe UI',Helvetica,Arial,sans-serif"
CY, VIO, GRN, AMB, TXT, MUTE, BG, PANEL, LINE = "#00d4ff", "#7c3aed", "#34d399", "#fbbf24", "#eaf6ff", "#8aa4bd", "#070b12", "#0c1420", "#1b2a3d"
DEFS = f'''<defs><linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CY}"/><stop offset="1" stop-color="{VIO}"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{LINE}" stroke-width="1" opacity=".5"/></pattern></defs>'''
def wrap(w, h, body, label): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">{DEFS}{body}</svg>'

def ticker(items):
    W, H = 800, 46; text = "   ◆   ".join(items) + "   ◆   "; cw = 11.1; L = len(text) * cw
    g = "".join(f'<text x="{k*L:.0f}" y="30" font-family="{MONO}" font-size="18" fill="#9fd8ee" xml:space="preserve">{esc(text)}</text>' for k in range(3))
    b = (f'<clipPath id="tk"><rect width="{W}" height="{H}" rx="8"/></clipPath><rect width="{W}" height="{H}" rx="8" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>'
         f'<g clip-path="url(#tk)"><g>{g}<animateTransform attributeName="transform" type="translate" from="0 0" to="-{L:.0f} 0" dur="{max(20, L/60):.0f}s" repeatCount="indefinite"/></g>'
         f'<rect width="70" height="{H}" fill="url(#fl)"/><rect x="{W-70}" width="70" height="{H}" fill="url(#fr)"/></g>'
         f'<linearGradient id="fl" x1="0" x2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{PANEL}" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="fr" x1="0" x2="1"><stop offset="0" stop-color="{PANEL}" stop-opacity="0"/><stop offset="1" stop-color="{PANEL}"/></linearGradient>'
         f'<circle cx="20" cy="23" r="6" fill="{GRN}"><animate attributeName="opacity" values="1;.2;1" dur="1.4s" repeatCount="indefinite"/></circle>')
    return wrap(W, H, b, "Live status ticker")

def pipeline(subs=None):
    """Pipeline vivo: cada etapa con su color neón, se enciende en secuencia con onda expansiva, varias chispas recorren la línea y el bucle de feedback devuelve partículas al inicio."""
    W, H = 1200, 300; NE = ["#00d4ff", "#22d3ee", "#a855f7", "#c084fc", "#f472b6", "#fb7185", "#fbbf24", "#34d399"]
    st = list(zip(["IDEA", "RESEARCH", "DESIGN", "ARCHITECTURE", "DEVELOP", "TEST / QA", "DEPLOY", "ITERATE"], subs or ["problem", "market", "UX", "stack", "build", "verify", "ship", "improve"]))
    ico = ["✦", "⌕", "◐", "▦", "⌘", "✓", "⇪", "↻"]
    D = 9.6; y = 118; x0, x1 = 75, 1125
    o = ['<defs><filter id="pg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
         '<linearGradient id="pl" x1="0" x2="1">' + "".join(f'<stop offset="{i/7:.3f}" stop-color="{c}"/>' for i, c in enumerate(NE)) + '</linearGradient></defs>',
         f'<rect width="{W}" height="{H}" rx="14" fill="#050816"/><rect width="{W}" height="{H}" rx="14" fill="url(#grid)" opacity=".45"/>']
    o.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="url(#pl)" stroke-width="4" opacity=".35"/>'
             f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="url(#pl)" stroke-width="4" stroke-dasharray="14 16" filter="url(#pg)"><animate attributeName="stroke-dashoffset" from="0" to="-60" dur="1s" repeatCount="indefinite"/></line>')
    for i, (n, sub) in enumerate(st):
        cx = x0 + i * 150; f = i * 150 / 1050; c = NE[i]
        a_, b_ = max(f - .03, 0), min(f + .1, .999)
        k = f"keyTimes=\"0;{a_:.3f};{f:.3f};{b_:.3f};1\" dur=\"{D}s\" repeatCount=\"indefinite\""
        o.append(f'<g>'
                 f'<circle cx="{cx}" cy="{y}" r="40" fill="none" stroke="{c}" stroke-width="2" opacity="0"><animate attributeName="r" values="40;40;40;95;95" {k}/><animate attributeName="opacity" values="0;0;.9;0;0" {k}/></circle>'
                 f'<rect x="{cx-62}" y="{y-34}" width="124" height="68" rx="14" fill="#0b1220" stroke="{c}" stroke-opacity=".45" stroke-width="2"/>'
                 f'<rect x="{cx-62}" y="{y-34}" width="124" height="68" rx="14" fill="{c}" opacity="0"><animate attributeName="opacity" values="0;0;.35;.08;.08" {k}/></rect>'
                 f'<rect x="{cx-62}" y="{y-34}" width="124" height="68" rx="14" fill="none" stroke="{c}" stroke-width="3" filter="url(#pg)" opacity=".25"><animate attributeName="opacity" values=".25;.25;1;.5;.25" {k}/></rect>'
                 f'<text x="{cx}" y="{y-8}" text-anchor="middle" font-family="{SANS}" font-size="18" fill="{c}" filter="url(#pg)">{ico[i]}<animate attributeName="font-size" values="18;18;26;18;18" {k}/></text>'
                 f'<text x="{cx}" y="{y+20}" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="{13 if len(n)>9 else 15}" fill="{TXT}">{esc(n)}</text>'
                 f'<text x="{cx}" y="{y+60}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{c}" letter-spacing="2">{esc(sub)}</text>'
                 f'<text x="{cx-54}" y="{y-44}" font-family="{MONO}" font-weight="700" font-size="11" fill="{c}">0{i+1}</text>'
                 f'<rect x="{cx-50}" y="{y+68}" width="100" height="3" rx="1.5" fill="#1b2a3d"/><rect x="{cx-50}" y="{y+68}" width="0" height="3" rx="1.5" fill="{c}"><animate attributeName="width" values="0;0;100;100;0" keyTimes="0;{a_:.3f};{b_:.3f};.98;1" dur="{D}s" repeatCount="indefinite"/></rect></g>')
    for j, (r, op, dl) in enumerate([(8, 1, 0), (5, .8, D / 3), (5, .8, 2 * D / 3)]):
        o.append(f'<circle r="{r}" fill="#fff" opacity="{op}" filter="url(#pg)"><animateMotion path="M{x0} {y} L{x1} {y}" dur="{D}s" begin="{dl:.2f}s" repeatCount="indefinite"/><animate attributeName="fill" values="{";".join(NE)}" dur="{D}s" begin="{dl:.2f}s" repeatCount="indefinite"/></circle>')
    o.append(f'<circle r="22" fill="#00d4ff" opacity=".22" filter="url(#pg)"><animateMotion path="M{x0} {y} L{x1} {y}" dur="{D}s" repeatCount="indefinite"/><animate attributeName="fill" values="{";".join(NE)}" dur="{D}s" repeatCount="indefinite"/></circle>')
    fb = f"M{x1} {y+82} C{x1} {y+165} {x0} {y+165} {x0} {y+82}"
    o.append(f'<path d="{fb}" fill="none" stroke="url(#pl)" stroke-width="2.5" stroke-dasharray="6 8" filter="url(#pg)"><animate attributeName="stroke-dashoffset" from="0" to="28" dur="1.2s" repeatCount="indefinite"/></path>')
    for j in range(4):
        o.append(f'<circle r="4" fill="{NE[(j*2) % 8]}" filter="url(#pg)"><animateMotion path="{fb}" dur="4s" begin="{j}s" repeatCount="indefinite"/></circle>')
    o.append(f'<text x="{W/2}" y="{y+172}" text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="13" fill="#c084fc" letter-spacing="3">FEEDBACK LOOP · USERS · DATA · NEXT VERSION<animate attributeName="fill" values="#c084fc;#22d3ee;#fbbf24;#c084fc" dur="6s" repeatCount="indefinite"/></text>')
    return wrap(W, H, "".join(o), "Engineering pipeline: idea, research, design, architecture, develop, test, deploy, iterate")

def orbit(sub="ONLY WHAT SHIPS", cap="Technologies that appear in my actual repositories — inner ring: languages · middle: frameworks · outer: services & tools"):
    import random
    random.seed(11)
    W, H = 900, 600; cx, cy = 450, 292
    rings = [(100, ["Swift", "Kotlin", "Python"], 34, 1, -90), (172, ["TypeScript", "JavaScript", "HTML", "FastAPI", "Next.js"], 52, -1, -54), (240, ["Firebase", "Supabase", "SQLite", "Vercel", "Git", "GitHub", "Xcode", "Android Studio"], 80, 1, -68)]
    cols = [CY, GRN, VIO]
    o = [f'<defs><filter id="gl" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
         f'<radialGradient id="cg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{CY}" stop-opacity=".28"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="sw2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CY}" stop-opacity="0"/><stop offset="1" stop-color="{CY}" stop-opacity=".45"/></linearGradient>'
         f'<linearGradient id="sc2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CY}" stop-opacity="0"/><stop offset="1" stop-color="{CY}" stop-opacity=".16"/></linearGradient></defs>']
    o.append(f'<rect width="{W}" height="{H}" rx="14" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/><rect width="{W}" height="{H}" rx="14" fill="url(#grid)" opacity=".5"/><circle cx="{cx}" cy="{cy}" r="300" fill="url(#cg)"><animate attributeName="opacity" values=".6;1;.6" dur="5s" repeatCount="indefinite"/></circle>')
    # data rain
    for i in range(14):
        x = 24 + i * 64 + random.randint(-10, 10)
        ts = "".join(f'<tspan x="{x}" dy="17">{random.choice("01")}</tspan>' for _ in range(8))
        o.append(f'<g opacity="{random.choice([.08,.12,.16])}"><text font-family="{MONO}" font-size="13" fill="{CY}">{ts}<animateTransform attributeName="transform" type="translate" from="0 -160" to="0 {H}" dur="{9+i%5*2}s" begin="-{i*1.7:.1f}s" repeatCount="indefinite"/></text></g>')
    # floating geometric shapes
    shapes = []
    for i in range(16):
        x, y = random.choice([random.randint(20, 150), random.randint(W-150, W-20)]), random.randint(30, H-60)
        s = random.randint(8, 16); col = random.choice([CY, GRN, VIO, AMB]); kind = i % 4
        if kind == 0: sh = f'<polygon points="0,{-s} {s},{s} {-s},{s}" fill="none" stroke="{col}" stroke-width="1.6"/>'
        elif kind == 1: sh = f'<rect x="{-s/2}" y="{-s/2}" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="1.6"/>'
        elif kind == 2: sh = f'<polygon points="0,{-s} {s},0 0,{s} {-s},0" fill="none" stroke="{col}" stroke-width="1.6"/>'
        else: sh = f'<circle r="{s/2}" fill="none" stroke="{col}" stroke-width="1.6"/><circle r="2" fill="{col}"/>'
        shapes.append(f'<g transform="translate({x} {y})" opacity=".55"><g><animateTransform attributeName="transform" type="rotate" from="0" to="{random.choice([360,-360])}" dur="{14+i*2}s" repeatCount="indefinite"/>{sh}</g><animateTransform attributeName="transform" additive="sum" type="translate" values="0 0;0 -14;0 0" dur="{5+i%4}s" repeatCount="indefinite"/></g>')
    o += shapes
    # outer ticks + HUD brackets
    o.append(f'<g transform="translate({cx} {cy})"><circle r="262" fill="none" stroke="{CY}" stroke-opacity=".5" stroke-width="10" stroke-dasharray="1.5 11"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="120s" repeatCount="indefinite"/></circle></g>')
    for (x, y, dx, dy) in [(14, 14, 1, 1), (W-14, 14, -1, 1), (14, H-14, 1, -1), (W-14, H-14, -1, -1)]:
        o.append(f'<path d="M{x} {y+dy*26} V{y} H{x+dx*26}" fill="none" stroke="{CY}" stroke-width="2.5" opacity=".8"><animate attributeName="opacity" values=".4;1;.4" dur="3s" repeatCount="indefinite"/></path>')
    # radar sweep
    o.append(f'<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="7s" repeatCount="indefinite"/><path d="M0 0 L250 -42 A254 254 0 0 1 250 42 Z" fill="url(#sw2)"/></g></g>')
    # core ripples
    for j in range(3):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="50" fill="none" stroke="{CY}" stroke-width="2"><animate attributeName="r" values="50;140" dur="4.5s" begin="{j*1.5}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0" dur="4.5s" begin="{j*1.5}s" repeatCount="indefinite"/></circle>')
    # rings with nodes, links, packets, satellites
    for (r, names, dur, d, a0), c in zip(rings, cols):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-opacity=".4" stroke-dasharray="3 7"/>')
        o.append(f'<g transform="translate({cx} {cy})"><circle r="{r}" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="70 {2*math.pi*r/2-70:.0f}" stroke-linecap="round" opacity=".85"><animateTransform attributeName="transform" type="rotate" from="0" to="{-360*d}" dur="{dur*.35:.1f}s" repeatCount="indefinite"/></circle></g>')
        g = []
        for k, n in enumerate(names):
            a = math.radians(a0 + 360 * k / len(names)); x, y = r * math.cos(a), r * math.sin(a); w = len(n) * 8.4 + 26
            g.append(f'<line x1="0" y1="0" x2="{x:.1f}" y2="{y:.1f}" stroke="{c}" stroke-opacity=".22"/>'
                     f'<circle r="3" fill="#7cecff" filter="url(#gl)"><animateMotion path="M0 0 L{x:.1f} {y:.1f}" dur="{2.4+k%3*.8:.1f}s" begin="{k*.5:.1f}s" repeatCount="indefinite"/></circle>')
            g.append(f'<g transform="translate({x:.1f} {y:.1f})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="{-360*d}" dur="{dur}s" repeatCount="indefinite"/>'
                     f'<rect x="{-w/2:.1f}" y="-14" width="{w:.1f}" height="28" rx="14" fill="#0b1220" stroke="{c}" stroke-opacity=".9" filter="url(#gl)"/>'
                     f'<circle cx="{-w/2+11:.1f}" cy="0" r="3" fill="{c}"><animate attributeName="opacity" values="1;.2;1" dur="{1.6+k*.3:.1f}s" repeatCount="indefinite"/></circle>'
                     f'<text x="6" y="5" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#e2f3ff">{esc(n)}</text></g></g>')
        o.append(f'<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="{360*d}" dur="{dur}s" repeatCount="indefinite"/>{"".join(g)}</g></g>')
        # satellites on counter-rotating orbit
        o.append(f'<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="rotate" from="{random.randint(0,300)}" to="{random.randint(0,300)+(-360*d)}" dur="{dur*.5:.0f}s" repeatCount="indefinite"/><circle cx="{r}" r="4.5" fill="{c}" filter="url(#gl)"/><circle cx="{r}" r="9" fill="none" stroke="{c}" stroke-opacity=".5"><animate attributeName="r" values="5;14;5" dur="2.4s" repeatCount="indefinite"/></circle></g></g>')
    # core
    hx = lambda R: " ".join(f"{cx+R*math.cos(math.radians(60*k-30)):.1f},{cy+R*math.sin(math.radians(60*k-30)):.1f}" for k in range(6))
    o.append(f'<g transform="translate({cx} {cy})"><polygon points="{" ".join(f"{70*math.cos(math.radians(60*k-30)):.1f},{70*math.sin(math.radians(60*k-30)):.1f}" for k in range(6))}" fill="none" stroke="{CY}" stroke-opacity=".6" stroke-dasharray="8 8"><animateTransform attributeName="transform" type="rotate" from="0" to="-360" dur="22s" repeatCount="indefinite"/></polygon></g>')
    o.append(f'<polygon points="{hx(52)}" fill="#0b1220" stroke="url(#ac)" stroke-width="3" filter="url(#gl)"><animate attributeName="stroke-width" values="3;6;3" dur="3s" repeatCount="indefinite"/></polygon>'
             f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="20" fill="{TXT}" letter-spacing="2">STACK</text>'
             f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{MUTE}">{esc(sub)}</text>')
    o.append(f'<rect x="0" y="-60" width="{W}" height="60" fill="url(#sc2)"><animate attributeName="y" from="-60" to="{H}" dur="6s" repeatCount="indefinite"/></rect>')
    o.append(f'<text x="{W/2}" y="{H-16}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{MUTE}">{esc(cap)}</text>')
    return wrap(W, H, "".join(o), "Technology orbit: Swift, Kotlin, Python, TypeScript, JavaScript, HTML, FastAPI, Next.js, Firebase, Supabase, SQLite, Vercel, Git, GitHub, Xcode, Android Studio")
