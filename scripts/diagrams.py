"""Vector diagrams for a square-lattice iPEPS and an infinite MPS."""

from math import cos, sin, exp


def diagram(chain=False):
    prefix = "chain" if chain else "sheet"
    svg = [
        f'<svg class="network" viewBox="0 0 620 420" role="img" aria-labelledby="{prefix}-title" xmlns="http://www.w3.org/2000/svg">'
    ]
    descr = (
        "An MPS chain with two virtual bonds per site"
        if chain
        else "A square PEPS lattice with four virtual bonds per site"
    )
    svg.append(
        f'<title id="{prefix}-title">{descr}. A short open line at each site is its physical index.</title><defs>'
    )
    for name, colors in [
        ("blue", ["#e2eeff", "#96baff", "#366cec", "#153caa", "#092673"]),
        ("red", ["#fff0d6", "#ffb279", "#fc713c", "#dd4213", "#a92d09"]),
    ]:
        svg.append(f'<radialGradient id="{prefix}-{name}" cx="29%" cy="21%" r="82%">')
        for pos, color in zip([0, 25, 60, 86, 100], colors):
            svg.append(f'<stop offset="{pos}%" stop-color="{color}"/>')
        svg.append("</radialGradient>")
    svg.append(
        f"""<pattern id="{prefix}-grain" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(33)">
    <circle cx=".7" cy=".7" r=".57" fill="#09226b" opacity=".5"/></pattern>
    </defs>"""
    )

    def location(i, j):
        if chain:
            # A single curved path. The vertical leg of each tensor remains open.
            x = 310 + i * 65
            return x, 230 + 78 * sin(i * 0.69) - i * 14, 19 - abs(i) * 1.3
        a, b = i + j, i - j
        x = 314 + (b * 49 + a * 5) * (1 + 0.025 * a)
        y = 207 + a * 24 + 35 * sin(0.74 * b + 0.35 + 0.27 * a) - 9 * cos(0.8 * a) - 6 * b
        radius = 12.3 + 0.87 * a
        return x, y, radius

    def opacity(i, j):
        if chain:
            return max(0.04, 1 - abs(i / 5) ** 3)
        return max(
            0.025, min(1, 1.18 - 0.55 * (abs(i / 3) ** 3 + abs(j / 3) ** 3) + 0.066 * (i + j))
        )

    sites = (
        [(i, 0) for i in range(-5, 6)]
        if chain
        else [(i, j) for i in range(-4, 5) for j in range(-4, 5)]
    )
    focus = (0, 0)
    for i, j in sites:
        for di, dj in ([(1, 0)] if chain else [(1, 0), (0, 1)]):
            pair = i + di, j + dj
            if pair not in sites:
                continue
            x, y, r = location(i, j)
            x1, y1, r1 = location(*pair)
            # Cubic Hermite interpolation through adjacent sites of a projected row.
            x0, y0, _ = location(i - di, j - dj)
            x2, y2, _ = location(i + 2 * di, j + 2 * dj)
            path = f"M{x:.2f} {y:.2f} C{x+(x1-x0)/6:.2f} {y+(y1-y0)/6:.2f} {x1-(x2-x)/6:.2f} {y1-(y2-y)/6:.2f} {x1:.2f} {y1:.2f}"
            selected = focus in [(i, j), pair]
            color = "#c8491d" if selected else "#1c4fbc"
            weight = 2.15 if selected else 1.45
            alpha = (opacity(i, j) * opacity(*pair)) ** 0.5
            svg.append(
                f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{weight}" opacity="{alpha:.2f}"/>'
            )
    for i, j in sorted(sites, key=lambda p: location(*p)[1]):
        x, y, r = location(i, j)
        selected = (i, j) == focus
        tone = "red" if selected else "blue"
        color = "#b43b12" if selected else "#0b3598"
        h = 2.32 * r if not chain else 3.65 * r
        dx = r * 0.38 if not chain else 0
        svg.append(
            f'<g transform="translate({x:.2f} {y:.2f})" opacity="{opacity(i,j):.2f}"><path d="M0 0l{dx:.1f} -{h:.1f}" stroke="{color}" stroke-width="1.55" stroke-linecap="round"/>'
        )
        svg.append(
            f'<circle r="{r:.2f}" fill="url(#{prefix}-{tone})" stroke="{color}" stroke-width=".65"/><circle r="{r:.2f}" fill="url(#{prefix}-grain)"/></g>'
        )
    svg.append("</svg>")
    return "\n".join(svg)
