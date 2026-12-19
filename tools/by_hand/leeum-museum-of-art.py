"""Leeum Museum of Art, Hannam-dong, Seoul (masterplan OMA 1997; built 2002 to 2004): Museum 1 by Mario Botta, Museum 2
by Jean Nouvel, the Samsung Child Education & Culture Center by Rem Koolhaas (OMA), with the shared lobby below ground.

Three buildings round a courtyard on the hillside under the Grand Hyatt. Botta's Museum 1 is a closed terracotta block
with roof lights along its top and, at its east end, the inverted cone: a brick drum that widens as it rises, its top
cut on a slant, high on the north-west side. Nouvel's Museum 2, to the east, is a low box of glass and black-patina
steel gallery boxes under a thin roof slab that overhangs it. Koolhaas's building, to the south, is a long two-storey
glass box (the black concrete box hangs inside it) with a timber deck on its east side. The lobby that joins the three
lies underground and is not drawn.

Sources: the OpenStreetMap ways for the three buildings (Museum 1 split into a thin strip and the cone's circle; Museum
2; the Child Education & Culture Center) and Esri's aerial view, which agree for Museum 2 and the Koolhaas building;
the photographs in Samsung C&T's 2026 article on the building (the night view from the deck looking north-west, the
cone at the block's end from the courtyard, Museum 2's south face) and the Korean Architects (December 2005) project
sheet. Published: storeys above ground (Museum 1 four, Museum 2 two, the Koolhaas building two, all three with three
below), floor areas, the 3,709 m2 built area. Estimated from the photographs and the aerial view: Museum 1's block
21 m high and 17 m deep (OpenStreetMap maps only a 5 to 8 m strip along its north side, too thin for four gallery
floors of about 1,000 m2), the cone 9 m in radius at the ground and 12 m at the top (the mapped circle), its rim 20 m
on the south-east side and 23 m on the north-west; Museum 2 10.4 m to the top of its roof slab, its glass ground storey
set back 2.5 m and the gallery storey 1 m under the slab; the Koolhaas building 10.5 m. All heights from the
courtyard; the hillside rises to the north, which is not drawn.

`along` runs east-north-east (bearing 69.4) along Museum 1's north side, from its north-west corner; `out` runs
south-south-east into the courtyard, towards the Koolhaas building. The cone stands at along = 36, out = 12. The pin
lies in the courtyard between the three buildings.
"""

import math

# The ways OpenStreetMap maps, [lon, lat].
CHILD = [[126.9982757, 37.5380492], [126.9983263, 37.5380146], [126.9988363, 37.5380357], [126.9989175, 37.5380288],
         [126.998988, 37.5382698], [126.9988533, 37.5383328], [126.9987044, 37.5383538], [126.9986045, 37.5383423],
         [126.9983403, 37.5382712], [126.9982943, 37.5382304]]
M2 = [[126.9994055, 37.5382325], [126.9990837, 37.5383459], [126.999077, 37.5385588], [126.9992693, 37.5385402],
      [126.9993491, 37.5386958], [126.9995978, 37.5386115]]
M1_NW = (37.5385349, 126.9984472)   # Museum 1's north-west corner
CONE = (36.1, 12.4)                 # the cone's middle, along / out


def inset(pts, d):
    """A simple polygon, (along, out) corners in either turning, moved inwards by d metres."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    lines = []
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        L = math.hypot(x2 - x1, y2 - y1)
        nx, ny = -(y2 - y1) / L * sgn, (x2 - x1) / L * sgn     # the inward normal
        lines.append(((x1 + nx * d, y1 + ny * d), (x2 - x1, y2 - y1)))
    out = []
    for i in range(n):
        (p, r), (q, s) = lines[i - 1], lines[i]
        den = r[0] * s[1] - r[1] * s[0]
        t = ((q[0] - p[0]) * s[1] - (q[1] - p[1]) * s[0]) / den
        out.append((p[0] + r[0] * t, p[1] + r[1] * t))
    return out


def draw(h):
    s = h.site(69.4, *M1_NW)
    part = h.part
    p = []
    ca, co = CONE

    # Museum 1: the terracotta block, with the roof lights as a low raised band along its middle.
    p.append(part(s.box(0, 41.5, 0, 17), 0, 21.0))
    p.append(part(s.box(3, 33, 4, 13), 21.0, 22.2))
    # The inverted cone: eight bands, each wider than the one below, from 9 m to 12 m in radius.
    n, top = 8, 20.0
    for k in range(n):
        r = 9.0 + 3.0 * (k + 0.5) / n
        p.append(part(s.circle(ca, co, r), top * k / n, top * (k + 1) / n))
    # Its top cut on a slant: the rim rises in steps to the north-west (bearing 315, 245.6 degrees from `along`).
    nw = 315 - 69.4
    p.append(part(s.arc(ca, co, 10.0, 12.0, nw - 100, nw + 100), 20.0, 21.5))
    p.append(part(s.arc(ca, co, 10.0, 12.0, nw - 55, nw + 55), 21.5, 23.0))

    # Museum 2: the glass ground storey set back, the gallery storey, the roof slab over the whole mapped outline.
    m2 = [s.of(q) for q in M2]
    for ring_pts, base, topz in ((inset(m2, 2.5), 0, 4.2), (inset(m2, 1.0), 4.2, 9.0), (m2, 9.0, 10.4)):
        p.append(part(s.ring(ring_pts), base, topz))

    # The Child Education & Culture Center: the two-storey glass box on its mapped outline.
    child = [s.of(q) for q in CHILD]
    p.append(part(s.ring(child), 0, 10.5))

    # The ground covered: Museum 1's block and the foot of the cone as one ring, then Museum 2 and the Koolhaas building.
    m1 = [(0, 0), (41.5, 0), (41.5, 5.2)]
    for i in range(1, 24):
        t = math.radians(-53.1 + (149.3 + 53.1) * i / 24)
        m1.append((ca + 9.0 * math.cos(t), co + 9.0 * math.sin(t)))
    m1 += [(28.37, 17), (0, 17)]
    o = [s.ring(m1), s.ring(m2), s.ring(child)]

    # Its mark: the block and the cone beside it, its slanted rim high on the left.
    mark = ['......####.',
            '......#####',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '#####..###.',
            '#####..###.',
            '#####..###.',
            '###########']
    # As in the night view from the deck: the camera looks north-west at the cone, Museum 2 on the right.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
