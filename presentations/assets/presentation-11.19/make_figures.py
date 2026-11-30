"""Diagrams for slides/presentation-11.19.md (scene texturing baselines).

Writes one SVG per figure next to this file. Standard library only.
Run from presentations/:  uv run python assets/presentation-11.19/make_figures.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent

FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"
INK, INK2, MUTED = "#2c2c2a", "#444441", "#6d6b67"
BOX = ("#F3F2EC", "#B4B2A9")  # plain step
DIFF = ("#E1F5EE", "#0F6E56")  # pretrained diffusion model is called here
TRAIN = ("#EEEDFE", "#534AB7")  # trained / learned parameters
ORANGE, BLUE, GRAY, RED, TEAL, PURPLE = "#EF9F27", "#3987E5", "#B4B2A9", "#E34948", "#0f7e5c", "#7F77DD"
METHOD = {"text2tex": "#2a78d6", "roomtex": "#c25124", "scenetex": "#6250d6", "roompainter": "#0f7e5c"}


# ---------------------------------------------------------------- helpers
def svg(w, h, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">
<defs>
<marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="11" markerHeight="11" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{MUTED}"/></marker>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="11" markerHeight="11" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{RED}"/></marker>
<marker id="at" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{TEAL}"/></marker>
<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#ecebe6"/><line x1="0" y1="0" x2="0" y2="8" stroke="#a5a49a" stroke-width="3"/></pattern>
<pattern id="hatch-light" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="#f8f7f3"/><line x1="0" y1="0" x2="0" y2="10" stroke="#e1e0d9" stroke-width="3"/></pattern>
<pattern id="alt" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#cfe9df"/><rect width="6" height="12" fill="{TEAL}"/></pattern>
</defs>
{body}
</svg>
"""


def text(x, y, s, size=17, anchor="middle", weight="normal", fill=INK2, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{fill}" {extra}>{escape(s)}</text>')


def lines_(x, y, rows, size=16, anchor="start", fill=INK2, gap=1.3, weight="normal"):
    return "".join(text(x, y + i * size * gap, r, size, anchor, weight, fill) for i, r in enumerate(rows))


def box(x, y, w, h, title, rows=(), kind=BOX, ts=19, rs=16, dashed=False, rx=8):
    fill, stroke = kind
    dash = ' stroke-dasharray="7 5"' if dashed else ""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"{dash}/>'
    block = ts + len(rows) * rs * 1.32 + (6 if rows else 0)
    base = y + (h - block) / 2 + ts * 0.82
    out += text(x + w / 2, base, title, ts, weight="bold", fill=INK)
    for i, r in enumerate(rows):
        out += text(x + w / 2, base + 6 + (i + 1) * rs * 1.32, r, rs, fill=INK2)
    return out


def path(d, color=MUTED, width=2, marker="a", dashed=False):
    dash = ' stroke-dasharray="7 5"' if dashed else ""
    end = f' marker-end="url(#{marker})"' if marker else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}{end}/>'


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", OUT / name)


# ---------------------------------------------------------------- setup
def setup_room():
    """Top-down room: two overlapping views (consistency) and an occluded region (objects)."""
    b = []
    b.append('<rect x="30" y="40" width="460" height="310" fill="#FAF9F5" stroke="#5f5e5a" stroke-width="3"/>')
    C = (260, 200)
    b.append(f'<polygon points="{C[0]},{C[1]} 30,120 30,40 230,40" fill="{BLUE}" fill-opacity=".14" stroke="{BLUE}" stroke-width="1.5"/>')
    b.append(f'<polygon points="{C[0]},{C[1]} 150,40 440,40" fill="{TEAL}" fill-opacity=".14" stroke="{TEAL}" stroke-width="1.5"/>')
    b.append(f'<polygon points="{C[0]},{C[1]} 150,40 230,40" fill="{ORANGE}" fill-opacity=".55"/>')
    b.append(f'<line x1="150" y1="40" x2="230" y2="40" stroke="{ORANGE}" stroke-width="8"/>')
    b.append(text(190, 26, "seen by both views → must agree", 16, weight="bold", fill="#854f0b"))
    b.append(text(100, 88, "view A", 16, weight="bold", fill="#185fa5"))
    b.append(text(368, 78, "view B", 16, weight="bold", fill="#0f6e56"))
    # occluded region behind the sofa (as seen from the camera)
    b.append('<polygon points="300,300 320,350 490,350 490,286 420,260 420,300" fill="url(#hatch)"/>')
    b.append('<rect x="300" y="260" width="120" height="40" rx="5" fill="#898781"/>')
    b.append(text(360, 286, "sofa", 15, fill="#fff", weight="bold"))
    b.append(f'<circle cx="{C[0]}" cy="{C[1]}" r="8" fill="{INK}"/>')
    b.append(text(C[0], C[1] + 26, "camera", 14, fill=MUTED))
    b.append('<rect x="30" y="368" width="24" height="18" fill="url(#hatch)" stroke="#a5a49a"/>')
    b.append(text(64, 382, "behind the sofa: no view from here sees it", 15, anchor="start", fill=INK2))
    write("setup-room.svg", svg(560, 400, "\n".join(b)))


# ---------------------------------------------------------------- Text2Tex
CELL_COLORS = ["#c98b5a", "#d9a066", "#b8794a", "#e0b07a", "#c48250", "#d39a62", "#bf8452", "#dca772", "#c78d5c"]


def uv_square(x, y, painted, new=(), updated=(), cell=30):
    out = [f'<rect x="{x}" y="{y}" width="{3 * cell}" height="{3 * cell}" fill="#ecebe6"/>']
    for k in range(9):
        cx, cy = x + (k % 3) * cell, y + (k // 3) * cell
        if k in painted:
            out.append(f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" fill="{CELL_COLORS[k]}" stroke="#fff" stroke-width="1"/>')
    for k in new:
        cx, cy = x + (k % 3) * cell, y + (k // 3) * cell
        out.append(f'<rect x="{cx + 1.5}" y="{cy + 1.5}" width="{cell - 3}" height="{cell - 3}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    for k in updated:
        cx, cy = x + (k % 3) * cell, y + (k // 3) * cell
        out.append(f'<rect x="{cx + 2}" y="{cy + 2}" width="{cell - 4}" height="{cell - 4}" fill="none" stroke="{ORANGE}" stroke-width="4"/>')
    out.append(f'<rect x="{x}" y="{y}" width="{3 * cell}" height="{3 * cell}" fill="none" stroke="#898781" stroke-width="1.5"/>')
    return "".join(out)


def t2t_pipeline():
    b = []
    b.append(box(20, 20, 320, 96, "Render view k", ["depth map + mask of the", "pixels not painted yet"]))
    b.append(box(415, 20, 320, 96, "Depth2Image (SD 2)", ["inpaints only the masked", "pixels, guided by depth"], kind=DIFF))
    b.append(box(810, 20, 320, 96, "Back-project", ["write the new pixels", "into the UV texture"]))
    b.append(path("M340,68 H409"))
    b.append(path("M735,68 H804"))
    b.append(path("M970,116 V150 H180 V122"))
    b.append(text(575, 174, "next view: the camera moves on, and everything painted so far is the context", 15, fill=MUTED))
    # progress strip
    b.append(text(20, 214, "Stage A · 6 fixed views", 17, "start", "bold", INK))
    b.append(text(640, 214, "Stage B · 20 refinement views", 17, "start", "bold", INK))
    steps = [(20, {0, 1, 3, 4}, {0, 1, 3, 4}, "view 1"),
             (125, {0, 1, 2, 3, 4, 5}, {2, 5}, "view 2"),
             (230, {0, 1, 2, 3, 4, 5, 6, 7}, {6, 7}, "view 3"),
             (375, set(range(9)), {8}, "view 6")]
    for x, painted, new, lab in steps:
        b.append(uv_square(x, 228, painted, new))
        b.append(text(x + 45, 342, lab, 15, fill=MUTED))
    b.append(text(345, 280, "…", 26, fill=MUTED))
    b.append('<line x1="560" y1="198" x2="560" y2="345" stroke="#d2d1c7" stroke-width="2" stroke-dasharray="5 5"/>')
    b.append(uv_square(640, 228, set(range(9)), updated={4, 8}))
    b.append(text(685, 342, "after 20 more", 15, fill=MUTED))
    b.append(lines_(756, 250, ["Each round: score 36 candidate views by",
                               "“view heat” (weighted share of pixels that",
                               "need an update), then redo the best one",
                               "gently (γ = 0.3)."], 16))
    write("t2t-pipeline.svg", svg(1150, 352, "\n".join(b)))


def t2t_partition():
    """A sphere seen from the current camera, split into keep / update / new; background = ignore."""
    b = []
    b.append(f'<rect x="10" y="10" width="540" height="360" rx="6" fill="url(#hatch-light)" stroke="#898781" stroke-width="1.5"/>')
    cx, cy, R = 280, 195, 150
    top, bot = f"{cx},{cy - R}", f"{cx},{cy + R}"
    r1, r2 = 75, 39  # meridians at longitude -30 and +15 degrees: rx = R*sin(lon)
    keep = f"M{top} A{R},{R} 0 0 0 {bot} A{r1},{R} 0 0 1 {top} Z"
    upd = f"M{top} A{r1},{R} 0 0 0 {bot} A{r2},{R} 0 0 0 {top} Z"
    new = f"M{top} A{r2},{R} 0 0 1 {bot} A{R},{R} 0 0 0 {top} Z"
    b.append(f'<path d="{keep}" fill="{GRAY}"/>')
    b.append(f'<path d="{upd}" fill="{ORANGE}"/>')
    b.append(f'<path d="{new}" fill="{BLUE}"/>')
    b.append(f'<path d="M{cx - R},{cy} A{R},{R * 0.2} 0 0 0 {cx + R},{cy}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.5"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="2"/>')
    b.append(text(166, 182, "Keep", 18, weight="bold", fill=INK))
    b.append(text(262, 182, "Update", 18, weight="bold", fill=INK))
    b.append(text(374, 182, "New", 18, weight="bold", fill="#fff"))
    b.append('<rect x="22" y="22" width="112" height="30" rx="5" fill="#fff" stroke="#d2d1c7"/>')
    b.append(text(78, 43, "Ignore", 17, weight="bold", fill=MUTED))
    write("t2t-partition.svg", svg(560, 380, "\n".join(b)))


# ---------------------------------------------------------------- RoomTex
CEIL = ("M0,20 C39,20 39,31 78,31 S116.5,20 155,20 S194,31 233,31 S271.5,20 310,20 "
        "S349,31 388,31 S426.5,20 465,20 S504,31 543,31 S581.5,20 620,20")
FLOOR = ("M620,124 C581,124 581,112 543,112 S504.5,124 465,124 S426,112 388,112 S349.5,124 310,124 "
         "S271,112 233,112 S194.5,124 155,124 S116,112 78,112 S39.5,124 0,124")
FURNITURE = [(14, 66, 108, 54), (430, 44, 58, 78), (558, 72, 34, 50)]  # bed, wardrobe, chair bboxes


def panorama(x0, y0, uid, furnished=True):
    g = [f'<g transform="translate({x0},{y0})">',
         f'<clipPath id="clip{uid}"><rect width="620" height="140" rx="6"/></clipPath>',
         f'<g clip-path="url(#clip{uid})">',
         '<rect width="620" height="140" fill="#F4EFE6"/>',
         f'<path d="{CEIL} V140 H0 Z" fill="#E6D5BA"/>',
         f'<path d="{FLOOR} V140 H620 Z" fill="#B98A5E"/>']
    for xc in (78, 233, 388, 543):
        g.append(f'<line x1="{xc}" y1="31" x2="{xc}" y2="112" stroke="#cdbb9c" stroke-width="1.5"/>')
    g.append('<rect x="133" y="44" width="44" height="34" fill="#cfe3ef" stroke="#fff" stroke-width="2"/>')
    g.append('<rect x="294" y="50" width="32" height="68" fill="#8a5a3c"/>')
    if furnished:
        g.append('<rect x="14" y="66" width="8" height="54" fill="#6e4630"/>')
        g.append('<rect x="18" y="84" width="104" height="36" rx="4" fill="#5b7fa6"/>')
        g.append('<rect x="26" y="77" width="28" height="13" rx="4" fill="#f1ece2"/>')
        g.append('<rect x="430" y="44" width="58" height="78" fill="#7a4e33"/>')
        g.append('<line x1="459" y1="48" x2="459" y2="118" stroke="#5a3824" stroke-width="2"/>')
        g.append('<rect x="560" y="98" width="30" height="7" fill="#a35d43"/>')
        g.append('<rect x="584" y="74" width="6" height="30" fill="#a35d43"/>')
        g.append('<rect x="562" y="105" width="4" height="16" fill="#a35d43"/><rect x="584" y="105" width="4" height="16" fill="#a35d43"/>')
    else:
        for (x, y, w, h) in FURNITURE:
            g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{ORANGE}" fill-opacity=".18" '
                     f'stroke="{ORANGE}" stroke-width="2" stroke-dasharray="5 4"/>')
    g.append('</g>')
    g.append('<rect width="620" height="140" rx="6" fill="none" stroke="#898781" stroke-width="1.5"/>')
    g.append('</g>')
    return "".join(g)


def roomtex_pano():
    b = []
    b.append(text(20, 26, "① Depth panorama from the room centre → SDXL + depth ControlNet", 17, "start", "bold", INK))
    b.append(panorama(20, 38, "A"))
    b.append(text(20, 212, "② Empty room: remove the objects, inpaint what they hid", 17, "start", "bold", INK))
    b.append(panorama(20, 224, "B", furnished=False))
    b.append(text(700, 26, "③ Redo floor and ceiling", 17, "start", "bold", INK))
    b.append(text(700, 48, "from their own perspective views", 16, "start", fill=INK2))
    # floor (top-down)
    fl = ['<g transform="translate(700,70)">', '<rect width="200" height="200" rx="6" fill="#B98A5E"/>']
    for i, yy in enumerate(range(25, 200, 25)):
        fl.append(f'<line x1="0" y1="{yy}" x2="200" y2="{yy}" stroke="#a5784f" stroke-width="1.5"/>')
        for xx in ((40, 120) if i % 2 == 0 else (80, 160)):
            fl.append(f'<line x1="{xx}" y1="{yy - 25}" x2="{xx}" y2="{yy}" stroke="#a5784f" stroke-width="1.5"/>')
    fl.append('<rect width="200" height="200" rx="6" fill="none" stroke="#898781" stroke-width="1.5"/></g>')
    b.append("".join(fl))
    b.append('<g transform="translate(930,70)"><rect width="200" height="200" rx="6" fill="#F4EFE6" stroke="#898781" stroke-width="1.5"/>'
             '<rect x="22" y="22" width="156" height="156" fill="none" stroke="#e0d6c4" stroke-width="3"/>'
             '<circle cx="100" cy="100" r="22" fill="#fff" stroke="#d2c7b5" stroke-width="2"/></g>')
    b.append(text(800, 296, "floor · top-down", 15, fill=MUTED))
    b.append(text(1030, 296, "ceiling · upward", 15, fill=MUTED))
    b.append(lines_(700, 330, ["(the panorama stretches both badly)"], 15, fill=MUTED))
    write("roomtex-pano.svg", svg(1150, 368, "\n".join(b)))


def pillow_panel(x, y, mode):
    g = [f'<g transform="translate({x},{y})">', '<rect width="150" height="100" rx="5" fill="#f6f5f0" stroke="#b4b2a9"/>']
    if mode == "rgb":
        g.append('<rect x="12" y="12" width="126" height="76" fill="#8a5a3c"/>')
        g.append(f'<ellipse cx="75" cy="58" rx="48" ry="24" fill="#f1ece2" stroke="{INK}" stroke-width="2.5"/>')
    elif mode == "depth":
        g.append('<rect x="12" y="12" width="126" height="76" fill="#6d6b67"/>')
        g.append(f'<ellipse cx="75" cy="60" rx="40" ry="18" fill="#d2d1c7" stroke="{BLUE}" stroke-width="3"/>')
    else:
        g.append('<rect x="12" y="12" width="126" height="76" fill="#e7e6e1"/>')
        g.append(f'<path fill-rule="evenodd" fill="{RED}" fill-opacity=".75" d="M27,58 a48,24 0 1,0 96,0 a48,24 0 1,0 -96,0 Z '
                 f'M35,60 a40,18 0 1,0 80,0 a40,18 0 1,0 -80,0 Z"/>')
    g.append('</g>')
    return "".join(g)


def roomtex_object():
    b = []
    xs = [20, 313, 606, 899]
    b.append(box(xs[0], 30, 250, 100, "1  Start view", ["panorama crop of the", "object, refined (ControlNet)"], kind=DIFF))
    b.append(box(xs[1], 30, 250, 100, "2  Lift", ["unproject with depth into", "a coloured point cloud"]))
    b.append(box(xs[2], 30, 250, 100, "3  Warp", ["render the cloud into the", "next view (8–16 around it)"]))
    b.append(box(xs[3], 30, 250, 100, "4  Fill holes", ["big holes → ControlNet", "small, sparse ones → Telea"], kind=DIFF))
    for x in xs[:3]:
        b.append(path(f"M{x + 250},80 H{x + 287}"))
    b.append(path("M1024,130 V166 H438 V136"))
    b.append(text(731, 188, "add the new pixels to the cloud and move to the next view", 15, fill=MUTED))
    b.append(text(20, 238, "Misalignment removal", 18, "start", "bold", INK))
    b.append(lines_(20, 262, ["generated colour bleeds over depth", "edges (pillow → headboard), and the", "error grows with every iteration"], 15))
    for x, mode, cap in [(340, "rgb", "RGB · Canny edges"), (510, "depth", "depth · Laplacian edges"), (680, "mask", "overlap → dilate / erode")]:
        b.append(pillow_panel(x, 220, mode))
        b.append(text(x + 75, 340, cap, 15, fill=MUTED))
    b.append(path("M494,270 H506", width=2))
    b.append(path("M664,270 H676", width=2))
    b.append(lines_(860, 256, ["red pixels are skipped", "when lifting to the cloud,", "so the bleed is not baked in"], 16))
    write("roomtex-object.svg", svg(1150, 352, "\n".join(b)))


# ---------------------------------------------------------------- SceneTex
def grid(x, y, n, size=110, u=0.62, v=0.35):
    c = size / n
    g = [f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#fff" stroke="#898781" stroke-width="1.2"/>']
    for k in range(1, n):
        g.append(f'<line x1="{x + k * c:.2f}" y1="{y}" x2="{x + k * c:.2f}" y2="{y + size}" stroke="#c3c2b7" stroke-width=".8"/>')
        g.append(f'<line x1="{x}" y1="{y + k * c:.2f}" x2="{x + size}" y2="{y + k * c:.2f}" stroke="#c3c2b7" stroke-width=".8"/>')
    i, j = int(u * n), int(v * n)
    g.append(f'<rect x="{x + i * c:.2f}" y="{y + j * c:.2f}" width="{c:.2f}" height="{c:.2f}" fill="{ORANGE}" fill-opacity=".3"/>')
    r = min(3.8, c / 3)
    for a, bb in ((0, 0), (1, 0), (0, 1), (1, 1)):
        g.append(f'<circle cx="{x + (i + a) * c:.2f}" cy="{y + (j + bb) * c:.2f}" r="{r:.2f}" fill="{PURPLE}"/>')
    g.append(f'<circle cx="{x + u * size:.2f}" cy="{y + v * size:.2f}" r="4.5" fill="{ORANGE}" stroke="#fff" stroke-width="1.5"/>')
    return "".join(g)


def feature_bar(x, y, vals, s=18, gap=4):
    return "".join(f'<rect x="{x + k * (s + gap)}" y="{y}" width="{s}" height="{s}" rx="3" fill="{PURPLE}" '
                   f'fill-opacity="{v}" stroke="#b4b2a9" stroke-width=".8"/>' for k, v in enumerate(vals))


def scenetex_field():
    b = []
    b.append(text(20, 24, "Multiresolution texture field", 18, "start", "bold", INK))
    vals = [[.9, .4, .7, .25], [.3, .85, .5, .6], [.6, .2, .95, .45]]
    for gx, n, lab, vv in zip((20, 150, 280), (4, 8, 16), ("coarse", "medium", "fine"), vals):
        b.append(text(gx + 55, 52, lab, 15, fill=MUTED))
        b.append(grid(gx, 62, n))
        b.append(feature_bar(gx + 13, 188, vv))
    for sx, ex in ((75, 150), (205, 205), (335, 262)):
        b.append(path(f"M{sx},210 L{ex},246", width=1.6))
    flat = [v for vv in vals for v in vv]
    b.append(feature_bar(88, 252, flat, s=16, gap=3))
    b.append(text(326, 266, "…", 20, fill=MUTED))
    b.append(text(205, 298, "one vector per pixel: 20 levels × 4 = 80 values", 15, fill=INK2))
    b.append(text(205, 318, "(levels span 16² to 4096² cells)", 15, fill=MUTED))
    # cross-attention to the pixel's own object
    b.append(text(615, 24, "Each pixel looks at its whole object", 18, weight="bold", fill=INK))
    b.append('<rect x="455" y="50" width="230" height="200" rx="26" fill="#F3F2EC" stroke="#B4B2A9" stroke-width="1.6"/>')
    px, py = 548, 152
    dots = [(485, 80), (540, 72), (610, 85), (660, 70), (480, 140), (515, 205), (590, 128), (655, 150),
            (625, 205), (565, 228), (490, 232), (660, 228), (600, 170), (520, 110)]
    for dx, dy in dots:
        b.append(f'<line x1="{px}" y1="{py}" x2="{dx}" y2="{dy}" stroke="{ORANGE}" stroke-opacity=".6" stroke-width="1.4"/>')
    for dx, dy in dots:
        b.append(f'<circle cx="{dx}" cy="{dy}" r="5" fill="{PURPLE}"/>')
    b.append(f'<circle cx="{px}" cy="{py}" r="7.5" fill="{ORANGE}" stroke="#fff" stroke-width="2"/>')
    b.append(text(570, 272, "object A: 4,096 fixed reference UVs", 15, fill=INK2))
    b.append('<rect x="712" y="150" width="76" height="100" rx="14" fill="#F3F2EC" stroke="#d2d1c7" stroke-width="1.4"/>')
    for dx, dy in ((730, 170), (765, 180), (742, 210), (772, 232), (728, 238)):
        b.append(f'<circle cx="{dx}" cy="{dy}" r="4" fill="#b4b2a9"/>')
    b.append(text(750, 272, "object B", 15, fill=MUTED))
    b.append(f'<line x1="{px + 8}" y1="{py + 3}" x2="700" y2="196" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    b.append(f'<path d="M693,189 l14,14 M707,189 l-14,14" stroke="{RED}" stroke-width="3"/>')
    b.append(text(750, 140, "masked out", 14, fill=RED, weight="bold"))
    # decoder
    b.append(box(820, 50, 310, 130, "Cross-attention decoder",
                 ["query: the pixel’s feature", "keys, values: its object’s", "reference features"], kind=TRAIN))
    b.append(path("M692,104 H816"))
    b.append(text(754, 96, "keys, values", 14, fill=MUTED))
    b.append(path("M1050,180 V226"))
    b.append(box(900, 230, 230, 56, "skip + MLP → RGB", [], ts=18))
    b.append(path("M352,261 H420 V330 H860 V184"))
    b.append(text(640, 322, "query", 14, fill=MUTED))
    b.append(f'<circle cx="34" cy="341" r="5" fill="{ORANGE}"/>' + text(46, 346, "pixel’s UV point", 14, "start", fill=MUTED))
    b.append(f'<circle cx="182" cy="341" r="5" fill="{PURPLE}"/>' + text(194, 346, "learned features", 14, "start", fill=MUTED))
    write("scenetex-field.svg", svg(1150, 356, "\n".join(b)))


def scenetex_vsd():
    b = []
    b.append(box(20, 30, 200, 84, "Random camera", ["1 of 5,000 views"]))
    b.append(box(265, 30, 260, 84, "Render via the field", ["768 × 768 RGB image"], kind=TRAIN))
    b.append(box(570, 30, 250, 84, "Encode + add noise", ["+ prompt + depth map"]))
    b.append(path("M220,72 H259"))
    b.append(path("M525,72 H564"))
    b.append(box(870, 8, 260, 84, "Frozen SD + ControlNet", ["noise as in real images", "of this prompt + depth"], kind=DIFF, ts=18))
    b.append(box(870, 118, 260, 84, "LoRA copy", ["noise as in the current", "renders (fine-tuned on them)"], kind=TRAIN, ts=18))
    b.append(path("M820,72 H845 V50 H864"))
    b.append(path("M845,72 V160 H864"))
    b.append(box(570, 250, 560, 70, "VSD update", ["weighted difference of the two noise predictions"]))
    b.append(path("M1130,50 H1144 V285 H1136", marker="a"))
    b.append(path("M1130,160 H1144", marker=None))
    b.append(path("M566,285 H395 V120", color=RED, width=2.4, marker="ar", dashed=True))
    b.append(lines_(385, 214, ["gradients into grids,", "attention and MLP"], 15, anchor="end", fill="#a32d2d"))
    b.append(lines_(20, 172, ["× 30,000 iterations,", "one random view each"], 16, fill=INK2))
    b.append(lines_(20, 262, ["afterwards: query every", "texel → 4096² texture"], 16, fill=MUTED))
    write("scenetex-vsd.svg", svg(1150, 330, "\n".join(b)))


# ---------------------------------------------------------------- RoomPainter
def roompainter_mvis():
    import math
    b = []
    rx0, ry0, rs = 20, 40, 260
    cx, cy = rx0 + rs / 2, ry0 + rs / 2
    b.append(f'<clipPath id="room"><rect x="{rx0}" y="{ry0}" width="{rs}" height="{rs}"/></clipPath>')
    b.append(f'<rect x="{rx0}" y="{ry0}" width="{rs}" height="{rs}" fill="#FAF9F5"/>')
    wedges = ['<g clip-path="url(#room)">']
    for k in range(6):
        a0, a1 = math.radians(k * 60 - 30), math.radians(k * 60 + 30)
        p0 = (cx + 260 * math.cos(a0), cy + 260 * math.sin(a0))
        p1 = (cx + 260 * math.cos(a1), cy + 260 * math.sin(a1))
        op = ".10" if k % 2 else ".22"
        wedges.append(f'<polygon points="{cx},{cy} {p0[0]:.1f},{p0[1]:.1f} {p1[0]:.1f},{p1[1]:.1f}" fill="{TEAL}" fill-opacity="{op}" stroke="{TEAL}" stroke-opacity=".5"/>')
    wedges.append("</g>")
    b.append("".join(wedges))
    # area hidden behind the bed (from the centre)
    b.append('<polygon points="40,215 20,223 20,300 116,300 120,285 40,285" fill="url(#hatch)"/>')
    b.append('<rect x="40" y="215" width="80" height="70" rx="4" fill="#898781"/>')
    b.append(text(80, 255, "bed", 14, fill="#fff", weight="bold"))
    b.append('<rect x="230" y="48" width="44" height="62" rx="3" fill="#898781"/>')
    b.append(f'<rect x="{rx0}" y="{ry0}" width="{rs}" height="{rs}" fill="none" stroke="#5f5e5a" stroke-width="3"/>')
    for k in range(6):
        a = math.radians(k * 60)
        b.append(f'<line x1="{cx + 10 * math.cos(a):.1f}" y1="{cy + 10 * math.sin(a):.1f}" x2="{cx + 34 * math.cos(a):.1f}" '
                 f'y2="{cy + 34 * math.sin(a):.1f}" stroke="{TEAL}" stroke-width="2.5" marker-end="url(#at)"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>')
    b.append(lines_(20, 326, ["6 cameras at the room centre;", "each also attends to its left", "and right neighbour view"], 15))
    b.append('<rect x="20" y="380" width="22" height="16" fill="url(#hatch)" stroke="#a5a49a"/>')
    b.append(text(50, 393, "unseen → holes for stage 2", 15, "start", fill=INK2))
    # one synced step
    b.append(text(330, 24, "One synced denoising step, all 6 views in parallel", 17, "start", "bold", INK))
    b.append(box(330, 40, 250, 96, "1  Predict", ["U-Net guesses each", "view’s clean image x̂₀"], kind=DIFF))
    b.append(box(612, 40, 250, 96, "2  Project", ["decode, paint onto UV", "→ 6 partial textures"]))
    b.append(box(894, 40, 250, 96, "3  Merge", ["per-texel weighted average;", "head-on views count more"]))
    b.append(box(894, 176, 250, 96, "4  Render back", ["merged texture into", "each view, encode → x̃₀"]))
    b.append(box(612, 176, 250, 96, "5  Step", ["DDPM step toward x̃₀", "instead of x̂₀"]))
    b.append(path("M580,88 H606"))
    b.append(path("M862,88 H888"))
    b.append(path("M1019,136 V170"))
    b.append(path("M894,224 H868"))
    b.append(path("M612,224 H455 V142"))
    b.append(text(533, 214, "next step", 15, fill=MUTED))
    # schedule
    b.append(text(330, 304, "When views are synced (noise level T → 0, 50 DDPM steps)", 16, "start", "bold", INK))
    x0, W, y = 330, 810, 316
    segs = [(0.1, "#e7e6e1", "plain", INK2), (0.4, TEAL, "sync every step", "#fff"), (0.2, "url(#alt)", "alternate", INK),
            (0.3, "#e7e6e1", "plain", INK2)]
    x = x0
    for frac, fill, lab, tc in segs:
        w = frac * W
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="34" fill="{fill}" stroke="#fff" stroke-width="2"/>')
        if lab == "alternate":
            b.append(f'<rect x="{x + w / 2 - 46:.1f}" y="{y + 6}" width="92" height="22" rx="4" fill="#fff" fill-opacity=".9"/>')
        b.append(text(x + w / 2, y + 23, lab, 16, weight="bold", fill=tc))
        x += w
    for t, frac in (("T", 0), ("0.9T", .1), ("0.5T", .5), ("0.3T", .7), ("0", 1)):
        anchor = "start" if frac == 0 else "end" if frac == 1 else "middle"
        b.append(text(x0 + frac * W, 372, t, 15, anchor, fill=MUTED))
    b.append(text(x0 + W, 394, "merge weight exponent rises 1 → 6: soft blend → best view wins", 15, "end", fill=MUTED))
    write("roompainter-mvis.svg", svg(1150, 402, "\n".join(b)))


def roompainter_mvrs():
    import math
    b = []
    cx, cy = 180, 172
    b.append(f'<circle cx="{cx}" cy="{cy}" r="122" fill="none" stroke="#d2d1c7" stroke-width="1.5" stroke-dasharray="4 5"/>')
    b.append('<rect x="125" y="132" width="110" height="36" fill="url(#hatch)"/>')
    b.append('<rect x="125" y="168" width="110" height="44" fill="#6b8fb3"/>')
    b.append(f'<rect x="125" y="132" width="110" height="80" rx="4" fill="none" stroke="{INK}" stroke-width="2"/>')
    b.append(text(180, 196, "stage-1 paint", 13, fill="#fff", weight="bold"))
    for k in range(9):
        a = math.radians(-90 + k * 40)
        x, y = cx + 122 * math.cos(a), cy + 122 * math.sin(a)
        b.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x - 24 * math.cos(a):.1f}" y2="{y - 24 * math.sin(a):.1f}" '
                 f'stroke="{TEAL}" stroke-width="2.5" marker-end="url(#at)"/>')
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{TEAL}"/>')
    b.append(text(180, 326, "object rendered alone,", 15, fill=INK2))
    b.append(text(180, 346, "9 cameras (12 for the room frame)", 15, fill=INK2))
    b.append('<rect x="30" y="362" width="22" height="16" fill="url(#hatch)" stroke="#a5a49a"/>')
    b.append(text(60, 375, "hole: no centre camera saw it (P = 0)", 15, "start", fill=INK2))
    # per-step loop
    b.append(text(400, 24, "Every step, all of this object’s views in parallel", 17, "start", "bold", INK))
    b.append(box(400, 40, 170, 90, "Predict", ["attends to all", "of its views"], kind=DIFF, ts=18, rs=15))
    b.append(box(590, 40, 170, 90, "Sync", ["project, merge,", "render back"], ts=18, rs=15, dashed=True))
    b.append(box(780, 40, 170, 90, "DDPM step", ["for every view"], ts=18, rs=15))
    b.append(box(970, 40, 170, 90, "Mask", ["noise the old paint,", "paste it where P = 1"], ts=18, rs=15))
    for x in (570, 760, 950):
        b.append(path(f"M{x},85 H{x + 14}"))
    b.append(path("M1055,130 V160 H485 V134"))
    b.append(text(770, 180, "next step", 15, fill=MUTED))
    # phases
    b.append(text(400, 226, "Phases (noise level T → 0)", 16, "start", "bold", INK))
    x0, W, y = 400, 740, 238
    segs = [(0.2, "#cfe9df", "early · T→0.8T", INK), (0.3, TEAL, "middle · 0.8T→0.5T", "#fff"), (0.5, "#e7e6e1", "end · 0.5T→0", INK)]
    desc = [["mask only:", "holes grow to", "match old paint"],
            ["mask + sync:", "holes fill the same", "way in every view"],
            ["no mask (synced as in stage 1):", "everything is redrawn, which", "sharpens the stage-1 areas"]]
    x = x0
    for (frac, fill, lab, tc), d in zip(segs, desc):
        w = frac * W
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="34" fill="{fill}" stroke="#fff" stroke-width="2"/>')
        b.append(text(x + w / 2, y + 23, lab, 15, weight="bold", fill=tc))
        b.append(lines_(x + w / 2, y + 60, d, 15, anchor="middle"))
        x += w
    write("roompainter-mvrs.svg", svg(1150, 382, "\n".join(b)))


# ---------------------------------------------------------------- summary
def summary_map():
    b = []
    X0, X1, Y0, Y1 = 80, 600, 380, 30
    b.append(f'<line x1="340" y1="{Y1}" x2="340" y2="{Y0}" stroke="#e1e0d9" stroke-width="1.5" stroke-dasharray="6 5"/>')
    b.append(f'<line x1="{X0}" y1="205" x2="{X1}" y2="205" stroke="#e1e0d9" stroke-width="1.5" stroke-dasharray="6 5"/>')
    b.append(path(f"M{X0},{Y0} H{X1}", color=INK2))
    b.append(path(f"M{X0},{Y0} V{Y1}", color=INK2))
    b.append(text(X0, 404, "one view after another", 15, "start", fill=MUTED))
    b.append(text(X1, 404, "all views jointly", 15, "end", fill=MUTED))
    b.append(text(340, 430, "how views are combined", 16, weight="bold", fill=INK))
    b.append(text(40, 205, "time per scene", 16, weight="bold", fill=INK, extra='transform="rotate(-90 40 205)"'))
    b.append(text(64, 374, "minutes", 15, "start", fill=MUTED, extra='transform="rotate(-90 64 374)"'))
    b.append(text(64, 34, "hours", 15, "end", fill=MUTED, extra='transform="rotate(-90 64 34)"'))
    pts = [("Text2Tex", "single mesh", 130, 335, "start", METHOD["text2tex"]),
           ("RoomTex", "room shell + objects, panorama", 220, 262, "start", METHOD["roomtex"]),
           ("RoomPainter", "room, then each object", 500, 330, "end", METHOD["roompainter"]),
           ("SceneTex", "one field, instance-aware", 520, 90, "end", METHOD["scenetex"])]
    for name, sub, x, y, anchor, col in pts:
        b.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{col}" stroke="#fff" stroke-width="2.5"/>')
        dx = 18 if anchor == "start" else -18
        b.append(text(x + dx, y - 3, name, 18, anchor, "bold", col))
        b.append(text(x + dx, y + 17, sub, 14, anchor, fill=MUTED))
    write("summary-map.svg", svg(620, 440, "\n".join(b)))


if __name__ == "__main__":
    setup_room()
    t2t_pipeline()
    t2t_partition()
    roomtex_pano()
    roomtex_object()
    scenetex_field()
    scenetex_vsd()
    roompainter_mvis()
    roompainter_mvrs()
    summary_map()
