"""Naoero Museum, Yaren, Nauru (opened 30 January 2019), beside the main road opposite the airport.

From two photographs of the road front (Flickr, 54037005220 and 54037006560), the interior views there and Esri's aerial
image: a low stone-faced range under a white metal roof that slopes down to the road, a taller hall behind it whose
front edge is a long translucent screen, a small gabled porch with the museum's sign, and a timber lean-to to the
right of it where old machinery stands.

Measured: the footprint, 31 by 16 m, from OpenStreetMap. Estimated from the front photograph, scaled on the eaves' 31 m
and the doors: eaves 3.2 m, the front roof's upper edge 4.4 m, the screen's top 5.8 m, and where the hall ends. The
back was not seen: the hall's roof and the low part at its south-east end are assumptions.
`along` runs south-east with the front, `out` runs away from the road; both from OpenStreetMap's point for the museum.
"""


def draw(h):
    s = h.site(130.6, -0.5451127, 166.9147856)
    part = h.part
    A0, A1, F, B = -16.0, 15.1, -2.65, 12.95
    front, porch = 40.6, -0.8        # the bearing the front roof falls to; the porch's middle
    p = []

    def slope(ring, base, top, roof, falls):
        p.append([[ring], base, top, roof, 'skillion', falls, 0])

    # The hall, with a low roof behind the screen, and the low part beside it.
    p.append(part(s.box(-15, 9.5, 2.4, B), 0, 5.4, .8, 'gabled'))
    p.append(part(s.box(9.5, A1 - .6, 2.4, B), 0, 3.6))
    p.append(part(s.box(-15, 9.5, 2.1, 2.4), 4.2, 5.8))
    # The stone front, and its roof with wide eaves.
    p.append(part(s.box(A0 + 1.4, A1 - 1.4, F + 1.3, 2.4), 0, 3.2))
    slope(s.box(A0, A1, F, 2.4), 3.1, 4.4, 1.15, front)
    # The porch: two slopes on posts, and the sign over it.
    slope(s.box(porch - 3.3, porch, F - 2.6, F + 1.3), 2.6, 3.4, .65, 310.6)
    slope(s.box(porch, porch + 3.3, F - 2.6, F + 1.3), 2.6, 3.4, .65, 130.6)
    for a in (porch - 2.9, porch + 2.7):
        p.append(part(s.box(a, a + .2, F - 2.3, F - 2.1), 0, 2.7))
    p.append(part(s.box(porch - 1.2, porch + 1.2, F - .5, F - .35), 3.0, 4.2))
    # The timber lean-to on its right.
    p.append(part(s.box(-12.9, -5.8, F - 2.2, F + .4), 2.85, 3.05))
    for a in (-12.7, -9.4, -6.2):
        p.append(part(s.box(a, a + .2, F - 2, F - 1.8), 0, 2.85))
    o = s.ring([(A0, F), (porch - 3.3, F), (porch - 3.3, F - 2.6), (porch + 3.3, F - 2.6), (porch + 3.3, F), (A1, F), (A1, B), (A0, B)])
    mark = ['..########.',
            '..########.',
            '###########',
            '###########',
            '.#..###..#.',
            '.#.#...#.#.',
            '.#.#...#.#.']
    # From the road: the camera looks south-west at the front.
    return {'o': [o], 'p': p, 'v': 215, 'g': mark}
