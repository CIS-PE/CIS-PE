"""Gera os SVGs animados do perfil do CIS-PE no GitHub (claro e escuro).

Uso, a partir da raiz do repositório:
    pip install uharfbuzz fonttools
    INTER_DIR=/caminho/para/fonte-inter python ferramentas/gerar_svgs.py assets

Os textos e números ficam nas funções banner(), numeros(), fluxo() e ciclo().
A fonte Inter (licença OFL) é baixada em https://rsms.me/inter/ — use os
arquivos .otf (Inter-*.otf e InterDisplay-*.otf).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from svgtext import text as T, measure, begin_doc, defs as glyph_defs

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
os.makedirs(OUT, exist_ok=True)

G, Y, R, B = "#07af50", "#ffb511", "#c84746", "#3155a4"

THEMES = {
    "light": dict(
        bg0="#ffffff", bg1="#eaf0fb", card="#f6f8fa", cardb="#d0d7de", ink="#1f2328",
        ink2="#59636e", ink3="#818b98", title="#1d3a8a", chip="#ffffff", grid="#c3cfe4",
        blueT="#2a4a95", bronze="#a8672e", prata="#7d8896", ouro="#c7920a",
        hl=0.55, base=0.22, glow=0.75, onB="#ffffff", red=R, green="#079a47",
    ),
    "dark": dict(
        bg0="#0d1117", bg1="#15223f", card="#161b22", cardb="#30363d", ink="#e6edf3",
        ink2="#9aa3ad", ink3="#6e7681", title="#ffffff", chip="#0d1117", grid="#243250",
        blueT="#86a6f5", bronze="#d08a4c", prata="#aab5c3", ouro="#f0b429",
        hl=0.45, base=0.28, glow=0.45, onB="#ffffff", red="#e06766", green="#2fc76f",
    ),
}

SUN = ("m 162.68448,114.40571 4.84266,15.156 8.6,-13.38667 0.75334,15.89334 11.772,-10.704 "
       "-3.38534,15.54533 14.14134,-7.292 -7.29334,14.14133 15.54667,-3.38533 -10.704,11.772 "
       "15.89333,0.75467 -13.38666,8.59866 15.156,4.84267 -15.156,4.84133 13.38666,8.6 -15.89333,0.75467 "
       "10.704,11.772 -15.54667,-3.38534 7.29334,14.14134 -14.14134,-7.29334 3.38534,15.54667 -11.772,-10.704 "
       "-0.75334,15.89333 -8.6,-13.38666 -4.84266,15.156 -4.84134,-15.156 -8.60133,13.38666 -0.75333,-15.89333 "
       "-11.772,10.704 3.38533,-15.54667 -14.14133,7.29334 7.29333,-14.14134 -15.54666,3.38534 10.70399,-11.772 "
       "-15.89333,-0.75467 13.388,-8.6 -15.15733,-4.84133 15.15733,-4.84267 -13.388,-8.59866 15.89333,-0.75467 "
       "-10.70399,-11.772 15.54666,3.38533 -7.29333,-14.14133 14.14133,7.292 -3.38533,-15.54533 11.772,10.704 "
       "0.75333,-15.89334 8.60133,13.38667 z")

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def svg_open(w, h, label):
    begin_doc()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}"><title>{label}</title>')


def write(name, s):
    s = s.replace("</svg>", glyph_defs() + "</svg>") if s.count("</svg>") == 1 else s
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(s)


# ---------------------------------------------------------------- banner
def banner(mode):
    c = THEMES[mode]
    W, H = 1200, 400
    cx, cy, s = 235, 200, 2.05
    out = [svg_open(W, H, "CIS-PE · Centro de Inteligência em Saúde de Pernambuco — "
                         "Dados que viram decisão para a saúde de Pernambuco")]
    out.append(f"""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg0']}"/><stop offset="1" stop-color="{c['bg1']}"/></linearGradient>
<radialGradient id="halo" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{Y}" stop-opacity="{c['glow'] * 0.55:.2f}"/><stop offset="1" stop-color="{Y}" stop-opacity="0"/></radialGradient>
<radialGradient id="cglow" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#ffe39a" stop-opacity=".9"/><stop offset="100%" stop-color="{Y}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="{c['grid']}"/></pattern>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".55" stop-color="#fff" stop-opacity=".15"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
<linearGradient id="pulse" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="1160" y2="0"><stop offset="0" stop-color="{G}"/><stop offset=".35" stop-color="{Y}"/><stop offset=".68" stop-color="{R}"/><stop offset="1" stop-color="{B}"/></linearGradient>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="22"/></clipPath>
</defs>""")
    out.append(f"""<style>
.sq{{transform-box:fill-box;transform-origin:center;animation:pop .8s cubic-bezier(.2,.9,.25,1.25) backwards}}
.g{{animation-delay:.10s}}.y{{animation-delay:.25s}}.r{{animation-delay:.40s}}.b{{animation-delay:.55s}}
.sun{{transform-box:fill-box;transform-origin:center;animation:spin 36s linear infinite, popc .9s .8s cubic-bezier(.2,.9,.25,1.3) backwards}}
.core{{transform-box:fill-box;transform-origin:center;animation:popc .9s .7s cubic-bezier(.2,.9,.25,1.3) backwards}}
.glow{{transform-box:fill-box;transform-origin:center;animation:breathe 4s ease-in-out infinite}}
.orbit{{transform-origin:{cx}px {cy}px;animation:spin 48s linear infinite}}
.orbit2{{transform-origin:{cx}px {cy}px;animation:spin 70s linear infinite reverse}}
.rise{{animation:rise .9s cubic-bezier(.2,.8,.2,1) backwards}}
.d1{{animation-delay:.35s}}.d2{{animation-delay:.5s}}.d3{{animation-delay:.65s}}.d4{{animation-delay:.8s}}.d5{{animation-delay:.95s}}
.hl{{transform-box:fill-box;transform-origin:left center;animation:grow .9s 1.4s cubic-bezier(.6,0,.2,1) backwards}}
.comet{{stroke-dasharray:150 1300;animation:run 5.5s linear infinite}}
@keyframes pop{{from{{transform:scale(0);opacity:0}}}}
@keyframes popc{{from{{transform:scale(0) rotate(-90deg);opacity:0}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes breathe{{50%{{transform:scale(1.12);opacity:.75}}}}
@keyframes rise{{from{{transform:translateY(16px);opacity:0}}}}
@keyframes grow{{from{{transform:scaleX(0)}}}}
@keyframes run{{from{{stroke-dashoffset:150}}to{{stroke-dashoffset:-1150}}}}
{REDUCED}
</style>""")
    out.append('<g clip-path="url(#clip)">')
    out.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    out.append(f'<rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#m)"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="200" fill="url(#halo)"/>')
    # orbits
    out.append(f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="{c["grid"]}" stroke-width="1.5" stroke-dasharray="2 9"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="182" fill="none" stroke="{c["grid"]}" stroke-width="1" stroke-dasharray="1 14" opacity=".8"/>')
    out.append(f'<g class="orbit"><circle cx="{cx}" cy="{cy - 150}" r="6" fill="{G}"/><circle cx="{cx + 150}" cy="{cy}" r="6" fill="{R}"/>'
               f'<circle cx="{cx}" cy="{cy + 150}" r="6" fill="{B}"/><circle cx="{cx - 150}" cy="{cy}" r="6" fill="{Y}"/></g>')
    out.append(f'<g class="orbit2"><circle cx="{cx + 129}" cy="{cy - 129}" r="3.5" fill="{c["ink3"]}"/>'
               f'<circle cx="{cx - 129}" cy="{cy + 129}" r="3.5" fill="{c["ink3"]}"/></g>')
    # icon
    tx, ty = cx - 60 * s, cy - 60 * s
    out.append(f'<g transform="translate({tx:.1f} {ty:.1f}) scale({s})">'
               f'<rect class="sq g" x="42" y="4" width="36" height="36" rx="6" fill="{G}"/>'
               f'<rect class="sq y" x="4" y="42" width="36" height="36" rx="6" fill="{Y}"/>'
               f'<rect class="sq r" x="80" y="42" width="36" height="36" rx="6" fill="{R}"/>'
               f'<rect class="sq b" x="42" y="80" width="36" height="36" rx="6" fill="{B}"/>'
               f'<circle class="glow" cx="60" cy="60" r="27" fill="url(#cglow)"/>'
               f'<circle class="core" cx="60" cy="60" r="17.5" fill="#ffffff"/>'
               f'<g transform="translate(60 60) scale(0.29) translate(-162.7 -166.3)"><path class="sun" d="{SUN}" fill="{Y}"/></g>'
               f'</g>')
    # text block
    x0 = 470
    out.append(T("SECRETARIA ESTADUAL DE SAÚDE DE PERNAMBUCO", x0 + 2, 98, "tsemi", 14, c["ink3"], tracking=2.4,
                 cls="rise d1"))
    out.append(T("CIS-PE", x0 - 4, 198, "black", 108, c["title"], tracking=-1.5, cls="rise d2"))
    out.append(T("Centro de Inteligência em Saúde de Pernambuco", x0, 244, "semi", 29.5, c["ink"], cls="rise d3"))
    # tagline with highlighted word
    seg1, seg2, seg3 = "Dados que viram ", "decisão", " para a saúde de Pernambuco."
    w1 = measure(seg1, "reg", 22)
    w2 = measure(seg2, "tsemi", 22)
    out.append(f'<g class="rise d4"><rect class="hl" x="{x0 + w1 - 2:.1f}" y="275" width="{w2 + 4:.1f}" height="11" rx="3" '
               f'fill="{Y}" opacity="{c["hl"]}"/>')
    out.append(T(seg1, x0, 284, "reg", 22, c["ink2"]))
    out.append(T(seg2, x0 + w1, 284, "tsemi", 22, c["ink"]))
    out.append(T(seg3, x0 + w1 + w2, 284, "reg", 22, c["ink2"]) + "</g>")
    # pills
    px = x0
    out.append('<g class="rise d5">')
    for label, col in (("INTEGRA", G), ("ANALISA", B), ("DECIDE", R)):
        tw = measure(label, "tsemi", 13.5, 1.6)
        pw = tw + 46
        out.append(f'<rect x="{px}" y="308" width="{pw:.1f}" height="34" rx="17" fill="{c["chip"]}" stroke="{c["cardb"]}"/>')
        out.append(f'<circle cx="{px + 18}" cy="325" r="5.5" fill="{col}"/>')
        out.append(T(label, px + 31, 330, "tsemi", 13.5, c["ink"], tracking=1.6))
        px += pw + 10
    out.append("</g>")
    # heartbeat line
    def beat(x):
        return (f"H{x} l9 0 l6 -7 l6 7 l9 0 l5 9 l8 -36 l8 44 l6 -17 l9 0 l12 -8 l12 8 ")
    d = "M40 372 " + beat(300) + beat(660) + beat(1000) + "H1160"
    out.append(f'<path d="{d}" fill="none" stroke="{c["ink3"]}" stroke-opacity="{c["base"]}" stroke-width="2" '
               f'stroke-linejoin="round" stroke-linecap="round"/>')
    out.append(f'<path class="comet" pathLength="1000" d="{d}" fill="none" stroke="url(#pulse)" stroke-width="3" '
               f'stroke-linejoin="round" stroke-linecap="round"/>')
    out.append("</g>")
    out.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="21.5" fill="none" stroke="{c["cardb"]}"/>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- numbers
def numeros(mode):
    c = THEMES[mode]
    W, H = 1200, 196
    tiles = [
        ("185", "municípios acompanhados", "em 12 regiões de saúde (GERES)", G),
        ("14", "painéis sob governança", "9 deles já em produção", B),
        ("13", "bases no catálogo", "11 já publicadas na plataforma", Y),
        ("4,4 mi", "atendimentos analisados", "em 2026 · Vigilância Sindrômica", R),
    ]
    out = [svg_open(W, H, "185 municípios em 12 GERES · 14 painéis sob governança, 9 em produção · "
                         "13 bases no catálogo, 11 publicadas · 4,4 milhões de atendimentos analisados em 2026")]
    out.append(f"""<style>
.t{{animation:rise .8s cubic-bezier(.2,.8,.2,1) backwards}}
.bar{{transform-box:fill-box;transform-origin:left center;animation:grow 1s cubic-bezier(.6,0,.2,1) backwards}}
@keyframes rise{{from{{transform:translateY(14px);opacity:0}}}}
@keyframes grow{{from{{transform:scaleX(0)}}}}
{REDUCED}
</style>""")
    tw, gap = 285, 20
    for i, (num, l1, l2, col) in enumerate(tiles):
        x = i * (tw + gap)
        dly = 0.1 + i * 0.15
        out.append(f'<g class="t" style="animation-delay:{dly:.2f}s">')
        out.append(f'<rect x="{x + .5}" y="10.5" width="{tw - 1}" height="{H - 21}" rx="16" fill="{c["card"]}" stroke="{c["cardb"]}"/>')
        out.append(f'<rect class="bar" style="animation-delay:{dly + .3:.2f}s" x="{x + 26}" y="34" width="52" height="5" rx="2.5" fill="{col}"/>')
        out.append(T(num, x + 24, 104, "bold", 56, c["ink"], tracking=-0.5))
        out.append(T(l1, x + 26, 138, "semi", 19, c["ink"]))
        out.append(T(l2, x + 26, 163, "reg", 15.5, c["ink2"]))
        out.append("</g>")
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- pipeline
def fluxo(mode):
    c = THEMES[mode]
    W, H = 1200, 470
    cw, gap = 258, 56
    xs = [i * (cw + gap) for i in range(4)]
    top, bot = 14, 456
    out = [svg_open(W, H, "Do dado à decisão: fontes de saúde entram na plataforma CIS-PE, passam pelas camadas "
                         "Bronze, Prata e Ouro e viram painéis, índices, alertas e notas técnicas para o Gabinete, "
                         "as Secretarias Executivas, as 12 GERES, a vigilância e a SEPLAG")]
    out.append(f"""<style>
.col{{animation:rise .8s cubic-bezier(.2,.8,.2,1) backwards}}
.chev{{animation:nudge 1.6s ease-in-out infinite}}
@keyframes rise{{from{{transform:translateY(14px);opacity:0}}}}
@keyframes nudge{{50%{{transform:translateY(3px);opacity:.55}}}}
{REDUCED}
</style>""")
    heads = [("1", "Fontes", "sistemas de saúde", G), ("2", "Plataforma CIS-PE", "tratamento em 3 camadas", B),
             ("3", "Produtos", "inteligência pronta", Y), ("4", "Decisão", "quem usa", R)]
    for i, (n, t1, t2, col) in enumerate(heads):
        x = xs[i]
        out.append(f'<g class="col" style="animation-delay:{0.1 + i * 0.18:.2f}s">')
        out.append(f'<rect x="{x + .5}" y="{top + .5}" width="{cw - 1}" height="{bot - top - 1}" rx="18" fill="{c["card"]}" stroke="{c["cardb"]}"/>')
        out.append(f'<circle cx="{x + 38}" cy="{top + 44}" r="16" fill="{col}"/>')
        numcol = "#1f2328" if col == Y else "#ffffff"
        out.append(T(n, x + 38, top + 50.5, "bold", 17, numcol, anchor="middle"))
        out.append(T(t1, x + 64, top + 43, "semi", 19.5, c["ink"]))
        out.append(T(t2, x + 64, top + 64, "reg", 14.5, c["ink2"]))
        out.append(f'<line x1="{x + 20}" y1="{top + 86}" x2="{x + cw - 20}" y2="{top + 86}" stroke="{c["cardb"]}"/>')
        # --- column bodies
        if i == 0:
            chips = ["REDS", "Hospitais (MV)", "SIM", "SINASC", "SINAN", "SIH · SIA", "IBGE", "Gestão hospitalar"]
            pend = ["GAL / LACEN", "Agentes digitais"]
            cx0, cy0 = x + 20, top + 106
            px, py = cx0, cy0
            for lab in chips:
                w = measure(lab, "med", 15.5) + 26
                if px + w > x + cw - 20:
                    px, py = cx0, py + 44
                out.append(f'<rect x="{px}" y="{py}" width="{w:.1f}" height="34" rx="17" fill="{c["chip"]}" stroke="{c["cardb"]}"/>')
                out.append(T(lab, px + 13, py + 22.5, "med", 15.5, c["ink"]))
                px += w + 8
            py += 58
            out.append(T("em integração", cx0, py, "tsemi", 13.5, c["ink3"], tracking=1.2))
            px, py = cx0, py + 12
            for lab in pend:
                w = measure(lab, "med", 15.5) + 26
                if px + w > x + cw - 20:
                    px, py = cx0, py + 44
                out.append(f'<rect x="{px}" y="{py}" width="{w:.1f}" height="34" rx="17" fill="none" stroke="{c["ink3"]}" stroke-dasharray="4 4"/>')
                out.append(T(lab, px + 13, py + 22.5, "med", 15.5, c["ink2"]))
                px += w + 8
        elif i == 1:
            layers = [("Bronze", "dado bruto", "cópia fiel das fontes", c["bronze"]),
                      ("Prata", "dado tratado", "limpeza e padronização", c["prata"]),
                      ("Ouro", "dado pronto", "indicadores para decisão", c["ouro"])]
            ly = top + 104
            for j, (nm, sub, desc, lc) in enumerate(layers):
                out.append(f'<rect x="{x + 18}" y="{ly}" width="{cw - 36}" height="84" rx="13" fill="{c["chip"]}" stroke="{c["cardb"]}"/>')
                out.append(f'<rect x="{x + 18}" y="{ly}" width="8" height="84" rx="4" fill="{lc}"/>')
                tw1 = measure(nm, "semi", 19)
                out.append(T(nm, x + 40, ly + 34, "semi", 19, lc))
                out.append(T("· " + sub, x + 46 + tw1, ly + 34, "semi", 17, c["ink"]))
                out.append(T(desc, x + 40, ly + 60, "reg", 16, c["ink2"]))
                if j < 2:
                    ax, ay = x + cw / 2, ly + 92
                    out.append(f'<path class="chev" style="animation-delay:{j * .4:.1f}s" d="M{ax - 7} {ay} l7 6 l7 -6" fill="none" '
                               f'stroke="{c["ink3"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')
                ly += 104
            out.append(T("LGPD em todo o tratamento", x + cw / 2, bot - 18, "med", 14.5, c["ink3"], anchor="middle"))
        elif i == 2:
            items = [("Painéis", "no Power BI do Estado", "bars"), ("Índices e alertas", "ranqueiam municípios", "alert"),
                     ("Notas técnicas", "e estudos para a gestão", "doc")]
            iy = top + 108
            for nm, desc, ico in items:
                bx, by = x + 18, iy
                out.append(f'<rect x="{bx}" y="{by}" width="44" height="44" rx="11" fill="{Y}" fill-opacity=".18"/>')
                ic = c["ink"]
                if ico == "bars":
                    out.append(f'<rect x="{bx + 11}" y="{by + 23}" width="5" height="11" rx="1.5" fill="{ic}"/>'
                               f'<rect x="{bx + 19.5}" y="{by + 15}" width="5" height="19" rx="1.5" fill="{ic}"/>'
                               f'<rect x="{bx + 28}" y="{by + 19}" width="5" height="15" rx="1.5" fill="{ic}"/>')
                elif ico == "alert":
                    out.append(f'<path d="M{bx + 22} {by + 10} L{bx + 34} {by + 32} H{bx + 10} Z" fill="none" stroke="{ic}" '
                               f'stroke-width="2.4" stroke-linejoin="round"/>'
                               f'<rect x="{bx + 20.8}" y="{by + 17}" width="2.4" height="8" rx="1.2" fill="{ic}"/>'
                               f'<circle cx="{bx + 22}" cy="{by + 28.5}" r="1.5" fill="{ic}"/>')
                else:
                    out.append(f'<rect x="{bx + 13}" y="{by + 10}" width="18" height="24" rx="3" fill="none" stroke="{ic}" stroke-width="2.2"/>'
                               f'<path d="M{bx + 17} {by + 17} h10 M{bx + 17} {by + 22} h10 M{bx + 17} {by + 27} h6" stroke="{ic}" '
                               f'stroke-width="2" stroke-linecap="round"/>')
                out.append(T(nm, x + 74, iy + 19, "semi", 18, c["ink"]))
                out.append(T(desc, x + 74, iy + 41, "reg", 14.5, c["ink2"]))
                iy += 78
            out.append(f'<rect x="{x + 20}" y="{bot - 72}" width="{cw - 40}" height="50" rx="12" fill="{B}" fill-opacity=".12"/>')
            out.append(T("14 painéis", x + cw / 2, bot - 51, "bold", 17, c["blueT"], anchor="middle"))
            out.append(T("9 em produção", x + cw / 2, bot - 31, "med", 14.5, c["ink2"], anchor="middle"))
        else:
            users = [("Gabinete e Secretarias", "Executivas da SES-PE"), ("12 GERES", "e gestões municipais"),
                     ("Vigilância e", "salas de situação"), ("SEPLAG", "monitoramento de governo")]
            uy = top + 104
            for nm, desc in users:
                out.append(f'<circle cx="{x + 29}" cy="{uy + 15}" r="6" fill="none" stroke="{c["red"]}" stroke-width="2.5"/>')
                out.append(T(nm, x + 45, uy + 21, "semi", 17.5, c["ink"]))
                out.append(T(desc, x + 45, uy + 43, "reg", 15, c["ink2"]))
                uy += 76
        out.append("</g>")
    # connectors with flowing dots
    ymid = 238
    for i in range(3):
        x1 = xs[i] + cw + 6
        x2 = xs[i + 1] - 6
        col = [B, Y, R][i]
        out.append(f'<path d="M{x1} {ymid} H{x2 - 2}" stroke="{c["cardb"]}" stroke-width="2.5"/>')
        out.append(f'<path d="M{x2 - 9} {ymid - 7} l8 7 l-8 7" fill="none" stroke="{c["ink3"]}" stroke-width="2.5" '
                   f'stroke-linecap="round" stroke-linejoin="round"/>')
        for k in range(3):
            out.append(f'<circle r="4" fill="{col}"><animateMotion dur="1.8s" begin="{-k * 0.6:.1f}s" repeatCount="indefinite" '
                       f'path="M{x1} {ymid} H{x2 - 10}"/><animate attributeName="opacity" values="0;1;1;0" dur="1.8s" '
                       f'begin="{-k * 0.6:.1f}s" repeatCount="indefinite"/></circle>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- lifecycle
def ciclo(mode):
    c = THEMES[mode]
    W, H = 1200, 262
    phases = [("Concepção", "o problema, quem", "demanda e para quê", B),
              ("Requisitos", "perguntas, indicadores", "e fontes", B),
              ("Modelagem", "modelo de dados", "e regras", B),
              ("Construção", "o painel e", "suas análises", B),
              ("Homologação", "validação com a", "área demandante", Y),
              ("Produção", "publicado, com", "manutenção", G)]
    cy, x0, step = 62, 100, 200
    period = 10
    p0, p1, hold, off = 3, 63, 90, 97
    out = [svg_open(W, H, "Ciclo de vida dos projetos do CIS-PE: Concepção, Requisitos, Modelagem, Construção, "
                         "Homologação e Produção, com ficha técnica e checklist de governança em cada passagem")]
    css = [f".prog{{transform-box:view-box;transform-origin:{x0}px {cy}px;animation:prog {period}s linear infinite}}",
           f"@keyframes prog{{0%,{p0}%{{transform:scaleX(0);opacity:1}}{p1}%{{transform:scaleX(1)}}{hold}%{{transform:scaleX(1);opacity:1}}"
           f"{off}%,100%{{transform:scaleX(1);opacity:0}}}}"]
    for i in range(6):
        t = p0 + (p1 - p0) * i / 5
        css.append(f".n{i}{{animation:n{i} {period}s linear infinite}}")
        css.append(f"@keyframes n{i}{{0%,{max(t - .2, 0):.1f}%{{opacity:0}}{t + 2:.1f}%{{opacity:1}}{hold}%{{opacity:1}}{off}%,100%{{opacity:0}}}}")
        if i < 5:
            tg = p0 + (p1 - p0) * (i + .5) / 5
            css.append(f".g{i}{{animation:g{i} {period}s linear infinite}}")
            css.append(f"@keyframes g{i}{{0%,{tg - .2:.1f}%{{opacity:0}}{tg + 1.5:.1f}%{{opacity:1}}{hold}%{{opacity:1}}{off}%,100%{{opacity:0}}}}")
    css.append(REDUCED)
    out.append("<style>" + "".join(css) + "</style>")
    out.append(f'<defs><linearGradient id="pg" gradientUnits="userSpaceOnUse" x1="{x0}" x2="{x0 + 5 * step}" y1="0" y2="0">'
               f'<stop offset="0" stop-color="{B}"/><stop offset=".75" stop-color="{B}"/><stop offset=".85" stop-color="{Y}"/>'
               f'<stop offset="1" stop-color="{G}"/></linearGradient></defs>')
    out.append(f'<line x1="{x0}" y1="{cy}" x2="{x0 + 5 * step}" y2="{cy}" stroke="{c["cardb"]}" stroke-width="4" stroke-linecap="round"/>')
    out.append(f'<line class="prog" x1="{x0}" y1="{cy}" x2="{x0 + 5 * step}" y2="{cy}" stroke="url(#pg)" stroke-width="4" stroke-linecap="round"/>')
    for i in range(5):
        gx = x0 + step * i + step / 2
        out.append(f'<rect x="{gx - 7}" y="{cy - 7}" width="14" height="14" rx="2.5" transform="rotate(45 {gx} {cy})" '
                   f'fill="{c["card"]}" stroke="{c["cardb"]}" stroke-width="2"/>')
        out.append(f'<rect class="g{i}" x="{gx - 7}" y="{cy - 7}" width="14" height="14" rx="2.5" transform="rotate(45 {gx} {cy})" '
                   f'fill="{c["ink"]}"/>')
    for i, (nm, d1, d2, col) in enumerate(phases):
        x = x0 + step * i
        out.append(f'<circle cx="{x}" cy="{cy}" r="29" fill="{c["card"]}" stroke="{c["cardb"]}" stroke-width="3"/>')
        out.append(T(str(i + 1), x, cy + 8, "bold", 22, c["ink2"], anchor="middle"))
        numcol = "#1f2328" if col == Y else "#ffffff"
        out.append(f'<g class="n{i}"><circle cx="{x}" cy="{cy}" r="30.5" fill="{col}"/>'
                   + T(str(i + 1), x, cy + 8, "bold", 22, numcol, anchor="middle") + "</g>")
        out.append(T(nm, x, cy + 70, "semi", 20, c["ink"], anchor="middle"))
        out.append(T(d1, x, cy + 96, "reg", 15, c["ink2"], anchor="middle"))
        out.append(T(d2, x, cy + 116, "reg", 15, c["ink2"], anchor="middle"))
    # gate legend
    lx = W / 2
    label = "ficha técnica + checklist de governança em cada passagem"
    lw = measure(label, "med", 15)
    gx = lx - lw / 2 - 14
    out.append(f'<rect x="{gx - 6}" y="{232 - 6}" width="12" height="12" rx="2" transform="rotate(45 {gx} 232)" fill="{c["ink"]}"/>')
    out.append(T(label, gx + 16, 237, "med", 15, c["ink2"]))
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- footer
def rodape(mode):
    c = THEMES[mode]
    W, H = 1200, 40
    out = [svg_open(W, H, "Faixa com as quatro cores do CIS-PE")]
    out.append(f"""<defs><linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>
<stop offset=".5" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="cl"><rect x="0" y="17" width="{W}" height="6" rx="3"/></clipPath></defs>
<style>.sh{{animation:sw 6s ease-in-out infinite}}@keyframes sw{{0%{{transform:translateX(-200px)}}60%,100%{{transform:translateX(1300px)}}}}{REDUCED}</style>""")
    out.append('<g clip-path="url(#cl)">')
    for i, col in enumerate((G, Y, R, B)):
        out.append(f'<rect x="{i * 300}" y="17" width="300" height="6" fill="{col}"/>')
    out.append(f'<rect class="sh" x="0" y="17" width="160" height="6" fill="url(#sh)"/></g></svg>')
    return "".join(out)


for mode in ("light", "dark"):
    write(f"banner-{mode}.svg", banner(mode))
    write(f"numeros-{mode}.svg", numeros(mode))
    write(f"fluxo-{mode}.svg", fluxo(mode))
    write(f"ciclo-{mode}.svg", ciclo(mode))
    write(f"faixa-{mode}.svg", rodape(mode))
print("ok")
