"""Capa de efectos común para los SVG del perfil: aurora en movimiento, estrellas, barrido de luz, brillo de neón y borde arcoíris animado."""
import re, random, hashlib

GLOW_CSS = ("<style>text{filter:drop-shadow(0 0 2px rgba(0,212,255,.55)) drop-shadow(0 0 6px rgba(168,85,247,.25))}"
            "</style>")


def layer(W, H, uid, full=True):
    rr = random.Random(uid)
    stars = "".join(f'<circle cx="{rr.uniform(0, W):.0f}" cy="{rr.uniform(0, H):.0f}" r="{rr.choice([0.7, 1, 1.3])}" fill="#fff"><animate attributeName="opacity" values=".08;{rr.uniform(.5, 1):.2f};.08" dur="{rr.uniform(2, 5):.1f}s" begin="{rr.uniform(0, 4):.1f}s" repeatCount="indefinite"/></circle>' for _ in range(int(W * H / 9000) if full else 0))
    k = max(W, H) / 1200
    blobs = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r_ * k:.0f}" fill="{c}" opacity=".2" filter="url(#fxb{uid})"><animate attributeName="cx" values="{x:.0f};{x + dx * k:.0f};{x:.0f}" dur="{d}s" repeatCount="indefinite"/><animate attributeName="cy" values="{y:.0f};{y + dy:.0f};{y:.0f}" dur="{d * 1.3:.0f}s" repeatCount="indefinite"/></circle>'
                    for x, y, r_, c, dx, dy, d in [(W * .15, H * .3, 150, "#7c3aed", 180, H * .15, 14), (W * .82, H * .25, 170, "#00d4ff", -200, H * .2, 17), (W * .55, H * .85, 140, "#f472b6", 120, -H * .2, 19), (W * .3, H * .9, 110, "#fbbf24", 160, -H * .1, 23)]) if full else ""
    defs = (f'<defs><filter id="fxb{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{55 * k:.0f}"/></filter>'
            f'<filter id="fxg{uid}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            f'<linearGradient id="fxr{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#00d4ff"/><stop offset=".33" stop-color="#a855f7"/><stop offset=".66" stop-color="#f472b6"/><stop offset="1" stop-color="#fbbf24"/>'
            f'<animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;-1 0" dur="8s" repeatCount="indefinite"/></linearGradient>'
            f'<linearGradient id="fxs{uid}" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#9eeaff" stop-opacity=".14"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>')
    under = f'<g pointer-events="none">{blobs}{stars}</g>'
    over = (f'<g pointer-events="none"><rect x="-{W * .3:.0f}" y="0" width="{W * .3:.0f}" height="{H}" fill="url(#fxs{uid})"><animate attributeName="x" values="-{W * .3:.0f};{W};{W}" keyTimes="0;.6;1" dur="{6 + (len(uid) % 4)}s" repeatCount="indefinite"/></rect>'
            f'<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="14" fill="none" stroke="url(#fxr{uid})" stroke-width="2.5" filter="url(#fxg{uid})"/></g>')
    return defs, under, over


def glam(svg, name, full=True, css=True):
    if 'data-fx="1"' in svg: return svg
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    if not m: return svg
    W, H = float(m.group(1)), float(m.group(2)); uid = hashlib.md5(name.encode()).hexdigest()[:6]
    defs, under, over = layer(W, H, uid, full)
    head = re.search(r"<svg[^>]*>", svg)
    svg = svg[:head.end()] + defs + (GLOW_CSS if css else "") + svg[head.end():]
    svg = svg.replace("<svg ", '<svg data-fx="1" ', 1)
    # la aurora va justo encima del primer rectángulo de fondo (el que ocupa todo el lienzo)
    bg = re.search(r'<rect[^>]*width="%s"[^>]*height="%s"[^>]*/>' % (re.escape(m.group(1)), re.escape(m.group(2))), svg)
    if bg: svg = svg[:bg.end()] + under + svg[bg.end():]
    else: svg = svg.replace(defs, defs + under, 1)
    i = svg.rfind("</svg>")
    return svg[:i] + over + svg[i:]
