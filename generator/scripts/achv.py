"""Muro de logros animado (arriba del perfil): cifras reales con efecto de contador, neón y movimiento."""
import datetime as _dt, json, pathlib
from xml.sax.saxutils import escape as esc
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
M = json.loads((ROOT / "generator/data/metrics.json").read_text(encoding="utf-8"))
NE = ["#00d4ff", "#34d399", "#a855f7", "#fbbf24", "#f472b6", "#38bdf8", "#fb7185", "#c084fc"]
# (valor, etiqueta, detalle) por idioma — solo datos reales del dueño
L = {
 "en": ("HIGHLIGHTS · REAL NUMBERS", ["YEARS IN NDT", "AIRCRAFT ENGINE INSPECTIONS", "ARGENTINE RADIOGRAPHER ON MIURA 1", "APPS LIVE ON THE APP STORE", "LINKEDIN RECOMMENDATIONS", "COUNTRIES OF NDT WORK", "PODCASTS ON YOUTUBE", "MUSIC ALBUMS"],
        ["since 2007", "SR Technics · Zürich", "PLD Space · Spain's first rocket", "iOS · Swift · SwiftUI", "from teams worldwide", "Argentina · Spain · Switzerland…", "QA/QC careers · LinkedIn", "Bandcamp · 2006 → 2026"]),
 "es": ("LOGROS · CIFRAS REALES", ["AÑOS EN END", "INSPECCIONES DE MOTORES DE AVIÓN", "RADIÓGRAFO ARGENTINO EN EL MIURA 1", "APPS PUBLICADAS EN LA APP STORE", "RECOMENDACIONES EN LINKEDIN", "PAÍSES DE TRABAJO EN END", "PODCASTS EN YOUTUBE", "DISCOS PUBLICADOS"],
        ["desde 2007", "SR Technics · Zúrich", "PLD Space · primer cohete español", "iOS · Swift · SwiftUI", "de equipos de todo el mundo", "Argentina · España · Suiza…", "carreras QA/QC · LinkedIn", "Bandcamp · 2006 → 2026"]),
 "de": ("HIGHLIGHTS · ECHTE ZAHLEN", ["JAHRE IN DER ZFP", "FLUGTRIEBWERK-PRÜFUNGEN", "ARGENTINISCHER RADIOGRAF BEI MIURA 1", "APPS IM APP STORE", "LINKEDIN-EMPFEHLUNGEN", "LÄNDER IN DER ZFP", "PODCASTS AUF YOUTUBE", "MUSIKALBEN"],
        ["seit 2007", "SR Technics · Zürich", "PLD Space · Spaniens erste Rakete", "iOS · Swift · SwiftUI", "von Teams weltweit", "Argentinien · Spanien · Schweiz…", "QA/QC-Karriere · LinkedIn", "Bandcamp · 2006 → 2026"]),
 "it": ("TRAGUARDI · NUMERI REALI", ["ANNI NEI CND", "ISPEZIONI DI MOTORI AERONAUTICI", "RADIOLOGO ARGENTINO SU MIURA 1", "APP SULL'APP STORE", "RACCOMANDAZIONI SU LINKEDIN", "PAESI DI LAVORO NEI CND", "PODCAST SU YOUTUBE", "ALBUM MUSICALI"],
        ["dal 2007", "SR Technics · Zurigo", "PLD Space · primo razzo spagnolo", "iOS · Swift · SwiftUI", "da team di tutto il mondo", "Argentina · Spagna · Svizzera…", "carriere QA/QC · LinkedIn", "Bandcamp · 2006 → 2026"]),
 "fr": ("RÉALISATIONS · CHIFFRES RÉELS", ["ANS EN CND", "INSPECTIONS DE MOTEURS D'AVION", "RADIOGRAPHE ARGENTIN SUR MIURA 1", "APPS SUR L'APP STORE", "RECOMMANDATIONS LINKEDIN", "PAYS DE TRAVAIL EN CND", "PODCASTS SUR YOUTUBE", "ALBUMS DE MUSIQUE"],
        ["depuis 2007", "SR Technics · Zurich", "PLD Space · première fusée espagnole", "iOS · Swift · SwiftUI", "d'équipes du monde entier", "Argentine · Espagne · Suisse…", "carrières QA/QC · LinkedIn", "Bandcamp · 2006 → 2026"]),
 "zh": ("成就 · 真实数据", ["年无损检测经验", "次航空发动机检测", "位在 Miura 1 上的阿根廷射线检测员", "款上架 App Store 的应用", "条 LinkedIn 推荐", "个从事无损检测的国家", "档 YouTube 播客", "张音乐专辑"],
        ["始于 2007 年", "SR Technics · 苏黎世", "PLD Space · 西班牙首枚火箭", "iOS · Swift · SwiftUI", "来自世界各地的团队", "阿根廷 · 西班牙 · 瑞士…", "QA/QC 职业 · LinkedIn", "Bandcamp · 2006 → 2026"]),
 "ar": ("الإنجازات · أرقام حقيقية", ["سنة في الفحص غير الإتلافي", "فحص لمحركات الطائرات", "أول فني تصوير إشعاعي أرجنتيني على Miura 1", "تطبيقات على App Store", "توصية على LinkedIn", "دول عملت فيها بالفحص", "بودكاست على يوتيوب", "ألبومات موسيقية"],
        ["منذ 2007", "SR Technics · زيورخ", "PLD Space · أول صاروخ إسباني", "iOS · Swift · SwiftUI", "من فرق حول العالم", "الأرجنتين · إسبانيا · سويسرا…", "مسارات الجودة · LinkedIn", "Bandcamp · 2006 → 2026"]),
 "pt": ("CONQUISTAS · NÚMEROS REAIS", ["ANOS EM END", "INSPEÇÕES DE MOTORES DE AVIÃO", "RADIOGRAFISTA ARGENTINO NO MIURA 1", "APPS NA APP STORE", "RECOMENDAÇÕES NO LINKEDIN", "PAÍSES DE TRABALHO EM END", "PODCASTS NO YOUTUBE", "ÁLBUNS DE MÚSICA"],
        ["desde 2007", "SR Technics · Zurique", "PLD Space · primeiro foguetão espanhol", "iOS · Swift · SwiftUI", "de equipas de todo o mundo", "Argentina · Espanha · Suíça…", "carreiras QA/QC · LinkedIn", "Bandcamp · 2006 → 2026"]),
 "pl": ("OSIĄGNIĘCIA · PRAWDZIWE LICZBY", ["LAT W BADANIACH NDT", "INSPEKCJI SILNIKÓW LOTNICZYCH", "ARGENTYŃSKI RADIOGRAF PRZY MIURA 1", "APLIKACJI W APP STORE", "REKOMENDACJI NA LINKEDIN", "KRAJE PRACY W NDT", "PODCASTY NA YOUTUBE", "ALBUMÓW MUZYCZNYCH"],
        ["od 2007", "SR Technics · Zurych", "PLD Space · pierwsza hiszpańska rakieta", "iOS · Swift · SwiftUI", "od zespołów z całego świata", "Argentyna · Hiszpania · Szwajcaria…", "kariery QA/QC · LinkedIn", "Bandcamp · 2006 → 2026"]),
 "ru": ("ДОСТИЖЕНИЯ · РЕАЛЬНЫЕ ЦИФРЫ", ["ЛЕТ В НК", "ИНСПЕКЦИЙ АВИАДВИГАТЕЛЕЙ", "АРГЕНТИНСКИЙ РАДИОГРАФ НА MIURA 1", "ПРИЛОЖЕНИЙ В APP STORE", "РЕКОМЕНДАЦИЙ В LINKEDIN", "СТРАНЫ РАБОТЫ В НК", "ПОДКАСТА НА YOUTUBE", "МУЗЫКАЛЬНЫХ АЛЬБОМОВ"],
        ["с 2007 года", "SR Technics · Цюрих", "PLD Space · первая ракета Испании", "iOS · Swift · SwiftUI", "от команд со всего мира", "Аргентина · Испания · Швейцария…", "карьера в QA/QC · LinkedIn", "Bandcamp · 2006 → 2026"]),
}


def svg(lg, n_recs=16, n_albums=6, n_pods=2):
    head, labs, subs = L.get(lg, L["en"])
    years = _dt.date.today().year - M["ndt_since"]
    insp = int(str(M["aircraft_inspections"]).rstrip("+"))
    vals = [(years, "+"), (insp, "+"), (1, "ST" if lg == "en" else ("º" if lg in ("es", "it", "pt") else "")), (M["appstore_apps"], ""), (n_recs, ""), (M["countries_ndt"], ""), (n_pods, ""), (n_albums, "")]
    ico = ["◎", "✈", "🚀", "▣", "★", "◍", "🎙", "♫"]
    W, H = 1200, 470; cw, ch, gx, gy = 270, 170, 20, 22; x0, y0 = (W - 4 * cw - 3 * gx) / 2, 84
    o = [f'<rect width="{W}" height="{H}" rx="16" fill="#050816"/>',
         f'<text x="{W/2}" y="52" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-weight="800" font-size="20" letter-spacing="5" fill="#eaf6ff">{esc(head)}</text>']
    T = 14.0
    for i in range(8):
        r, c = divmod(i, 4); x, y = x0 + c * (cw + gx), y0 + r * (ch + gy); col = NE[i]; v, suf = vals[i]; b = i * 0.18
        o.append(f'<g><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="#0b1220" opacity=".88"/>'
                 f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="70 26" opacity=".95">'
                 f'<animate attributeName="stroke-dashoffset" values="0;-384" dur="{5 + i % 3}s" repeatCount="indefinite"/></rect>'
                 f'<rect x="{x}" y="{y}" width="{cw}" height="4" rx="2" fill="{col}"><animate attributeName="opacity" values=".4;1;.4" dur="{2 + i % 3 * .4:.1f}s" repeatCount="indefinite"/></rect>'
                 f'<circle cx="{x + cw - 30}" cy="{y + 32}" r="16" fill="{col}" opacity=".15"><animate attributeName="r" values="12;19;12" dur="2.6s" begin="{b:.2f}s" repeatCount="indefinite"/></circle>'
                 f'<text x="{x + cw - 30}" y="{y + 39}" text-anchor="middle" font-size="18" fill="{col}">{ico[i]}</text>')
        # contador: valores intermedios que se suceden y se queda en el valor final
        steps = sorted({max(1, round(v * k / 6)) for k in range(1, 7)})
        n = len(steps)
        for j, sv in enumerate(steps):
            t0 = 0.02 + j * 0.03; t1 = t0 + 0.03
            last = j == n - 1
            kt = f"0;{t0:.3f};{t0 + .001:.3f};{(t1 if not last else .93):.3f};{(t1 + .001 if not last else .95):.3f};1"
            vv = "0;0;1;1;0;0"
            o.append(f'<text x="{x + 20}" y="{y + 86}" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-weight="900" font-size="58" fill="{col}" opacity="0">{sv}{suf if last else ""}'
                     f'<animate attributeName="opacity" values="{vv}" keyTimes="{kt}" dur="{T}s" begin="{b:.2f}s" repeatCount="indefinite"/></text>')
        o.append(f'<text x="{x + 20}" y="{y + 122}" font-family="ui-monospace,Menlo,monospace" font-weight="700" font-size="{min(13, 232 / (len(labs[i]) * 0.62)):.1f}" fill="#eaf6ff" letter-spacing="1">{esc(labs[i])}</text>'
                 f'<text x="{x + 20}" y="{y + 146}" font-family="ui-monospace,Menlo,monospace" font-size="{min(12, 232 / (len(subs[i]) * 0.62)):.1f}" fill="{col}">{esc(subs[i])}</text></g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(head)}">{"".join(o)}</svg>'
