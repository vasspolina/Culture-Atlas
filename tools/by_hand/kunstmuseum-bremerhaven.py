"""Kunstmuseum Bremerhaven, Karlsburg 1: a freestanding windowless block of dark brick with a flat roof, cut open at
the foot of its street corner by one long shop window and the glazed entrance under a thin canopy.

Sources: the open LoD2 building model of Germany (basemap.de) for the walls, the canopy, the annex and every height;
OpenStreetMap's outline agrees within half a metre; photographs of the street side from both ends
(architektur-bildarchiv.de, bremerhaven.de, whichmuseum.com) and Panoramax street pictures of 2025.
The Kunsthalle opposite (Karlsburg 4) belongs to the same association and is a separate building, not drawn.

Measured: block 18.2 x 19.8 m, 15.4 m high; canopy top 4.6 m; annex at the back 3.3 m.
Estimated from the photographs: the window (1.1 to 4.4 m, 16.6 m long), how far the glass stands back, the tall slit.

along runs from the back to the street (bearing 60); out runs along the street to the south. Heights from the pavement.
"""


def draw(h):
    s = h.site(60, 53.54048, 8.58173)
    P = []

    def box(a0, a1, o0, o1, base, top):
        P.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def ring(pts, base, top):
        P.append(h.part(s.ring(pts), base, top))

    r = .5
    # Foot of the walls, the glass set back at the corner, then the closed block above it.
    ring([(-5.7, -11.4), (7.9, -11.4), (7.9, -11.4 + r), (12.5 - r, -11.4 + r), (12.5 - r, -11), (12.5, -11), (12.5, 8.4), (-5.7, 8.4)], 0, 1.1)
    ring([(-5.7, -11.4), (7.9, -11.4), (7.9, -11.4 + r), (12.5 - r, -11.4 + r), (12.5 - r, 5.2), (12.5, 5.2), (12.5, 8.4), (-5.7, 8.4)], 1.1, 4.4)
    ring([(-5.7, -11.4), (7.2, -11.4), (7.2, -11.4 + r), (7.9, -11.4 + r), (7.9, -11.4), (12.5, -11.4), (12.5, 8.4), (-5.7, 8.4)], 4.4, 12.6)
    box(-5.7, 12.5, -11.4, 8.4, 12.6, 15.4)
    box(8.1, 12.5, -12.9, -11.4, 4.35, 4.6)          # canopy
    box(8.1, 12.2, -12.6, -10.9, 0, .15)             # entrance step
    box(-8.4, -5.7, -11.1, -8.1, 0, 3.3)             # annex at the back
    o = s.ring([(-8.4, -11.1), (-5.7, -11.1), (-5.7, -11.4), (8.1, -11.4), (8.1, -12.9), (12.5, -12.9), (12.5, 8.4), (-5.7, 8.4),
                (-5.7, -8.1), (-8.4, -8.1)])
    return {
        'o': [o],
        'p': P,
        'v': 205,           # from the square to the north-east, at the open corner
        'g': ['.....##....',
              '..#######..',
              '###########',
              '###########',
              '###########',
              '###########',
              '#......#..#',
              '#......#..#',
              '#######..##'],
    }
