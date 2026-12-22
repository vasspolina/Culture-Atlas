"""MGLC International Centre of Graphic Arts, in Tivoli Mansion (Tivolski grad, formerly Grad Pod turnom), Pod turnom 3,
Tivoli Park, Ljubljana. A 17th-century Jesuit manor on older castle ruins, remodelled in the Neoclassical style after
1852 for Field Marshal Radetzky; the city bought it in 1863, and it has housed the graphic arts centre since 1967.

Sources: the OpenStreetMap outline of the building (way 5803213, "Tivolski grad", building=castle, roof hipped, no
heights), the English Wikipedia article (history only, no dimensions) and Wikimedia Commons photographs of the east
front ("Tivoli Castle, Ljubljana, 2013.jpg", "Tivolski grad Ljubljana 2026-01-21 01.jpg", "Tivoli Castle view.jpg").
They show a plain three-storey block of nine bays under a tiled hipped roof with a few chimneys, a three-bay middle
risalit topped by a triangular pediment, standing on a grassy terrace above the park, reached by a stone stair block
with an arch in its face at the end of the Jakopic Promenade. The rear (west) side, towards Roznik hill, has shallow
projections at the corners and in the middle, as mapped.

Plan from the mapped outline: 33.7 m along the front, 16 m deep, 19.6 m with the rear projections. Estimated from the
photographs (no published heights): eaves 15 m above the park in front (terrace about 3 m plus three storeys), hipped
roof 6 m to a ridge at 21 m, pediment 2.5 m above the eaves, chimneys to 22.5 m, the stair block 3 m high and about
9 m out from the front. The Svicarija (the centre's second building, up the hill) is not drawn.

`along` runs north-north-east (bearing 2.6) along the east front, from its south corner; `out` runs east-south-east,
out of the front towards the park, so the front is at out = 0 and the rear at out = -16 to -19.6.
The record's pin (46.057, 14.497) stands about 410 m east-north-east of the building, which is at 46.05463, 14.49292.
"""

EAVES = 15.0
RIDGE = 21.0


def draw(h):
    s = h.site(2.6, 46.0544771, 14.4930421)
    part = h.part
    outline = s.ring([
        (0.0, -19.6), (4.4, -19.6), (4.4, -15.9), (13.1, -15.9), (13.1, -19.3), (20.2, -19.3), (20.2, -16.2),
        (29.4, -16.2), (29.3, -19.3), (33.7, -19.2), (33.7, 0.0), (0.0, 0.0)])
    p = []
    # The main block under its hipped roof.
    p.append(part(s.box(0, 33.7, -16.0, 0), 0, RIDGE, RIDGE - EAVES, 'hipped'))
    # The rear projections: corners and middle, with low hipped roofs into the main one.
    for a0, a1, o0 in ((0, 4.4, -19.6), (13.1, 20.2, -19.3), (29.3, 33.7, -19.25)):
        p.append(part(s.box(a0, a1, o0, -15.5), 0, EAVES + 2.0, 2.0, 'hipped'))
    # The middle risalit on the front, a little proud, with its pediment.
    p.append(part(s.box(12.4, 21.3, -1.0, 0.4), 0, EAVES + 0.3))
    p.append(part(s.box(12.4, 21.3, -9.0, 0.4), EAVES, EAVES + 2.6, 2.6, 'gabled'))
    # Chimneys.
    for a, o in ((5.0, -5.0), (5.0, -11.0), (28.7, -5.0), (28.7, -11.0)):
        p.append(part(s.box(a - 0.5, a + 0.5, o - 0.5, o + 0.5), RIDGE - 3.0, RIDGE + 1.5))
    # The stone stair block in front, with a lower landing.
    p.append(part(s.box(11.0, 22.7, 0.4, 7.0), 0, 3.0))
    p.append(part(s.box(13.0, 20.7, 7.0, 9.0), 0, 1.2))
    mark = [
        '.....#.....',
        '...#####...',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '....###....',
    ]
    return {'o': [outline], 'p': p, 'v': 272, 'g': mark}
