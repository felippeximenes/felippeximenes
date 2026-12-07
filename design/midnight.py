"""Midnight — a Linear-inspired design system for this profile (see DESIGN.md).

Every SVG is self-contained: fonts are subset to the glyphs actually used and
embedded as base64 WOFF2, and the logo is inlined, because GitHub serves README
images through a sandbox that blocks external requests.
"""
import base64
import io
import os
from functools import lru_cache

from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# ---------------------------------------------------------------- tokens
C = dict(
    canvas="#08090a", panel="#0f1011", panel_2="#141516",
    ink="#f7f8f8", ink_muted="#d0d6e0", ink_subtle="#8a8f98", ink_tertiary="#62666d",
    hairline="#23252a", hairline_strong="#34343a",
    accent="#ff5a1f",   # FX orange: logo, glow, nothing else
    live="#27a644",     # status dot only
)
FONTS = {
    ("I", 400): "inter-latin-400-normal.woff2",
    ("I", 500): "inter-latin-500-normal.woff2",
    ("I", 600): "inter-latin-600-normal.woff2",
    ("M", 400): "geist-mono-400.woff2",
}
W = 960


@lru_cache(None)
def _font(key):
    return TTFont(os.path.join(HERE, "fonts", FONTS[key]))


def measure(text, family="I", weight=400, size=14, tracking=0.0):
    f = _font((family, weight))
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    adv = sum(hmtx[cmap.get(ord(ch), cmap[32])][0] for ch in text)
    return adv * size / upm + tracking * max(0, len(text) - 1)


def wrap(text, width, **kw):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and measure(trial, **kw) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + ([cur] if cur else [])


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Doc:
    """Collects SVG markup and the text used per font, then embeds subsets."""

    def __init__(self, w, h):
        self.w, self.h, self.parts, self.defs = w, h, [], []
        self.used = {k: set() for k in FONTS}
        self.css = ["@keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}}.pulse{animation:pulse 2.4s ease-in-out infinite}"]

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, family="I", weight=400, size=14, fill=C["ink"], anchor="start", tracking=0, extra=""):
        self.used[(family, weight)].update(s)
        cls = "i" if family == "I" else "m"
        self.add(
            f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
            f'letter-spacing="{tracking}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'
        )

    def _faces(self):
        out = []
        for (fam, wt), chars in self.used.items():
            if not chars:
                continue
            f = TTFont(os.path.join(HERE, "fonts", FONTS[(fam, wt)]))
            opts = subset.Options()
            opts.flavor, opts.layout_features, opts.drop_tables = "woff2", ["kern", "liga", "calt", "tnum"], ["meta"]
            sub = subset.Subsetter(opts)
            sub.populate(text="".join(chars) + " ")
            sub.subset(f)
            buf = io.BytesIO()
            f.save(buf)
            b64 = base64.b64encode(buf.getvalue()).decode()
            name = "I" if fam == "I" else "M"
            out.append(f"@font-face{{font-family:'{name}';font-weight:{wt};src:url(data:font/woff2;base64,{b64}) format('woff2')}}")
        return "".join(out)

    def render(self):
        css = (self._faces()
               + ".i{font-family:'I',Inter,-apple-system,'Segoe UI',sans-serif}"
               + ".m{font-family:'M','Geist Mono',ui-monospace,Menlo,monospace}"
               + "".join(self.css))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" role="img"><defs>{"".join(self.defs)}</defs>'
                f'<style>{css}</style>{"".join(self.parts)}</svg>')


@lru_cache(None)
def logo_uri():
    with open(os.path.join(ROOT, "logo.png"), "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


EDGE = ('<linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset=".5" stop-color="#fff" stop-opacity=".3"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')


# ---------------------------------------------------------------- hero
def hero(content, stats):
    """stats: list of (value, label), e.g. [("2,135", "commits"), ...]"""
    h = 440
    d = Doc(W, h)
    d.defs.append(
        '<linearGradient id="tx" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/>'
        f'<stop offset="1" stop-color="{C["ink_subtle"]}"/></linearGradient>'
        f'<radialGradient id="glow" cx="50%" cy="0%" r="62%"><stop offset="0" stop-color="{C["accent"]}" stop-opacity=".24"/>'
        f'<stop offset="1" stop-color="{C["accent"]}" stop-opacity="0"/></radialGradient>' + EDGE
    )
    d.add(f'<rect width="{W}" height="{h}" rx="16" fill="{C["canvas"]}"/>')
    d.add(f'<rect width="{W}" height="{h}" rx="16" fill="url(#glow)"/>')
    d.add(f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="16" fill="none" stroke="{C["hairline"]}"/>')
    d.add(f'<rect x="200" y="0" width="560" height="1" fill="url(#edge)"/>')
    lh = 36
    d.add(f'<image x="{W/2 - lh*205/226/2:.1f}" y="46" width="{lh*205/226:.1f}" height="{lh}" href="{logo_uri()}"/>')

    pill = content["pill"]
    pw = measure(pill, weight=500, size=13) + 48
    px = W / 2 - pw / 2
    d.add(f'<rect x="{px:.1f}" y="110" width="{pw:.1f}" height="30" rx="15" fill="{C["panel"]}" stroke="{C["hairline"]}"/>')
    d.add(f'<circle class="pulse" cx="{px+18:.1f}" cy="125" r="3.5" fill="{C["live"]}"/>')
    d.text(px + 30, 129.5, pill, weight=500, size=13, fill=C["ink_muted"])

    for i, line in enumerate(content["headline"]):
        d.text(W / 2, 212 + i * 64, line, weight=600, size=58, fill="url(#tx)", anchor="middle", tracking=-2.2)
    d.text(W / 2, 324, content["sub"], size=17, fill=C["ink_subtle"], anchor="middle")

    n = len(stats)
    step = 190
    for i, (v, k) in enumerate(stats):
        x = W / 2 + (i - (n - 1) / 2) * step
        d.text(x, 386, v, weight=600, size=20, anchor="middle", extra='style="font-variant-numeric:tabular-nums"')
        d.text(x, 408, k, family="M", size=11, fill=C["ink_tertiary"], anchor="middle")
        if i:
            d.add(f'<line x1="{x-step/2:.1f}" x2="{x-step/2:.1f}" y1="370" y2="410" stroke="{C["hairline"]}"/>')
    return d.render()


# ---------------------------------------------------------------- project card
WIDE, NARROW, GUTTER, CARD_H = 592, 352, 8, 214


def card(p, side):
    """side: 'left' or 'right' — the transparent gutter goes on the inner edge
    so two cards placed side by side with no whitespace line up at 100%."""
    cw = WIDE if p["size"] == "wide" else NARROW
    d = Doc(cw + GUTTER, CARD_H)
    d.defs.append(EDGE)
    x = 0 if side == "left" else GUTTER
    d.add(f'<rect x="{x+.5}" y=".5" width="{cw-1}" height="{CARD_H-1}" rx="14" fill="{C["panel"]}" stroke="{C["hairline"]}"/>')
    d.add(f'<rect x="{x+40}" y="0" width="{cw-80}" height="1" fill="url(#edge)" opacity=".7"/>')
    # ghost index
    d.text(x + cw - 24, CARD_H - 18, p["n"], weight=600, size=84, fill="#ffffff", anchor="end", tracking=-4,
           extra='fill-opacity=".04"')
    # tag chip
    tw = measure(p["tag"], family="M", size=10.5) + 20
    d.add(f'<rect x="{x+26}" y="26" width="{tw:.1f}" height="22" rx="6" fill="{C["panel_2"]}" stroke="{C["hairline"]}"/>')
    d.text(x + 36, 41, p["tag"], family="M", size=10.5, fill=C["ink_subtle"])
    d.text(x + cw - 26, 44, "↗", size=16, fill=C["ink_tertiary"], anchor="end")
    d.text(x + 26, 90, p["name"], weight=600, size=24, tracking=-0.6)
    maxw = cw - 52 - (90 if p["size"] == "wide" else 10)
    for j, line in enumerate(wrap(p["desc"], maxw, size=14)[:3]):
        d.text(x + 26, 118 + j * 21, line, size=14, fill=C["ink_subtle"])
    d.text(x + 26, CARD_H - 24, p["stack"], family="M", size=11, fill=C["ink_tertiary"])
    return d.render()


# ---------------------------------------------------------------- stack panel
def stack(groups, languages):
    h = 236
    d = Doc(W, h)
    d.defs.append(EDGE)
    d.add(f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="14" fill="{C["panel"]}" stroke="{C["hairline"]}"/>')
    d.add(f'<rect x="200" y="0" width="560" height="1" fill="url(#edge)" opacity=".7"/>')
    colw = (W - 52) / len(groups)
    for i, (title, items) in enumerate(groups):
        x = 26 + i * colw
        if i:
            d.add(f'<line x1="{x-14:.1f}" x2="{x-14:.1f}" y1="28" y2="168" stroke="{C["hairline"]}"/>')
        d.text(x, 44, title.upper(), family="M", size=10.5, fill=C["ink_tertiary"], tracking=0.6)
        for j, it in enumerate(items):
            d.add(f'<circle cx="{x+3}" cy="{75+j*26}" r="2" fill="{C["hairline_strong"]}"/>')
            d.text(x + 14, 80 + j * 26, it, weight=500, size=15, fill=C["ink_muted"])
    d.add(f'<line x1="1" x2="{W-1}" y1="190" y2="190" stroke="{C["hairline"]}"/>')
    d.text(26, 218, "SPOKEN", family="M", size=10.5, fill=C["ink_tertiary"], tracking=0.6)
    d.text(110, 218, languages, size=13, fill=C["ink_subtle"])
    return d.render()


# ---------------------------------------------------------------- link pill
def link_pill(label):
    tw = measure(label, weight=500, size=13)
    w, h = tw + 56, 36
    d = Doc(round(w), h)
    d.add(f'<rect x=".5" y=".5" width="{w-1:.1f}" height="{h-1}" rx="18" fill="{C["panel"]}" stroke="{C["hairline_strong"]}"/>')
    d.text(18, 23, label, weight=500, size=13, fill=C["ink_muted"])
    d.text(w - 18, 23, "↗", size=13, fill=C["ink_subtle"], anchor="end")
    return d.render()


# ---------------------------------------------------------------- section label
def label(en, pt):
    """Transparent background; mid-grey reads on GitHub light and dark."""
    h = 40
    d = Doc(W, h)
    d.css = []
    d.text(2, 24, en, family="M", size=12, fill="#8a8f98", tracking=1.2)
    x = 2 + measure(en, family="M", size=12, tracking=1.2) + 14
    d.text(x, 24, "/  " + pt, family="M", size=12, fill="#8a8f98", extra='fill-opacity=".6"')
    d.add(f'<line x1="2" x2="{W}" y1="38.5" y2="38.5" stroke="#8a8f98" stroke-opacity=".25"/>')
    return d.render()
