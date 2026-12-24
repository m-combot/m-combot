"""Draws every picture of this profile.

A loss surface is sliced into layers, the way a 3D printer would build it, so
each layer edge is a contour line. A small racing drone then runs gradient
descent with momentum on it. Nothing is placed by hand except the labels.

Run `python draw.py` to regenerate assets/. Requires numpy and contourpy.
"""
import re
from pathlib import Path

import numpy as np
from contourpy import FillType, contour_generator

LAYERS, DZ = 17, 10.5  # number of printed layers and their height in pixels
A, B = 372, 186        # half width and half depth of the isometric tile

THEMES = {
    "light": dict(card="#edf4f2", ink="#1f2328", soft="#46525c", low="#0b4a5a", high="#d3ece4", bed="#e4e9ec", path="#e8590c", mark="#c2410c", number="#ffffff"),
    "dark": dict(card="#131c23", ink="#f0f6fc", soft="#b1bac4", low="#0c3b49", high="#9fe3d6", bed="#1c242d", path="#ff922b", mark="#ff922b", number="#16191d"),
}

# The three steps of the header: school, then one short line. The last one is only planned.
SCHOOLS = {
    "en": [
        ("Lycée Chateaubriand", "Preparatory classes, 2023–2025"),
        ("École Centrale de Lille", "Engineering degree, since 2025"),
        ("KTH", "Machine Learning, planned for 2027"),
    ],
    "fr": [
        ("Lycée Chateaubriand", "Prépa MPSI-MP, 2023-2025"),
        ("École Centrale de Lille", "Formation d'ingénieur, depuis 2025"),
        ("KTH", "Machine Learning, prévu en 2027"),
    ],
}
TITLES = {
    "en": "Morgan Combot. A drone flies down a relief, from Lycée Chateaubriand to École Centrale de Lille, with KTH ahead.",
    "fr": "Morgan Combot. Un drone descend un relief, du Lycée Chateaubriand à l'École Centrale de Lille, avec KTH pour la suite.",
}
# Header layouts. relief: x, y, scale. The tall one is for phones.
LAYOUTS = {
    "wide": dict(size=(1200, 560), relief=(850, 216, .80), name=(52, 116, 72), rows=(74, 252, 104), school=36, note=26, drone=1.15),
    "tall": dict(size=(560, 800), relief=(280, 262, .64), name=(28, 84, 66), rows=(50, 560, 88), school=32, note=25, drone=1.35),
}


# ---------------------------------------------------------------- the surface

def loss(u, v):
    def bump(cu, cv, size, width):
        return size * np.exp(-((u - cu) ** 2 + (v - cv) ** 2) / (2 * width ** 2))
    bowl = 0.95 * (u - 0.84) ** 2 + 0.80 * (v - 0.36) ** 2
    return bowl + bump(0.42, 0.16, 0.26, 0.13) + bump(0.62, 0.55, 0.06, 0.07) - bump(0.36, 0.66, 0.17, 0.15)


GRID = np.linspace(0, 1, 161)
SURFACE = loss(*np.meshgrid(GRID, GRID))
LOW, HIGH = SURFACE.min(), SURFACE.max()


def height(u, v):
    return np.clip((loss(u, v) - LOW) / (HIGH - LOW), 0, 1.15) * LAYERS * DZ


def gradient(p, h=1e-5):
    u, v = p
    return np.array([loss(u + h, v) - loss(u - h, v), loss(u, v + h) - loss(u, v - h)]) / (2 * h)


def descend(start, lr, momentum, steps):
    points, velocity = [np.array(start, float)], np.zeros(2)
    for _ in range(steps):
        velocity = momentum * velocity - lr * gradient(points[-1])
        points.append(points[-1] + velocity)
        if not (-0.2 < points[-1][0] < 1.2 and -0.2 < points[-1][1] < 1.2):
            break
    return np.array(points)


# ----------------------------------------------------------------- projection

def project(u, v, z=0.0):
    """Isometric view. (0, 0) is the back corner of the tile."""
    u, v = np.asarray(u, float), np.asarray(v, float)
    return np.column_stack([(u - v) * A, (u + v) * B - z])


def on_surface(points, lift=0.0):
    return project(points[:, 0], points[:, 1], height(points[:, 0], points[:, 1]) + lift)


def d(points, close=False):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")


def mix(a, b, t):
    ca, cb = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) for c in (a, b))
    return "#" + "".join(f"{int(round(x)):02x}" for x in ca + (cb - ca) * t)


# ------------------------------------------------------------------- drawings

def terrain(c, printing=True):
    slicer = contour_generator(GRID, GRID, SURFACE, fill_type=FillType.OuterOffset)
    out = f'<path d="{d(project([-.05, 1.05, 1.05, -.05], [-.05, -.05, 1.05, 1.05], -6), True)}" fill="{c["bed"]}"/>'
    for i in range(LAYERS):
        level = LOW - 1 if i == 0 else LOW + (HIGH - LOW) * i / LAYERS
        shape = ""
        for points, offsets in zip(*slicer.filled(level, HIGH + 1)):
            for a, b in zip(offsets[:-1], offsets[1:]):
                ring = points[a:b - 1]
                border = np.isin(ring, (0.0, 1.0))
                edge = border.any(axis=1)
                ends = edge & ~(np.roll(edge, 1) & np.roll(edge, -1))
                keep = border.all(axis=1) | ends | (~edge & (np.arange(len(ring)) % 3 == 0))
                shape += d(project(*ring[keep].T, i * DZ), True)
        top = mix(c["low"], c["high"], (i / (LAYERS - 1)) ** 0.8)
        side = mix(top, "#04161c", 0.42)
        seam = mix(side, top, .3)
        delay = f' style="animation-delay:{i * 0.09:.2f}s"' if printing else ""
        out += (
            f'<defs><path id="l{i}" d="{shape}"/></defs><g fill-rule="evenodd" stroke-width="3.6" stroke-linejoin="round" class="layer"{delay}>'
            f'<use href="#l{i}" y="-1.8" fill="{side}" stroke="{side}"/>'
            f'<use href="#l{i}" y="{-DZ / 2:.1f}" fill="{seam}" stroke="{seam}"/>'
            f'<use href="#l{i}" y="{1.8 - DZ:.1f}" fill="{side}" stroke="{side}"/>'
            f'<use href="#l{i}" y="{-DZ:.1f}" fill="{top}" stroke="{top}" stroke-width="1"/></g>\n'
        )
    return out


def motor(x, y, k):
    return (
        f'<g transform="translate({x} {y})"><path d="M-8 -5v9a8 4 0 0 0 16 0v-9z" fill="#c92a2a"/>'
        f'<path d="M-8 -9v9a8 4 0 0 0 16 0v-9z" fill="#f1f3f5"/><ellipse cy="-9" rx="8" ry="4" fill="#dee2e6"/>'
        f'<ellipse cy="-13" rx="27" ry="10" fill="#fff" fill-opacity=".38" stroke="#fff" stroke-opacity=".75"/>'
        f'<path class="prop p{k}" d="M-26 -13Q-12 -19 0 -13Q12 -7 26 -13Q12 -14 0 -13Q-12 -12 -26 -13Z" fill="#fff"/>'
        f'<path d="M-3 -18h6v6h-6z" fill="#e03131"/></g>'
    )


def drone():
    """My own quad: white shell, round camera, white motors with red nuts."""
    return (
        motor(14, -17, 0) + motor(-46, -7, 1)
        + '<path d="M-46 0L46 6M14 -10L-14 20" stroke="#212529" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M-23 6C-25 -16 -8 -27 7 -25C21 -24 27 -13 24 0C22 11 12 16 0 16C-12 16 -22 14 -23 6Z" fill="#f8f9fa" stroke="#868e96" stroke-width="1.2"/>'
        '<path d="M-23 6C-22 14 -12 16 0 16C12 16 22 11 24 0C15 9 -8 12 -23 6Z" fill="#ced4da"/>'
        '<circle cx="13" cy="-9" r="9.5" fill="#dee2e6" stroke="#868e96"/><circle cx="14" cy="-9" r="6.8" fill="#16191d"/>'
        '<circle cx="16" cy="-11.500" r="2" fill="#74c0fc"/><circle cx="-6" cy="-10" r="2" fill="#343a40"/>'
        + motor(-14, 18, 2) + motor(46, 6, 3)
    )


def flight(name, points, lift, start, end, total):
    """CSS keyframes that move an element along points, by distance travelled."""
    length = np.r_[0, np.cumsum(np.hypot(*np.diff(points, axis=0).T))]
    frames = ""
    for t in np.linspace(0, 1, 41):
        s = t * t * (3 - 2 * t) * length[-1]
        x, y = np.interp(s, length, points[:, 0]), np.interp(s, length, points[:, 1])
        frames += f"{(start + t * (end - start)) / total * 100:.2f}%{{transform:translate({x:.1f}px,{y - lift:.1f}px)}}"
    x, y = points[0]
    first = f"0%{{transform:translate({x:.1f}px,{y - lift:.1f}px)}}"
    x, y = points[-1]
    return f"@keyframes {name}{{{first}{frames}100%{{transform:translate({x:.1f}px,{y - lift:.1f}px)}}}}"


def trace(start, end, total):
    frames = "0%{stroke-dashoffset:1}"
    for t in np.linspace(0, 1, 21):
        frames += f"{(start + t * (end - start)) / total * 100:.2f}%{{stroke-dashoffset:{1 - t * t * (3 - 2 * t):.3f}}}"
    return f"@keyframes trace{{{frames}100%{{stroke-dashoffset:0}}}}"


BASE_CSS = """
text{font-family:-apple-system,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif}
@keyframes print{from{opacity:0;transform:translateY(-26px)}to{opacity:1;transform:none}}
@keyframes show{from{opacity:0}to{opacity:1}}
@keyframes spin{from{transform:scaleX(1)}50%{transform:scaleX(.12)}to{transform:scaleX(1)}}
@keyframes hover{from{transform:translateY(-3px)}to{transform:translateY(4px)}}
@keyframes turn{to{transform:rotate(360deg)}}
"""
MOVING = """
.layer{animation:print .45s ease-out both}
.prop{animation:spin .22s linear infinite}.p1,.p2{animation-delay:-.1s}
.bob{animation:hover 1.5s ease-in-out infinite alternate}
"""


def svg(box, title, css, moving, body):
    x, y, w, h = box
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" role="img" aria-label="{title}">\n'
        f"<style>{BASE_CSS}{css}\n@media (prefers-reduced-motion:no-preference){{{MOVING}{moving}}}</style>\n{body}\n</svg>\n"
    )


def flyer(points, lift, scale):
    x, y = points[-1]
    shadow = f'<g class="shade" style="transform:translate({x:.1f}px,{y:.1f}px)"><ellipse rx="{34 * scale:.0f}" ry="{13 * scale:.0f}" fill="#04161c" fill-opacity=".38"/></g>'
    body = f'<g class="fly" style="transform:translate({x:.1f}px,{y - lift:.1f}px)"><g class="bob"><g transform="scale({scale})">{drone()}</g></g></g>'
    return shadow, body


def marker(c, x, y, n, r, planned=False):
    """A numbered stop, the same on the relief and in the list. Hollow if only planned."""
    fill, ink = (c["card"], c["ink"]) if planned else (c["mark"], c["number"])
    return (
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{c["mark"]}" stroke-width="{r * .2:.1f}"/>'
        f'<text x="{x:.1f}" y="{y + r * .42:.1f}" font-size="{r * 1.2:.1f}" font-weight="700" text-anchor="middle" fill="{ink}">{n}</text>'
    )


def hero(c, lang, layout):
    track = descend((0.05, 0.42), lr=0.005, momentum=0.905, steps=200)
    track = track[:int(np.argmax(np.hypot(*(track - track_minimum()).T) < 0.02)) + 1]
    now = int(np.argmax(track[:, 0] > 0.45))
    done, ahead = on_surface(track[:now + 1]), on_surface(track[now:])
    f = LAYOUTS[layout]
    (w, h), (rx, ry, scale), (nx, ny, size), (lx, ly, step) = f["size"], f["relief"], f["name"], f["rows"]
    lift = 62 * f["drone"]
    shadow, body = flyer(done, lift, f["drone"])
    r = 19
    stops = "".join(marker(c, *p, i + 1, r / scale, i == 2) for i, p in enumerate((done[0], done[-1], ahead[-1])))
    moving = (
        ".late{animation:show .6s 1.9s both}.ahead{animation:show .8s 5.4s both}"
        ".done{stroke-dasharray:1;animation:trace 5.4s linear both}"
        ".fly{animation:fly 5.4s linear both}.shade{animation:shade 5.4s linear both}"
        + trace(2.2, 5.2, 5.4) + flight("fly", done, lift, 2.2, 5.2, 5.4) + flight("shade", done, 0, 2.2, 5.2, 5.4)
    )
    stroke = f'fill="none" stroke="{c["path"]}" stroke-width="{5.5 / scale:.1f}" stroke-linecap="round" stroke-linejoin="round"'
    rows = (
        f'<path d="M{lx} {ly}v{step}" stroke="{c["mark"]}" stroke-width="4"/>'
        f'<path d="M{lx} {ly + step + r + 10}v{step - 2 * r - 14}" stroke="{c["mark"]}" stroke-width="5" stroke-linecap="round" stroke-dasharray=".1 11"/>'
    )
    for i, (school, note) in enumerate(SCHOOLS[lang]):
        y = ly + i * step
        rows += (
            marker(c, lx, y, i + 1, r, i == 2)
            + f'<text x="{lx + 38}" y="{y + 7}" font-size="{f["school"]}" font-weight="700" fill="{c["ink"]}">{school}</text>'
            f'<text x="{lx + 38}" y="{y + 7 + f["note"] * 1.3:.0f}" font-size="{f["note"]}" fill="{c["soft"]}">{note}</text>'
        )
    return svg(
        (0, 0, w, h), TITLES[lang], "", moving,
        f'<rect width="{w}" height="{h}" rx="20" fill="{c["card"]}"/>'
        f'<g transform="translate({rx} {ry}) scale({scale})">'
        + terrain(dict(c, bed=mix(c["card"], c["low"], .13)))
        + f'<path class="ahead" d="{d(ahead)}" {stroke} stroke-dasharray=".1 {13 / scale:.0f}"/>'
        + f'<path class="done" pathLength="1" d="{d(done)}" {stroke}/><g class="late">{shadow}{stops}{body}</g></g>'
        + f'<text x="{nx}" y="{ny}" font-size="{size}" font-weight="700" letter-spacing="-2" fill="{c["ink"]}">Morgan Combot</text>{rows}'
    )


def two_themes(light, dark):
    """Merge two drawings that differ only by their colours into one file that follows the theme.

    GitHub replaces any <source> rule that mentions the colour scheme, so a rule
    cannot ask for "phone and dark". The phone header handles both by itself.
    """
    colour, names = re.compile(r"#[0-9a-f]{6}\b"), {}
    pairs = zip(colour.findall(light), colour.findall(dark), strict=True)
    merged = colour.sub(lambda _: f"var(--{names.setdefault(next(pairs), f'c{len(names)}')})", light)
    first, second = ("".join(f"--{name}:{pair[k]};" for pair, name in names.items()) for k in (0, 1))
    return merged.replace("<style>", f"<style>:root{{{first}}}@media (prefers-color-scheme:dark){{:root{{{second}}}}}", 1)


def experiment(c, lr, title):
    """One learning rate, in a loop."""
    track = descend((0.05, 0.42), lr=lr, momentum=0.6, steps=45)
    line = on_surface(track)
    shadow, body = flyer(line, 50, 0.95)
    if track[-1].max() > 1.05:  # off the map, so nothing left to cast a shadow on
        shadow = ""
    gu, gv = track_minimum()
    goal = on_surface(np.array([[gu, gv]]))[0]
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.500"/>' for x, y in line)
    moving = (
        ".done{stroke-dasharray:1;animation:trace 7s linear infinite}.fly{animation:fly 7s linear infinite}.shade{animation:shade 7s linear infinite}"
        + trace(0.6, 4.8, 7) + flight("fly", line, 50, 0.6, 4.8, 7) + flight("shade", line, 0, 0.6, 4.8, 7)
    )
    x, y = goal
    return svg(
        (-440, -215, 890, 625), title, "", moving.replace(".layer", ".none") + ".layer{animation:none}",
        terrain(c, printing=False)
        + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="none" stroke="#ffffff" stroke-width="10"/><circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="none" stroke="{c["path"]}" stroke-width="4"/>'
        + f'<g fill="{c["path"]}" opacity=".6">{dots}</g><path class="done" pathLength="1" d="{d(line)}" fill="none" stroke="{c["path"]}" stroke-width="5" stroke-linejoin="round"/>{shadow}{body}'
    ), track


def track_minimum():
    i, j = np.unravel_index(SURFACE.argmin(), SURFACE.shape)
    return GRID[j], GRID[i]


# ------------------------------------------------------ small printed objects

def box(c, x, y, w, depth, h, t, order=0):
    """A printed block. x and y are its back corner on the bed, in pixels."""
    def p(a, b, z):
        return ((a - b) * 0.866, (a + b) * 0.5 - z)
    top, x2, y2, out = mix(c["low"], c["high"], t), x + w, y + depth, ""
    left, right = mix(top, "#04161c", .3), mix(top, "#04161c", .5)
    out += f'<path d="{d([p(x, y2, 0), p(x2, y2, 0), p(x2, y2, h), p(x, y2, h)], True)}" fill="{left}"/>'
    out += f'<path d="{d([p(x2, y, 0), p(x2, y2, 0), p(x2, y2, h), p(x2, y, h)], True)}" fill="{right}"/>'
    lines = "".join(d([p(x, y2, z), p(x2, y2, z), p(x2, y, z)]) for z in np.arange(7, h, 7))
    out += f'<path d="{lines}" fill="none" stroke="#04161c" stroke-opacity=".22" stroke-width="1.5"/>' if lines else ""
    out += f'<path d="{d([p(x, y, h), p(x2, y, h), p(x2, y2, h), p(x, y2, h)], True)}" fill="{top}"/>'
    return f'<g class="layer" style="animation-delay:{order * .16:.2f}s">{out}</g>'


def bed(c):
    pts = [(0, -96), (166, 0), (0, 96), (-166, 0)]
    return f'<path d="{d(pts, True)}" fill="{c["bed"]}"/>'


def stairs(c):
    """Palier: plateaus, then a step up."""
    out = "".join(box(c, -78 + 39 * i, -45, 39, 90, 118 - 34 * i, 1 - i * .27, 3 - i) for i in range(4))
    return bed(c) + out


def bars(c):
    """Finance: a budget, month after month."""
    out = ""
    for row, heights in enumerate([(96, 62, 120), (48, 78, 34)]):
        for i, h in enumerate(heights):
            hot = (row, i) == (1, 1)
            colors = dict(c, low=c["path"], high=c["path"]) if hot else c
            out += box(colors, -78 + 56 * i, -52 + 58 * row, 40, 40, h, .25 + h / 170, row * 3 + i)
    return bed(c) + out


def turbine(c):
    """Low-tech wiki: a small wind turbine."""
    blade = "M-5 0C-13 -26 -7 -58 0 -74C6 -52 8 -22 5 0Z"
    blades = "".join(f'<path d="{blade}" transform="rotate({a})"/>' for a in (0, 120, 240))
    high = mix(c["low"], c["high"], .95)
    return (
        bed(c) + box(c, -44, -44, 88, 88, 14, .35) + box(c, -27, -27, 54, 54, 28, .6, 1)
        + f'<path class="layer" style="animation-delay:.3s" d="M-8 -26L-4 -122H4L8 -26Q0 -21 -8 -26Z" fill="{mix(c["low"], c["high"], .75)}"/>'
        + f'<g transform="translate(0 -124)"><g class="rotor" fill="{high}" stroke="#04161c" stroke-opacity=".35">{blades}</g><circle r="8" fill="{c["path"]}"/></g>'
    )


def empty(c):
    """What comes next: the first layers of a neural network."""
    out = bed(c) + box(c, -70, -52, 140, 104, 10, .35)
    columns = [(-52, (-34, 0, 34)), (0, (-34, 0, 34)), (52, (-17, 17))]
    def p(a, b, z=14):
        return (a - b) * 0.866, (a + b) * 0.5 - z
    links = "".join(d([p(xa, ya), p(xb, yb)]) for (xa, la), (xb, lb) in zip(columns, columns[1:]) for ya in la for yb in lb)
    out += f'<path d="{links}" stroke="{c["high"]}" stroke-width="1.6" stroke-opacity=".7" stroke-dasharray="4 4" fill="none"/>'
    for k, (x, ys) in enumerate(columns):
        for y in ys:
            a, b = p(x, y)
            color = c["path"] if k == 0 else mix(c["low"], c["high"], .9)
            style = "" if k == 0 else ' fill-opacity=".15" stroke-dasharray="4 3"'
            out += f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="13" ry="8" fill="{color}" stroke="{color}" stroke-width="2"{style}/>'
    return out


OBJECTS = {
    "palier": (stairs, "A printed staircase"),
    "finance": (bars, "Printed bars of different heights"),
    "lowtech": (turbine, "A small printed wind turbine"),
    "next": (empty, "A neural network, only its first layer printed"),
}
RATES = {"small": 0.02, "good": 0.1, "large": 0.5}

if __name__ == "__main__":
    out = Path(__file__).parent / "assets"
    out.mkdir(exist_ok=True)
    goal = np.array(track_minimum())
    for lang in SCHOOLS:
        both = (hero(THEMES[theme], lang, "tall") for theme in ("light", "dark"))
        (out / f"hero-{lang}-tall.svg").write_text(two_themes(*both), encoding="utf-8", newline="\n")
    for theme, c in THEMES.items():
        for lang in SCHOOLS:
            (out / f"hero-{lang}-wide-{theme}.svg").write_text(hero(c, lang, "wide"), encoding="utf-8", newline="\n")
        for name, lr in RATES.items():
            picture, track = experiment(c, lr, f"Gradient descent with a learning rate of {lr}")
            (out / f"rate-{name}-{theme}.svg").write_text(picture, encoding="utf-8", newline="\n")
            if theme == "light":
                gap = np.hypot(*(track - goal).T)
                print(f"{name}: lr={lr}, {len(track) - 1} steps, start gap {gap[0]:.2f}, end gap {gap[-1]:.3f}, within 0.03 at step {int(np.argmax(gap < .03))}, end {track[-1].round(2)}")
        for name, (shape, title) in OBJECTS.items():
            moving = ".rotor{animation:turn 5s linear infinite}"
            (out / f"object-{name}-{theme}.svg").write_text(svg((-170, -205, 340, 305), title, "", moving, shape(c)), encoding="utf-8", newline="\n")
