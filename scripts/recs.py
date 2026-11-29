"""Carrusel animado (SVG + SMIL) con las recomendaciones de LinkedIn: assets/generated/recommendations.svg"""
import base64, io, pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = sorted((ROOT / "assets/recommendations").glob("rec-*.jpg"))
W, H = 1280, 600; CW, CH = 1160, 400; CX, CY = 60, 120; DUR = 5.0


def b64(p):
    from PIL import ImageChops
    im = Image.open(p).convert("RGB"); im = im.crop((6, 0, im.width - 6, im.height))
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).point(lambda v: 255 if v > 18 else 0).getbbox()
    if bb: im = im.crop((max(0, bb[0] - 10), max(0, bb[1] - 10), min(im.width, bb[2] + 10), min(im.height, bb[3] + 10)))
    s = min((CW - 70) / im.width, (CH - 50) / im.height, 1.4); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=82, optimize=True)
    return im.size, base64.b64encode(buf.getvalue()).decode()


def build():
    n = len(SRC); T = n * DUR; f = DUR / T; slides = []; dots = []
    for i, p in enumerate(SRC):
        (w, h), data = b64(p)
        a0 = i * f; a1 = a0 + 0.06 * f; a2 = a0 + 0.92 * f; a3 = a0 + f
        kt = sorted({0, max(0, a0 - 1e-4), a0, a1, a2, min(1, a3), 1})
        def val(k):
            return "1" if a1 <= k <= a2 else ("0" if k <= a0 or k >= a3 else ("0.5"))
        op = ";".join("0" if (k < a0 or k >= a3) else ("1" if a1 <= k <= a2 else ("0" if k == a0 else "1")) for k in kt)
        tx = ";".join(("60 0" if k <= a0 else ("0 0" if k < a3 else "-60 0")) for k in kt)
        kts = ";".join(f"{k:.5f}" for k in kt)
        x = CX + (CW - w) / 2; y = CY + (CH - h) / 2
        slides.append(f'<g opacity="0"><animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{kts}" values="{op}" calcMode="linear"/>'
                      f'<animateTransform attributeName="transform" type="translate" dur="{T}s" repeatCount="indefinite" keyTimes="{kts}" values="{tx}"/>'
                      f'<image x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}" href="data:image/jpeg;base64,{data}"/></g>')
        dx = W / 2 - (n - 1) * 11 + i * 22
        dots.append(f'<circle cx="{dx:.0f}" cy="{CY + CH + 40}" r="5" fill="#1B2B4A"/><circle cx="{dx:.0f}" cy="{CY + CH + 40}" r="5" fill="#00D4FF" opacity="0">'
                    f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="0;{a0:.5f};{a0+1e-4:.5f};{min(1,a3):.5f};{min(1,a3+1e-4):.5f};1" values="0;0;1;1;0;0"/></circle>')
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
<rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" rx="16" fill="#FFFFFF"/>
{''.join(slides)}
<rect x="{CX}" y="{CY}" width="{CW}" height="4" fill="#00D4FF" opacity=".7"><animate attributeName="y" values="{CY};{CY+CH-4};{CY}" dur="6s" repeatCount="indefinite"/></rect>
<path d="M{CX-22} {CY+30}V{CY-22}H{CX+30}M{CX+CW-30} {CY-22}H{CX+CW+22}V{CY+30}M{CX-22} {CY+CH-30}V{CY+CH+22}H{CX+30}M{CX+CW-30} {CY+CH+22}H{CX+CW+22}V{CY+CH-30}" fill="none" stroke="#FFB52E" stroke-width="3"/>
{''.join(dots)}
<rect x="{CX}" y="{H-28}" width="{CW}" height="4" rx="2" fill="#1B2B4A"/><rect x="{CX}" y="{H-28}" width="0" height="4" rx="2" fill="url(#tg)"><animate attributeName="width" values="0;{CW}" dur="{T}s" repeatCount="indefinite"/></rect>
</svg>'''
    out = ROOT / "assets/generated/recommendations.svg"; out.write_text(svg, encoding="utf-8")
    return out


if __name__ == "__main__":
    p = build(); print(p, p.stat().st_size // 1024, "KB")
