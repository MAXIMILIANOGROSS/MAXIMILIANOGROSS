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


def arte_md(T):
    vids = "".join(f'<td width="50%" align="center"><a href="https://www.youtube.com/watch?v={v}"><img src="assets/arte/{f}" alt="{e(t)}" width="100%"></a><br><b>▶ {e(t)}</b></td>' for v, f, t in VIDEOS)
    def cell(slug, f, t, w): return f'<td align="center" width="{w}"><a href="{BANDCAMP}/album/{slug}"><img src="assets/arte/disco-{f}.jpg" alt="{t}" width="100%"></a><br><sub><b>{t}</b></sub></td>'
    top = "".join(cell(*d, "50%") for d in DISCOS[:2]); rest = "".join(cell(*d, "25%") for d in DISCOS[2:])
    return (f'<img src="assets/generated/vinyl.svg" alt="Maximiliano Olmos — music" width="100%">\n\n{T["art_p"]}\n\n'
            f'<p align="center"><b>{T["art_vid"]}</b></p>\n\n<table><tr>{vids}</tr></table>\n\n<sub>{T["art_note"]}</sub>\n\n'
            f'<p align="center"><b>{T["art_disc"]}</b></p>\n\n<table><tr>{top}</tr></table>\n<table><tr>{rest}</tr></table>\n\n'
            f'<p align="center"><a href="{CHANNEL}"><img src="https://img.shields.io/badge/YouTube-@maximilianoarte-FF0033?style=for-the-badge&logo=youtube&logoColor=white&labelColor=0D1117" alt="YouTube"></a> '
            f'<a href="{BANDCAMP}"><img src="https://img.shields.io/badge/Bandcamp-{T["art_bc"].replace(" ", "%20")}-1DA0C3?style=for-the-badge&logo=bandcamp&logoColor=white&labelColor=0D1117" alt="Bandcamp"></a></p>')
