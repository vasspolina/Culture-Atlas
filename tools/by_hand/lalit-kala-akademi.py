"""Lalit Kala Akademi, New Delhi: Rabindra Bhavan, 35 Ferozeshah Road (Habib Rahman, foundation stone laid by
President Rajendra Prasad on 14 April 1959, opened 1961 for Tagore's birth centenary), with the Lalit Kala Galleries
beside it.

Rabindra Bhavan houses all three national academies (Lalit Kala, Sahitya, Sangeet Natak); no other drawing of it
exists in tools/by_hand, so this is the one, and the other two academies should reuse it with runpy if they are added.
The office building is three narrow wings meeting at an entrance hub: one running north-north-west towards Ferozeshah
Road, one east, one south-west. Each is a ground floor and three upper floors of exposed brick between continuous white
concrete chajjas, with stone end walls and a thin flat roof slab that overhangs all round; the garden front curves.
A folded white concrete arcade leads from the Ferozeshah Road gate to the entrance. The Lalit Kala Galleries stand on
their own by the road, north-east of the wings: two storeys, a recessed ground floor with concrete jaali panels and a
red brick upper band under an overhanging roof.

Sources: OpenStreetMap (way 351561103, the three-winged office building; way 581467208, the gallery, tagged
tourism=gallery; way 656933878, the Rabindra Bhavan compound) for the plan, taken over as it is; Wikimedia Commons
photographs in "Category:Rabindra Bhavan, New Delhi" ("Rabindra Bhawan, Delhi.jpg", "Lalit Kala Gallery, Delhi.jpg",
and "Rabindra Bhavan, an institute of Art and Culture in New Delhi" 01, 03, 05, 08, 12, 18, 20) for floors, roof and
arcade; the foundation plaque (photo 08) for the date. Published: architect and dates. Estimated from the photographs:
four storeys at about 3.7 m (a Rahman study gives 12 ft floor to floor), so the wings' walls 15 m and the roof slab
15 to 16 m with a 1.5 m overhang; the gallery 8.5 m with its roof slab to 9.3 m; the arcade 4.5 m high, 5 m wide,
its line along the north wing's east face estimated from the photographs (the gate is just west of the gallery).

`along` runs east, `out` runs south (bearing 90 at the pin); the points below are written as (east, north) metres
from the pin. The pin stands in the forecourt by the gate, about 12 m from the gallery and 40 m north of the office
building's hub.
"""

TOP = 15.0       # the wings' walls
SLAB = 1.0       # their roof slab
EAVE = 1.5       # its overhang

NORTH_WING = [(-25.9, -13.8), (-9.8, -5.8), (7.5, -37.4), (-10.6, -44.4), (-12.0, -41.4)]
EAST_WING = [(7.5, -37.4), (32.2, -39.9), (41.3, -40.8), (40.9, -59.3), (11.9, -57.6), (8.7, -58.1), (6.2, -59.5),
             (4.0, -61.6)]
SOUTH_WING = [(4.0, -61.6), (-12.0, -85.0), (-28.1, -74.7), (-11.7, -51.3), (-10.3, -48.1), (-10.6, -44.4)]
HUB = [(7.5, -37.4), (4.0, -61.6), (-10.6, -44.4)]
OUTLINE = [(-25.9, -13.8), (-9.8, -5.8), (7.5, -37.4), (32.2, -39.9), (41.3, -40.8), (40.9, -59.3), (11.9, -57.6),
           (8.7, -58.1), (6.2, -59.5), (4.0, -61.6), (-12.0, -85.0), (-28.1, -74.7), (-11.7, -51.3), (-10.3, -48.1),
           (-10.6, -44.4), (-12.0, -41.4)]
GALLERY = [(11.9, 2.5), (27.3, 11.7), (55.9, -5.6), (55.1, -24.0), (37.1, -23.3), (22.1, -22.7)]


def grow(pts, d):
    """The polygon with every edge moved out by d metres (corners mitred)."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sign = -1 if area > 0 else 1        # counter-clockwise: outward is to the right of each edge
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        nx, ny = sign * -(y1 - y0) / L, sign * (x1 - x0) / L
        lines.append(((x0 + nx * d, y0 + ny * d), (x1 - x0, y1 - y0)))
    out = []
    for i in range(n):
        (p, r), (q, s) = lines[i - 1], lines[i]
        cross = r[0] * s[1] - r[1] * s[0]
        if abs(cross) < 1e-9:
            out.append(q)
            continue
        t = ((q[0] - p[0]) * s[1] - (q[1] - p[1]) * s[0]) / cross
        out.append((p[0] + r[0] * t, p[1] + r[1] * t))
    return out


def draw(h):
    s = h.site(90)

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def strip(a, b, width):
        (x0, y0), (x1, y1) = a, b
        L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        nx, ny = -(y1 - y0) / L * width / 2, (x1 - x0) / L * width / 2
        return ring([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])

    p = []
    for wing in (NORTH_WING, EAST_WING, SOUTH_WING):
        p.append(h.part(ring(wing), 0, TOP))
        p.append(h.part(ring(grow(wing, EAVE)), TOP, TOP + SLAB))
    p.append(h.part(ring(HUB), 0, TOP + SLAB))
    # the lift and water tank housing over the hub
    p.append(h.part(ring([(-2.5, -44.0), (3.5, -44.0), (3.5, -50.0), (-2.5, -50.0)]), TOP + SLAB, TOP + SLAB + 2.5))

    # the Lalit Kala Galleries: ground floor set back, the brick upper floor, the roof slab
    p.append(h.part(ring(grow(GALLERY, -1.5)), 0, 4.0))
    p.append(h.part(ring(GALLERY), 4.0, 8.5))
    p.append(h.part(ring(grow(GALLERY, 1.2)), 8.5, 9.3))

    # the folded concrete arcade from the gate to the entrance, along the north wing's east face
    p.append(h.part(strip((4.0, 9.0), (-2.0, -4.0), 5.0), 0, 4.5))
    p.append(h.part(strip((-2.0, -4.0), (10.0, -26.0), 5.0), 0, 4.5))

    return {
        'o': [ring(OUTLINE), ring(GALLERY)],
        'p': p,
        'v': 200,
        'g': [
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#######.',
            '.##.#.#.##.',
            '.#.#.#.#.#.',
        ],
    }
