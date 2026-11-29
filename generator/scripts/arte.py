"""Podcast «Calidad sin Fronteras» y faceta artística: SVG animados y datos para el README."""
import base64, io, pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
A = ROOT / "assets/arte"
PLAYLIST = "https://www.youtube.com/playlist?list=PLLTu__I_3vco_D_oMGVZWjCX4VOVNlT5o"
CHANNEL = "https://www.youtube.com/@maximilianoarte"
BANDCAMP = "https://maximilianoolmos.bandcamp.com"
EPIS = [("LqQU8lL9cVo", "Bienvenidos al podcast"), ("tbm2Au2-phM", "El sistema no perdona"), ("LBs03kVhX3E", "El filtro invisible"), ("bqtiGF-wUbY", "Ser bueno no es suficiente"),
        ("DbxV1kdkcX8", "El problema no es la experiencia, es la traducción"), ("8Ud7pJu8JDE", "El punto donde todo se decide"), ("jfjj6CJAAYI", "La realidad actual y quién soy dentro del sistema"),
        ("A-QR1WckAmU", "Europa no está cerrada. Está esperando bien posicionado."), ("Y5U0opL1qpg", "Salir de América no es un sueño. Es una estrategia de vida"),
        ("MEayM_h2Mgc", "El error que te elimina antes de empezar"), ("VKhVHCa9CLw", "LinkedIn no es una red social, es un filtro"), ("1dXsgEwB6Tk", "Cómo piensa realmente un recruiter en Europa"),
        ("qfnIHvXez5w", "El sistema completo: de técnico a perfil contratable en Europa")]
PL2 = "https://www.youtube.com/playlist?list=PLLTu__I_3vco_ksX0S0vi3epy0k3z0Q3f"
EPIS2 = [("s_7gWyY3V4Y", "Bienvenidos al podcast"), ("uTpLWKt75jM", "No estás compitiendo contra personas"), ("8zvSU3BcF-c", "RRHH no es tu enemigo"), ("Z932p98EEPU", "El algoritmo de LinkedIn"),
         ("SsHoqOBbo6M", "El error del CV en LinkedIn"), ("RyZgOcynlKw", "Cómo piensa un recruiter"), ("XD_4y-tMzAc", "No eres tu perfil"), ("UFb7yjU502g", "LinkedIn como máquina de oportunidades"),
         ("BoyYYE2Xlc0", "El perfil invisible"), ("beENuJ0eI-E", "Estás cobrando menos de lo que vales… y es tu culpa"), ("f-fUVYm18wo", "Reclutadores: cómo piensan realmente y cómo usarlos a tu favor"),
         ("-LEvWfDCcZQ", "Tu experiencia no vale nada… si no sabes venderla"), ("Pqx5ViGtJ6g", "El error de querer trabajo estable en 2026")]
PODS = [dict(key="podcast", title="CALIDAD SIN FRONTERAS", sub="PODCAST · QA/QC · NDT · EUROPE", cover="podcast/LqQU8lL9cVo.jpg", eps=EPIS, pl=PLAYLIST, ac="#00D4FF", p="pod_p"),
        dict(key="podcast-linkedin", title="LINKEDIN SIN FILTROS", sub="PODCAST · LINKEDIN · RECRUITING", cover="podcast-linkedin/cover.jpg", eps=EPIS2, pl=PL2, ac="#0A66C2", p="pod2_p")]
VIDEOS = [("I5BnKNEUgRc", "video-hermetismo.jpg", "Hermetismo (Instrumental)"), ("8AjqDcd3RjM", "video-recopilacion.jpg", "Recopilación · Official Music Video (full album)")]
DISCOS = [("migrante-2024", "migrante", "MIGRANTE (2024)"), ("alambrando-2025", "alambrando", "ALAMBRANDO (2025)"), ("malabares-2026", "malabares", "MALABARES (2026)"),
          ("les-therians", "les-therians", "LES THERIANS"), ("berlin-buskers-2023", "berlin-buskers", "BERLIN BUSKERS (2023)"), ("unos-reggaes-2022", "unos-reggaes", "UNOS REGGAES (2022)")]


def b64(p, w):
    im = Image.open(p).convert("RGB"); im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=82); return base64.b64encode(b.getvalue()).decode(), im.size


def e(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def podcast_svg(P=None):
    P = P or PODS[0]; EP = P["eps"]; AC = P["ac"] if P["ac"] != "#0A66C2" else "#38A3FF"
    W, H = 1280, 420; img, (iw, ih) = b64(A / P["cover"], 520); n = len(EP); per = 3.0; T = n * per
    rows = []
    for i, (_, t) in enumerate(EP):
        a0 = i / n; a1 = (i + 1) / n; k = f"0;{max(0,a0-1e-4):.5f};{a0:.5f};{a0+0.15/n:.5f};{a1-0.15/n:.5f};{a1:.5f};1"
        rows.append(f'<g opacity="0"><animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{k}" values="0;0;0;1;1;0;0"/>'
                    f'<text x="640" y="200" font-size="18" fill="#FFB52E" letter-spacing="3">EPISODIO {i:02d}</text>'
                    f'<text x="640" y="240" font-size="{26 if len(t) < 44 else 21}" font-weight="800" fill="#fff">{e(t)}</text></g>')
    bars = "".join(f'<rect x="{640 + j * 16}" y="300" width="9" height="40" rx="2" fill="{AC if j % 3 else "#873DFF"}"><animate attributeName="height" values="{8 + (j*7)%30};{40 - (j*5)%26};{8 + (j*7)%30}" dur="{0.8 + (j % 5) * 0.17:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{332 - (j*7)%30};{300 + (j*5)%26};{332 - (j*7)%30}" dur="{0.8 + (j % 5) * 0.17:.2f}s" repeatCount="indefinite"/></rect>' for j in range(36))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="ui-monospace,SFMono-Regular,Menlo,monospace">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#07132D"/><stop offset="1" stop-color="#0B1B3F"/></linearGradient><filter id="gl"><feGaussianBlur stdDeviation="8"/></filter></defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="#00D4FF" stroke-opacity=".45"/>
<rect x="44" y="{(H-ih)//2 - 6}" width="{iw+12}" height="{ih+12}" rx="14" fill="none" stroke="{AC}" stroke-width="6" opacity=".4" filter="url(#gl)"/>
<image x="50" y="{(H-ih)//2}" width="{iw}" height="{ih}" href="data:image/jpeg;base64,{img}"/>
<text x="640" y="80" font-size="30" font-weight="800" fill="{AC}" letter-spacing="2">{P["title"]}</text>
<text x="640" y="112" font-size="16" fill="#8FB8E8" letter-spacing="2">{P["sub"]} · {n} EPISODES</text>
<circle cx="1160" cy="74" r="8" fill="#FF3355"><animate attributeName="opacity" values="1;.2;1" dur="1s" repeatCount="indefinite"/></circle><text x="1176" y="80" font-size="18" font-weight="800" fill="#fff">ON AIR</text>
{''.join(rows)}{bars}
<rect x="640" y="372" width="580" height="4" rx="2" fill="#1B2B4A"/><rect x="640" y="372" width="0" height="4" rx="2" fill="#FFB52E"><animate attributeName="width" values="0;580" dur="{per}s" repeatCount="indefinite"/></rect>
</svg>'''


def vinyl_svg():
    W, H = 1280, 360; cov, _ = b64(A / "disco-migrante.jpg", 300); cov2, _ = b64(A / "disco-alambrando.jpg", 300)
    def disc(cx, img, dur, cid):
        grooves = "".join(f'<circle cx="{cx}" cy="180" r="{r}" fill="none" stroke="#1E2A3A" stroke-width="1"/>' for r in range(70, 150, 6))
        return (f'<g><circle cx="{cx}" cy="180" r="150" fill="#05070C"/>{grooves}<clipPath id="{cid}"><circle cx="{cx}" cy="180" r="66"/></clipPath>'
                f'<g><image x="{cx-66}" y="114" width="132" height="132" href="data:image/jpeg;base64,{img}" clip-path="url(#{cid})"/>'
                f'<path d="M{cx-150} 180A150 150 0 0 1 {cx} 30" fill="none" stroke="#ffffff" stroke-opacity=".12" stroke-width="22"/>'
                f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} 180" to="360 {cx} 180" dur="{dur}s" repeatCount="indefinite"/></g>'
                f'<circle cx="{cx}" cy="180" r="6" fill="#ddd"/></g>')
    eq = "".join(f'<rect x="{530 + j * 14}" y="200" width="8" height="40" rx="2" fill="{["#FFB52E","#FF3355","#873DFF","#00D4FF"][j % 4]}"><animate attributeName="height" values="{6 + (j*11)%34};{38 - (j*7)%30};{6 + (j*11)%34}" dur="{0.7 + (j % 6) * 0.13:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{234 - (j*11)%34};{202 + (j*7)%30};{234 - (j*11)%34}" dur="{0.7 + (j % 6) * 0.13:.2f}s" repeatCount="indefinite"/></rect>' for j in range(16))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="ui-monospace,SFMono-Regular,Menlo,monospace">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#140A26"/><stop offset="1" stop-color="#07132D"/></linearGradient><linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="#FFB52E"/><stop offset="1" stop-color="#FF3355"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="#FFB52E" stroke-opacity=".45"/>
{disc(230, cov, 6, "c1")}{disc(1050, cov2, 7.5, "c2")}
<text x="640" y="110" text-anchor="middle" font-size="40" font-weight="800" fill="url(#tg)" letter-spacing="4">MAXIMILIANO OLMOS</text>
<text x="640" y="150" text-anchor="middle" font-size="17" fill="#E7D7FF" letter-spacing="3">MUSIC · ALBUMS · VIDEOS · 2006 — 2026</text>
{eq}
<text x="640" y="300" text-anchor="middle" font-size="16" fill="#FFB52E" letter-spacing="3">NOW PLAYING · MIGRANTE · ALAMBRANDO</text>
</svg>'''


def build():
    import fx
    cards(); frames()
    for P in PODS: (ROOT / f"assets/generated/{P['key']}.svg").write_text(fx.glam(podcast_svg(P), P["key"]), encoding="utf-8")
    (ROOT / "assets/generated/vinyl.svg").write_text(fx.glam(vinyl_svg(), "vinyl"), encoding="utf-8")


def podcast_md(T):
    out = []
    for P in PODS:
        rows = "\n".join(f"| {i:02d} | [{e(t)}](https://www.youtube.com/watch?v={v}&list={P['pl'].split('list=')[1]}) |" for i, (v, t) in enumerate(P["eps"]))
        out.append(f'<a href="{P["pl"]}"><img src="assets/generated/{P["key"]}.svg" alt="{P["title"].title()}" width="100%"></a>\n\n{T[P["p"]]}\n\n'
                   f'<a href="{P["pl"]}"><img src="https://img.shields.io/badge/YouTube-{T["pod_btn"].replace(" ", "%20")}-FF0033?style=for-the-badge&logo=youtube&logoColor=white&labelColor=0D1117" alt="YouTube"></a>\n\n'
                   f'<details>\n<summary><b>{T["pod_all"]} · {P["title"].title()}</b></summary>\n\n| # | {T["pod_col"]} |\n|---|---|\n{rows}\n\n</details>')
    return "\n\n<br>\n\n".join(out)


# ---------- Tarjetas animadas para vídeos y discos (fondo vivo detrás de cada imagen) ----------
def _card(img_path, title, w_img, h_img, W, H, uid, kind):
    import fx
    data, _ = b64(img_path, w_img * 2 if kind == "video" else w_img)
    defs, under, over = fx.layer(W, H, uid)
    x, y = (W - w_img) // 2, 26
    ring = ""
    if kind == "video":
        cx, cy = x + w_img / 2, y + h_img / 2
        play = (f'<circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="#FF0033" stroke-width="3"><animate attributeName="r" values="40;70" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" dur="1.8s" repeatCount="indefinite"/></circle>'
                f'<circle cx="{cx}" cy="{cy}" r="40" fill="#FF0033" opacity=".92" filter="url(#fxg{uid})"><animate attributeName="r" values="38;42;38" dur="1.8s" repeatCount="indefinite"/></circle>'
                f'<path d="M{cx-12} {cy-18} L{cx-12} {cy+18} L{cx+20} {cy} Z" fill="#fff"/>')
    else:
        play = ""
        ring = (f'<g><rect x="{x-8}" y="{y-8}" width="{w_img+16}" height="{h_img+16}" rx="18" fill="none" stroke="url(#fxr{uid})" stroke-width="5" stroke-dasharray="90 40" filter="url(#fxg{uid})">'
                f'<animate attributeName="stroke-dashoffset" values="0;-520" dur="5s" repeatCount="indefinite"/></rect></g>')
    eq = "".join(f'<rect x="{W/2 - 120 + j*15:.0f}" y="{H-34}" width="9" height="14" rx="2" fill="{["#00d4ff","#a855f7","#f472b6","#fbbf24"][j%4]}"><animate attributeName="height" values="4;{10 + (j*7)%14};4" dur="{0.6 + (j%5)*0.15:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{H-22};{H-32 - (j*7)%14 + 10};{H-22}" dur="{0.6 + (j%5)*0.15:.2f}s" repeatCount="indefinite"/></rect>' for j in range(17))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="ui-monospace,SFMono-Regular,Menlo,monospace">{defs}'
           f'<rect width="{W}" height="{H}" rx="18" fill="#050816"/>{under}'
           f'<clipPath id="ci{uid}"><rect x="{x}" y="{y}" width="{w_img}" height="{h_img}" rx="14"/></clipPath>{ring}'
           f'<rect x="{x-3}" y="{y-3}" width="{w_img+6}" height="{h_img+6}" rx="16" fill="none" stroke="url(#fxr{uid})" stroke-width="3" filter="url(#fxg{uid})"/>'
           f'<image x="{x}" y="{y}" width="{w_img}" height="{h_img}" preserveAspectRatio="xMidYMid slice" clip-path="url(#ci{uid})" href="data:image/jpeg;base64,{data}"/>{play}'
           f'<text x="{W/2}" y="{y+h_img+38}" text-anchor="middle" font-size="{20 if len(title) < 30 else 16}" font-weight="800" fill="url(#fxr{uid})" letter-spacing="1.5" filter="url(#fxg{uid})">{e(title)}</text>'
           f'{eq}{over}</svg>')
    return svg


def cards():
    import hashlib
    out = {}
    for v, f, t in VIDEOS:
        k = f"card-video-{v}"; out[k] = _card(A / f, ("▶ " + t.split(" · ")[0]), 560, 315, 640, 430, hashlib.md5(k.encode()).hexdigest()[:6], "video")
    for slug, f, t in DISCOS:
        k = f"card-disco-{f}"; out[k] = _card(A / f"disco-{f}.jpg", t, 380, 380, 460, 500, hashlib.md5(k.encode()).hexdigest()[:6], "disco")
    for k, s in out.items(): (ROOT / f"assets/generated/{k}.svg").write_text(s, encoding="utf-8")


def arte_md(T):
    vids = " ".join(f'<a href="https://www.youtube.com/watch?v={v}"><img src="assets/generated/card-video-{v}.svg" alt="{e(t)}" width="49%"></a>' for v, f, t in VIDEOS)
    top = " ".join(f'<a href="{BANDCAMP}/album/{s}"><img src="assets/generated/card-disco-{f}.svg" alt="{t}" width="49%"></a>' for s, f, t in DISCOS[:2])
    rest = " ".join(f'<a href="{BANDCAMP}/album/{s}"><img src="assets/generated/card-disco-{f}.svg" alt="{t}" width="24%"></a>' for s, f, t in DISCOS[2:])
    return (f'<img src="assets/generated/vinyl.svg" alt="Maximiliano Olmos — music" width="100%">\n\n{T["art_p"]}\n\n'
            f'<p align="center"><b>{T["art_vid"]}</b></p>\n\n<p align="center">{vids}</p>\n\n<sub>{T["art_note"]}</sub>\n\n'
            f'<p align="center"><b>{T["art_disc"]}</b></p>\n\n<p align="center">{top}</p>\n<p align="center">{rest}</p>\n\n'
            f'<p align="center"><a href="{CHANNEL}"><img src="https://img.shields.io/badge/YouTube-@maximilianoarte-FF0033?style=for-the-badge&logo=youtube&logoColor=white&labelColor=0D1117" alt="YouTube"></a> '
            f'<a href="{BANDCAMP}"><img src="https://img.shields.io/badge/Bandcamp-{T["art_bc"].replace(" ", "%20")}-1DA0C3?style=for-the-badge&logo=bandcamp&logoColor=white&labelColor=0D1117" alt="Bandcamp"></a></p>')


# ---------- Marco con serpiente de neón (arriba y abajo del README) ----------
def snake_path(W, H, ltr, ys, ye, ym, c=22):
    """Tramo del recorrido de la serpiente: baja/sube por un lateral, cruza y sale por el otro lateral."""
    x0, x1 = (2, W - 2) if ltr else (W - 2, 2); d = 1 if ltr else -1
    s0 = 1 if ym > ys else -1; s1 = 1 if ye > ym else -1
    return (f"M{x0} {ys} V{ym - s0 * c} Q{x0} {ym} {x0 + d * c} {ym} H{x1 - d * c} Q{x1} {ym} {x1} {ym + s1 * c} V{ye}")


def frame(ltr=True, ys=54, ye=54, ym=14, H=54, begin=0.0):
    W = 1200; path = snake_path(W, H, ltr, ys, ye, ym)
    D = 9.0; n = 24; cols = ["#34d399", "#22d3ee", "#00d4ff", "#a855f7", "#f472b6"]
    body = "".join(f'<circle r="{max(2.5, 7 - i * 0.2):.1f}" fill="{cols[(i // 5) % 5]}" opacity="{1 - i * 0.028:.2f}" filter="url(#sg)"><animateMotion dur="{D}s" begin="{-(begin + 3) + i * 0.07:.2f}s" repeatCount="indefinite" path="{path}"/></circle>' for i in range(n, 0, -1))
    head = (f'<g filter="url(#sg)"><animateMotion dur="{D}s" begin="{-(begin + 3):.2f}s" repeatCount="indefinite" rotate="auto" path="{path}"/>'
            f'<ellipse rx="11" ry="8" fill="#34d399"/><circle cx="4" cy="-3.5" r="2" fill="#050816"/><circle cx="4" cy="3.5" r="2" fill="#050816"/>'
            f'<path d="M10 0 L17 -2 M10 0 L17 2" stroke="#f472b6" stroke-width="1.6"><animate attributeName="opacity" values="1;0;1" dur=".6s" repeatCount="indefinite"/></path></g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<defs><filter id="sg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            f'<linearGradient id="fr" x1="0" x2="1"><stop offset="0" stop-color="#00d4ff"/><stop offset=".33" stop-color="#a855f7"/><stop offset=".66" stop-color="#f472b6"/><stop offset="1" stop-color="#fbbf24"/>'
            f'<animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;-1 0" dur="8s" repeatCount="indefinite"/></linearGradient></defs>'
            f'<path d="{path}" fill="none" stroke="url(#fr)" stroke-width="3" opacity=".85" filter="url(#sg)"/>'
            f'<path d="{path}" fill="none" stroke="#fff" stroke-width="1" stroke-dasharray="3 14" opacity=".5"><animate attributeName="stroke-dashoffset" values="0;-170" dur="3s" repeatCount="indefinite"/></path>'
            f'{body}{head}</svg>')


def frames(ndiv=8):
    """Recorrido completo en zigzag: arriba (izq→der) → cada separador de sección alterna dirección → abajo cierra el marco."""
    g = ROOT / "assets/generated"
    (g / "frame-top.svg").write_text(frame(True, 54, 54, 14), encoding="utf-8")
    for i in range(ndiv):
        ltr = i % 2 == 1  # el primero viene de la derecha
        (g / f"snake-{i+1:02d}.svg").write_text(frame(ltr, 0, 70, 35, H=70, begin=(i + 1) * 1.2), encoding="utf-8")
    last_ltr = (ndiv % 2 == 1)  # dirección en la que llega al pie
    (g / "frame-bottom.svg").write_text(frame(last_ltr, 0, 0, 40, begin=(ndiv + 1) * 1.2), encoding="utf-8")
