"""Carrusel animado (SVG + SMIL) con las recomendaciones de LinkedIn: assets/generated/recommendations.svg"""
import base64, io, pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SRC = sorted((ROOT / "assets/recommendations").glob("rec-*.jpg"))
W, H = 1280, 600; CW, CH = 1160, 400; CX, CY = 60, 120; DUR = 5.0


def b64(p):
    from PIL import ImageChops
    im = Image.open(p).convert("RGB"); im = im.crop((6, 0, im.width - 6, im.height))
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).point(lambda v: 255 if v > 18 else 0).getbbox()
    if bb: im = im.crop((max(0, bb[0] - 10), max(0, bb[1] - 10), min(im.width, bb[2] + 10), min(im.height, bb[3] + 10)))
    s = min((CW - 70) / im.width, (CH - 50) / im.height, 1.4); size = (int(im.width * s), int(im.height * s))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=80, optimize=True)  # resolución original: nítido al hacer zoom
    # zonas de lectura: cabecera (foto + nombre) y comentario, separadas por la primera franja blanca
    g = im.convert("L"); px = g.load(); Wd, Hd = g.size
    dark = [sum(1 for x in range(0, Wd, 3) if px[x, y] < 200) for y in range(Hd)]
    hdr = None; run = 0
    for y in range(40, Hd):
        run = run + 1 if dark[y] == 0 else 0
        if run >= 10: hdr = y - run + 1; break
    hdr = hdr or int(Hd * 0.45)
    cnt = [sum(1 for y in range(0, hdr, 2) if px[x, y] < 200) for x in range(Wd)]
    cols = [x for x in range(int(Wd * 0.97)) if cnt[x] >= 3]
    hx = max(cols) if cols else Wd
    # la foto: primer bloque de columnas con contenido a la izquierda
    ax0 = next((x for x in range(Wd) if cnt[x] >= 6), 0); ax1 = ax0
    while ax1 < Wd - 1 and (cnt[ax1 + 1] >= 3 or cnt[min(Wd - 1, ax1 + 4)] >= 3): ax1 += 1
    acx = (ax0 + ax1) / 2; av = max(40, ax1 - ax0)
    z = {k: v * s for k, v in dict(hdr=hdr, hx=hx, av=av, acx=acx, nx=ax1 + 8).items()}
    return size, base64.b64encode(buf.getvalue()).decode(), z


def build():
    """Cada recomendación: vista completa → la cámara hace zoom y lee de izquierda a derecha, franja a franja → vuelve a la vista completa."""
    EASE = "0.45 0 0.25 1"
    slides_d = [b64(p) for p in SRC]; plans = []; t = 0.0
    for (w, h), data, z in slides_d:
        x0, y0 = CX + (CW - w) / 2, CY + (CH - h) / 2; ov = (x0, y0, 1.0)
        def cam(qx, qy, k): return (CX - k * qx, CY - k * qy, k)
        def cen(px_, py_, k): return cam(px_ - CW / k / 2, py_ - CH / k / 2, k)
        hdr, hx, av, acx, nx = z["hdr"], z["hx"], z["av"], z["acx"], z["nx"]
        ev = [(t, ov, 0), (t + 0.4, ov, 1), (t + 1.4, ov, 1)]; c = t + 1.4
        # 1) la foto de la persona
        Zp = min(3.2, CH / (av * 1.5)); c += 1.0; ev.append((c, cen(acx, hdr / 2, Zp), 1)); c += 1.5; ev.append((c, cen(acx, hdr / 2, Zp), 1))
        # 2) el nombre, el cargo y la fecha, de izquierda a derecha
        Zn = min(2.4, CH / (hdr * 1.15)); vwn = CW / Zn
        c += 0.9; ev.append((c, cam(nx - 14, hdr / 2 - CH / Zn / 2, Zn), 1))
        if hx - nx > vwn - 20: c += max(1.8, (hx - nx - vwn + 30) * 0.006 * Zn); ev.append((c, cam(hx - vwn + 16, hdr / 2 - CH / Zn / 2, Zn), 1))
        c += 0.6; ev.append((ev[-1][0] + 0.6, ev[-1][1], 1)); c = ev[-1][0]
        # 3) el comentario, franja a franja, de izquierda a derecha
        Zc = 1.9; vw, vh = CW / Zc, CH / Zc; top, bot = hdr, h; body = bot - top
        qys = [top + (body - vh) / 2] if body <= vh else [top + i * (body - vh) / max(1, -(-int(body) // int(vh * 0.85)) - 1) for i in range(-(-int(body) // int(vh * 0.85)))]
        if body > vh and len(qys) == 1: qys = [top, bot - vh]
        qx_end = max(0, w - vw + 10)
        for i, qy in enumerate(qys):
            c += 0.9 if i == 0 else 0.7; ev.append((c, cam(-8, qy, Zc), 1))
            c += max(2.8, 0.0035 * w * Zc); ev.append((c, cam(qx_end, qy, Zc), 1))
        # 4) se aleja
        c += 1.0; ev.append((c, ov, 1)); c += 0.7; ev.append((c, ov, 1)); c += 0.4; ev.append((c, ov, 0))
        plans.append((w, h, data, ev)); t = c
    T = t; slides = []; dots = []; n = len(plans)
    for i, (w, h, data, ev) in enumerate(plans):
        ov = ev[0][1]; pts = []
        if ev[0][0] > 0: pts.append((0, ov, 0)); pts.append((ev[0][0] - 0.01, ov, 0))
        pts += ev
        if ev[-1][0] < T: pts.append((T, ov, 0))
        kt = ";".join(f"{p[0] / T:.6f}" for p in pts)
        tr = ";".join(f"{p[1][0]:.1f} {p[1][1]:.1f}" for p in pts); sc = ";".join(f"{p[1][2]:.3f}" for p in pts); op = ";".join(str(p[2]) for p in pts)
        ks = ";".join([EASE] * (len(pts) - 1))
        a = f'dur="{T:.2f}s" repeatCount="indefinite" keyTimes="{kt}"'
        slides.append(f'<g opacity="0"><animate attributeName="opacity" {a} values="{op}"/>'
                      f'<g><animateTransform attributeName="transform" type="translate" {a} values="{tr}" calcMode="spline" keySplines="{ks}"/>'
                      f'<animateTransform attributeName="transform" type="scale" additive="sum" {a} values="{sc}" calcMode="spline" keySplines="{ks}"/>'
                      f'<image x="0" y="0" width="{w}" height="{h}" href="data:image/jpeg;base64,{data}"/></g></g>')
        s0, s1 = ev[0][0] / T, ev[-1][0] / T
        dx = W / 2 - (n - 1) * 11 + i * 22
        dots.append(f'<circle cx="{dx:.0f}" cy="{CY + CH + 40}" r="5" fill="#1B2B4A"/><circle cx="{dx:.0f}" cy="{CY + CH + 40}" r="5" fill="#00D4FF" opacity="0">'
                    f'<animate attributeName="opacity" dur="{T:.2f}s" repeatCount="indefinite" keyTimes="0;{max(0, s0 - 1e-5):.6f};{s0:.6f};{s1:.6f};{min(1, s1 + 1e-5):.6f};1" values="0;0;1;1;0;0"/></circle>')
    lens = f'<g opacity=".9"><rect x="{CX + 14}" y="{CY + 12}" width="150" height="26" rx="6" fill="#07132D"/><circle cx="{CX + 30}" cy="{CY + 25}" r="5" fill="#FF4D4D"><animate attributeName="opacity" values="1;.2;1" dur="1s" repeatCount="indefinite"/></circle><text x="{CX + 42}" y="{CY + 30}" font-size="14" fill="#00D4FF" letter-spacing="2">READING</text></g>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="ui-monospace,SFMono-Regular,Menlo,monospace">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07132D"/><stop offset="1" stop-color="#0B1B3F"/></linearGradient>
<linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="#00D4FF"/><stop offset=".55" stop-color="#873DFF"/><stop offset="1" stop-color="#FFB52E"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#12305A" stroke-width="1"/></pattern></defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/><rect width="{W}" height="{H}" rx="18" fill="url(#grid)" opacity=".5"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="#00D4FF" stroke-opacity=".5"/>
<text x="60" y="62" font-size="26" font-weight="800" fill="url(#tg)" letter-spacing="3">LINKEDIN · RECOMMENDATIONS</text>
<text x="60" y="92" font-size="15" fill="#8FB8E8" letter-spacing="2">ES · EN · DE · 中文 — ARGENTINA · SPAIN · SWITZERLAND · AEROSPACE · NDT · QA/QC</text>
<g><circle cx="{W-250}" cy="56" r="7" fill="#FF4D4D"><animate attributeName="opacity" values="1;.2;1" dur="1.2s" repeatCount="indefinite"/></circle><text x="{W-234}" y="62" font-size="18" fill="#fff" font-weight="700">{n} · LINKEDIN</text></g>
<rect x="{CX-10}" y="{CY-10}" width="{CW+20}" height="{CH+20}" rx="22" fill="none" stroke="#00D4FF" stroke-width="6" opacity=".35" filter="url(#gl)"/>
<clipPath id="card"><rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" rx="16"/></clipPath>
<rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" rx="16" fill="#FFFFFF"/>
<g clip-path="url(#card)">{''.join(slides)}</g>{lens}
<rect x="{CX}" y="{CY}" width="{CW}" height="4" fill="#00D4FF" opacity=".7"><animate attributeName="y" values="{CY};{CY+CH-4};{CY}" dur="6s" repeatCount="indefinite"/></rect>
<path d="M{CX-22} {CY+30}V{CY-22}H{CX+30}M{CX+CW-30} {CY-22}H{CX+CW+22}V{CY+30}M{CX-22} {CY+CH-30}V{CY+CH+22}H{CX+30}M{CX+CW-30} {CY+CH+22}H{CX+CW+22}V{CY+CH-30}" fill="none" stroke="#FFB52E" stroke-width="3"/>
{''.join(dots)}
<rect x="{CX}" y="{H-28}" width="{CW}" height="4" rx="2" fill="#1B2B4A"/><rect x="{CX}" y="{H-28}" width="0" height="4" rx="2" fill="url(#tg)"><animate attributeName="width" values="0;{CW}" dur="{T:.2f}s" repeatCount="indefinite"/></rect>
</svg>'''
    out = ROOT / "assets/generated/recommendations.svg"; out.write_text(svg, encoding="utf-8")
    return out


if __name__ == "__main__":
    p = build(); print(p, p.stat().st_size // 1024, "KB")
