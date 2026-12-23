"""Draws the profile banner: my path as a gradient descent on a loss surface.

The contour lines and the trajectory are computed, not drawn by hand.
Run `python banner.py` to regenerate assets/banner-{light,dark}.svg.
Requires numpy and contourpy.
"""
from pathlib import Path

import numpy as np
from contourpy import contour_generator

W, H = 1200, 400
MINIMUM = 8.3  # x position of the minimum

THEMES = {
    "light": dict(bg="#ffffff", ink="#1f2328", soft="#59636e", low="#0b7285", high="#a5c9d1", path="#d9480f"),
    "dark": dict(bg="#0d1117", ink="#f0f6fc", soft="#9198a1", low="#66d9e8", high="#1f4a55", path="#ff922b"),
}


def valley(x):
    return 1.75 + 1.05 * np.tanh(0.55 * (x - 5.2))


def loss(x, y):
    return 1.1 * (y - valley(x)) ** 2 + 0.055 * (x - MINIMUM) ** 2


def gradient(p, h=1e-5):
    x, y = p
    return np.array([
        (loss(x + h, y) - loss(x - h, y)) / (2 * h),
        (loss(x, y + h) - loss(x, y - h)) / (2 * h),
    ])


def descend(start, lr=0.12, momentum=0.86, steps=140):
    points, velocity = [np.array(start, float)], np.zeros(2)
    for _ in range(steps):
        velocity = momentum * velocity - lr * gradient(points[-1])
        points.append(points[-1] + velocity)
        if points[-1][0] >= MINIMUM - 0.05:
            break
    return np.array(points)


def to_px(points):
    points = np.asarray(points, float)
    return np.column_stack([470 + points[:, 0] * 73, H - 20 - points[:, 1] * 100])


def path_data(points):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in to_px(points))


def mix(a, b, t):
    ca, cb = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) for c in (a, b))
    return "#" + "".join(f"{int(round(v)):02x}" for v in ca + (cb - ca) * t)


def render(theme):
    c = THEMES[theme]
    xs, ys = np.linspace(-0.6, 10.1, 220), np.linspace(-0.3, 3.9, 120)
    generator = contour_generator(xs, ys, loss(*np.meshgrid(xs, ys)))
    levels = 0.04 + 5.2 * np.linspace(0, 1, 17) ** 1.7
    contours = "\n".join(
        f'<path d="{path_data(line)}" stroke="{mix(c["low"], c["high"], (i / 16) ** 0.6)}"/>'
        for i, level in enumerate(levels) for line in generator.lines(level)
    )

    track = descend((0.75, 0.35))
    lille = int(np.argmin(np.abs(track[:, 0] - 4.3)))
    stops = [
        (track[0], "Rennes", "2023 · prépa", 18, 6, "start"),
        (track[lille], "Lille", "2025 · Centrale", 20, 34, "start"),
        (track[-1], "Stockholm", "2027 · KTH", 0, -48, "middle"),
    ]
    labels = ""
    for i, (point, city, note, dx, dy, anchor) in enumerate(stops):
        x, y = to_px([point])[0]
        fill = c["bg"] if i == 2 else c["path"]
        labels += (
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{fill}" stroke="{c["path"]}" stroke-width="4"/>'
            f'<g class="label" text-anchor="{anchor}">'
            f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" class="city">{city}</text>'
            f'<text x="{x + dx:.1f}" y="{y + dy + 25:.1f}" class="note">{note}</text></g>\n'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">Morgan Combot. A gradient descent path from Rennes to Lille to Stockholm.</title>
<style>
text {{ font-family: -apple-system, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif; fill: {c["ink"]} }}
.name {{ font-size: 76px; font-weight: 700; letter-spacing: -2px }}
.rule {{ font: 27px ui-monospace, "Cascadia Mono", Consolas, Menlo, monospace; fill: {c["soft"]} }}
.city {{ font-size: 27px; font-weight: 700 }}
.note {{ font-size: 21px; fill: {c["soft"]} }}
.label text {{ paint-order: stroke; stroke: {c["bg"]}; stroke-width: 7px; stroke-linejoin: round }}
@media (prefers-reduced-motion: no-preference) {{
  .done {{ stroke-dasharray: 1; animation: draw 2.2s ease-in-out both }}
  .next {{ animation: show .8s 2.1s ease-out both }}
}}
@keyframes draw {{ from {{ stroke-dashoffset: 1 }} to {{ stroke-dashoffset: 0 }} }}
@keyframes show {{ from {{ opacity: 0 }} to {{ opacity: 1 }} }}
</style>
<defs>
<linearGradient id="fade"><stop offset=".36" stop-color="#000"/><stop offset=".56" stop-color="#fff"/></linearGradient>
<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
</defs>
<g fill="none" stroke-width="1.6" mask="url(#m)">
{contours}
</g>
<g fill="none" stroke="{c["path"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
<path class="done" pathLength="1" d="{path_data(track[:lille + 1])}"/>
<path class="next" stroke-dasharray="1 12" d="{path_data(track[lille:])}"/>
</g>
{labels}<text x="4" y="150" class="name">Morgan</text>
<text x="4" y="230" class="name">Combot</text>
<text x="8" y="290" class="rule">v ← βv − η∇L(θ)</text>
</svg>
'''


if __name__ == "__main__":
    out = Path(__file__).parent / "assets"
    out.mkdir(exist_ok=True)
    for name in THEMES:
        (out / f"banner-{name}.svg").write_text(render(name), encoding="utf-8")
