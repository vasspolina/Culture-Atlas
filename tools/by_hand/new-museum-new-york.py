"""New Museum, 235 Bowery (SANAA, Kazuyo Sejima and Ryue Nishizawa, 2007), with its second building at 231 Bowery
(OMA, Shohei Shigematsu and Rem Koolhaas, with Cooper Robertson; topped out November 2024, opened March 2026).

Sources: the photograph from Prince Street of both buildings head-on (Wallpaper*, March 2026, Alex Fradkin), the view
from the southwest across the Bowery (Wikimedia Commons, "New Museum - 2026 (55379882682).jpg"), a view up the
Bowery front before the addition ("Bowery, New York, NY, USA - panoramio.jpg"), OMA's rendering from above the Bowery,
and OpenStreetMap's outline of 235 Bowery and of its neighbours 229 and 241 Bowery.

Published: SANAA's building has seven storeys, a glazed lobby under six boxes, each shifted off the one below, 174 ft
(53 m) high (OpenStreetMap: 48.4 m); OMA's building has seven floors at the same levels as the old ones and rises to
126 ft (38.4 m) (Architectural Record, 2019), lower than the stack, under a roof that slopes up away from the street
("cut crystal" with "oblique setbacks"), with a triangular glass facet that cuts back the corner of its lower floors
beside the old building to open the entrance plaza. Estimated from the head-on photograph (scaled to the 53 m height):
the box heights and their offsets along the Bowery, the addition's street front at 26.5 m. Estimated without a
measured view: how far the boxes shift back from the Bowery, the depth of the sloping roof (about 16 m) and of the cut
corner at the ground (7 m). The skylight notches cut into OMA's roof are left out.

`along` runs up the Bowery (north-northeast) from the southwest corner of SANAA's building; `out` runs away from the
Bowery, east-southeast. The side lot lines are not square to the Bowery: each point moves 0.1 m south along the street
for every metre back (taken from OpenStreetMap's outline). SANAA's lot runs along 0 to 22.4, OMA's along -15 to 0.
"""


def draw(h):
    s = h.site(15.5, 40.722302, -73.993058)
    part = h.part

    def at(a, o):                       # a point of the skewed lots
        return (a - 0.1 * o, o)

    def poly(pts):
        return s.ring([at(a, o) for a, o in pts])

    def box(a0, a1, o0, o1):
        return poly([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    p = []
    # SANAA: the glazed lobby, then six boxes, each shifted (heights and offsets along the street from the photograph).
    stack = [(0.0, 22.4, 0.0, 32.0, 0.0, 4.5),     # lobby
             (0.0, 22.4, 0.0, 32.0, 4.5, 12.9),    # box 1, the widest
             (0.0, 19.0, 1.5, 32.0, 12.9, 20.0),   # box 2
             (0.0, 18.2, 0.5, 30.0, 20.0, 26.1),   # box 3
             (2.4, 19.9, 3.0, 32.0, 26.1, 35.1),   # box 4, with the window band
             (3.7, 19.9, 5.0, 30.0, 35.1, 44.0),   # box 5
             (4.4, 17.4, 7.0, 29.0, 44.0, 53.0)]   # box 6, the top
    for a0, a1, o0, o1, z0, z1 in stack:
        p.append(part(box(a0, a1, o0, o1), z0, z1))

    # OMA: the lot from the old building's south wall to 229 Bowery, back to the rear lot line.
    def rear(a):
        return 31.5 + 0.227 * a
    # The lower floors, in slices, with the corner by the old building cut back by a sloping glass facet: at the
    # ground it reaches 10.8 m along the front and 7 m back along the old wall; it closes at the top of the front.
    z, top = 0.0, 26.5
    for n in range(6):
        z1 = top * (n + 1) / 6
        t = 1 - (z + z1) / 2 / top
        pts = [(-15.0, 0.0), (-10.8 * t, 0.0), (0.0, 7.0 * t), (0.0, rear(0)), (-15.0, rear(-15))]
        if t <= 0.001:
            pts = [(-15.0, 0.0), (0.0, 0.0), (0.0, rear(0)), (-15.0, rear(-15))]
        p.append(part(poly(pts), round(z, 2), round(z1, 2)))
        z = z1
    # The roof: rising away from the Bowery and a little from the south side, in four steps to 38.4 m.
    for i, (z0, z1) in enumerate(((26.5, 29.5), (29.5, 32.5), (32.5, 35.5), (35.5, 38.4))):
        o0, a0 = 4.0 * (i + 1), -15.0 + 0.8 * (i + 1)
        p.append(part(poly([(a0, o0), (0.0, o0), (0.0, rear(0)), (a0, rear(a0))]), z0, z1))

    # The ground both buildings cover: the old lot as OpenStreetMap outlines it, and the new one.
    o = s.ring([(-15.0, 0.0), (22.4, 0.0), (19.1, 33.2), (-3.3, 31.5), (-17.8, 28.1), (-16.9, 18.8)])
    # Its mark: the stack of shifted boxes, and the faceted addition beside it, its corner cut away at the foot.
    mark = ['..####.....',
            '..####.....',
            '.#####.....',
            '.#####.....',
            '.######....',
            '.######.###',
            '..#####.###',
            '..#####.###',
            '..#####..##',
            '#######..##',
            '#######...#']
    # Seen from Prince Street, as in the photographs: the camera looks east-southeast across the Bowery.
    return {'o': [o], 'p': p, 'v': 108, 'g': mark}
