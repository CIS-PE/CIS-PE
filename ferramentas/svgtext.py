"""Text -> SVG outlines (HarfBuzz shaping + fontTools), with glyph reuse.

GitHub renders README SVGs through <img>, which cannot load web fonts, so
every string is converted to outlines. Each glyph is defined once per file in
<defs> (font units) and placed with <use>, which keeps the files small.
"""
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

import os
FONT_DIR = os.environ.get("INTER_DIR", "/usr/share/fonts/opentype/inter/").rstrip("/") + "/"
FONTS = {
    "black": "InterDisplay-Black.otf",
    "xbold": "InterDisplay-ExtraBold.otf",
    "bold": "InterDisplay-Bold.otf",
    "semi": "InterDisplay-SemiBold.otf",
    "med": "Inter-Medium.otf",
    "reg": "Inter-Regular.otf",
    "tsemi": "Inter-SemiBold.otf",
}
KEYS = {k: "abcdefg"[i] for i, k in enumerate(FONTS)}
_cache = {}
_used = {}


def _load(key):
    if key not in _cache:
        path = FONT_DIR + FONTS[key]
        font = hb.Font(hb.Face(hb.Blob.from_file_path(path)))
        tt = TTFont(path)
        _cache[key] = (font, tt.getGlyphSet(), tt["head"].unitsPerEm, tt.getGlyphOrder())
    return _cache[key]


def _int(v):
    return str(int(round(v)))


def _shape(text, key):
    font = _load(key)[0]
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    return buf.glyph_infos, buf.glyph_positions


def begin_doc():
    _used.clear()


def defs():
    parts = []
    for gid_key, (key, name) in _used.items():
        gs = _load(key)[1]
        pen = SVGPathPen(gs, ntos=_int)
        gs[name].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
        d = pen.getCommands()
        if d:
            parts.append(f'<path id="{gid_key}" d="{d}"/>')
    return "<defs>" + "".join(parts) + "</defs>"


def measure(text, font="reg", size=16, tracking=0.0):
    infos, pos = _shape(text, font)
    upem = _load(font)[2]
    return sum(p.x_advance for p in pos) * size / upem + tracking * max(len(infos) - 1, 0)


def text(t, x, y, font="reg", size=16, fill="#000", anchor="start", tracking=0.0, cls="", style=""):
    _, gs, upem, order = _load(font)
    infos, pos = _shape(t, font)
    s = size / upem
    width = sum(p.x_advance for p in pos) * s + tracking * max(len(infos) - 1, 0)
    if anchor == "middle":
        x -= width / 2
    elif anchor == "end":
        x -= width
    tr = tracking / s
    cx = 0.0
    uses = []
    for info, p in zip(infos, pos):
        name = order[info.codepoint]
        gid_key = f"{KEYS[font]}{info.codepoint}"
        if name not in ("space", ".notdef"):
            _used.setdefault(gid_key, (font, name))
            gy = -p.y_offset
            ya = f' y="{_int(gy)}"' if gy else ""
            uses.append(f'<use xlink:href="#{gid_key}" x="{_int(cx + p.x_offset)}"{ya}/>')
        cx += p.x_advance + tr
    inner = (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.6f})" fill="{fill}">' + "".join(uses) + "</g>")
    if cls or style:
        c = f' class="{cls}"' if cls else ""
        st = f' style="{style}"' if style else ""
        return f"<g{c}{st}>{inner}</g>"
    return inner
