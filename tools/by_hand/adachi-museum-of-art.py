"""Adachi Museum of Art, New Wing (新館), Yasugi, Shimane (Hazama Corporation, design and build; opened 2010).

The pin stands on the New Wing, built for the museum's 40th anniversary to show contemporary Japanese painting. It sits
across the public road from the main building and its garden, in the coach park, and is reached by a tunnel under the
road; no building joins it above ground. The main building (west of the road, beside the garden) is not drawn here.
Published (Japan Federation of Construction Contractors sustainable-building sheet 19-004, 2010): reinforced concrete,
one basement and two storeys above ground, 2,854 m2 added; a ground floor of exposed board-marked concrete columns and
an upper floor of white plaster walls with narrow slit windows, after the main building's castle-like finish.
The footprint is OpenStreetMap's (way 586693768, "Adachi Museum of Art Annex"), 55 m by 30 m, which matches the roof
seen in the GSI and Esri aerial photographs: a flat roof with plant in its middle. The section is from the photograph
from the coach park (Wikimedia Commons, "Furukawacho, Yasugi, Shimane Prefecture 692-0064, Japan - panoramio (12).jpg"):
the 30 m north-east end with the museum's name, a thick flat roof on beam ends far out over the walls, a white upper
storey, a thin canopy over part of the ground floor. Heights are estimated from that photograph's proportions (the end
is about 2.5 times as wide as it is high): roof top about 12.2 m, the upper storey from 4.7 m, eaves about 1.6 m deep.
The low dark-roofed shed south-east of it (way 586693769, mapped as a warehouse, 3.5 m away) is left out.
`along` runs up the building's long side from its south-west end (by the road) to the north-east end (the coach park);
`out` runs south-east from its south-east face, so the building lies at negative out.
"""


def inset(pts, d):
    """The polygon pts (along, out) moved inwards by d on every side; corners where the moved sides meet."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sign = 1 if area > 0 else -1
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        dx, dy = x1 - x0, y1 - y0
        ln = (dx * dx + dy * dy) ** 0.5
        nx, ny = -dy / ln * sign, dx / ln * sign      # inward normal
        lines.append(((x0 + nx * d, y0 + ny * d), (dx, dy)))
    out = []
    for i in range(n):
        (p, r), (q, s) = lines[i - 1], lines[i]
        den = r[0] * s[1] - r[1] * s[0]
        t = ((q[0] - p[0]) * s[1] - (q[1] - p[1]) * s[0]) / den
        out.append((p[0] + t * r[0], p[1] + t * r[1]))
    return out


def draw(h):
    s = h.site(55, 35.3806553, 133.1951224)       # the south corner of the mapped roof
    part = h.part
    # The roof's edge, as OpenStreetMap maps it: a notch at the road end and a small step at the coach-park end.
    roof = [(0, 0), (55.2, 0), (55.2, -16.75), (53.8, -16.8), (53.8, -30.45), (3.2, -30.6), (3.3, -12.25), (0, -12.25)]
    wall = inset(roof, 1.6)
    p = []
    # Ground floor: concrete columns and set-back walls, with a thin grey canopy round it below the upper storey.
    p.append(part(s.ring(inset(roof, 2.0)), 0, 4.7))
    p.append(part(s.ring(inset(roof, 0.8)), 4.0, 4.6))
    # Upper storey: the white plastered galleries.
    p.append(part(s.ring(wall), 4.6, 11.2))
    # The thick flat roof, out to the mapped edge.
    p.append(part(s.ring(roof), 11.2, 12.2))
    # Plant in the middle of the roof, behind a screen.
    p.append(part(s.box(18, 35, -21, -9), 12.2, 13.6))
    p.append(part(s.box(45, 52, -27, -19), 12.2, 13.2))
    o = s.ring(roof)
    # Its mark: the end on the coach park, the deep roof on its beam ends, the slit windows, the canopy.
    mark = ['###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.#########.',
            '#######.##.',
            '.######..#.',
            '.######..#.',
            '###########']
    # Seen from the coach park, as in the photograph: the camera looks south-west at the north-east end.
    return {'o': [o], 'p': p, 'v': 245, 'g': mark}
