"""Power Station of Art, 200 Huayanggang Road, Shanghai (the Nanshi Power Plant's main building and chimney, 1985;
Pavilion of the Future for Expo 2010; turned into the museum by Original Design Studio, TJAD, 2011 to 2012).

OpenStreetMap maps the museum (way 298132744, named, Wikidata Q7236419) as one flat rectangle, 129.4 by 69.5 m, and the
chimney (way 298132743) as a 15.5 m circle tagged 90 m. The rectangle is right and is kept as the outline; the pin sits
in its middle. The sections come from the architects' elevations (designboom, 10 Nov 2012: plan, four elevations,
three sections), scaled to the 69.5 m width: across the building three strips, a low one on the south-west side about
24.6 m wide and 24.8 m high (its roof is the public deck), a middle step about 15.7 m wide and some 35 m high, and the
tall block on the chimney side, about 29.3 m wide and 48.3 m high, glazed at its upper part and on its south-east end.
Four clusters of the old plant's ducts stand on the middle step against the tall block (river view, Wikimedia Commons
"Pavilion of the Future, river view.jpg", and designboom "public platform"), spaced about 25 m as measured on that
photograph. The chimney, 165 m, is published (Wikipedia); its taper and the two gallery rings at about 76 and 118 m are
measured on "上海当代艺术博物馆.jpg" (Commons), about 15 m wide at the foot and 7 m at the top. The concrete platform
round the chimney's foot is placed from the architects' plan (a 98 by 20 m band 13 m from the building, open toward
it round the chimney); its height, 11 m, is estimated from photographs. All heights except the chimney's are scaled
from drawings or photographs, not published. `along` runs south-east down the building's length, toward the river
road; `out` runs south-west, away from the chimney: the chimney side is at out = -34.7, the deck side at out = 34.8.
"""


def draw(h):
    s = h.site(120.909, 31.203059, 121.493897)
    part = h.part
    A0, A1 = -64.7, 64.7          # the building's ends
    N, S = -34.7, 34.8            # chimney side, deck side
    p = []
    # The three strips: the tall block on the chimney side, the middle step, the low strip under the deck.
    p.append(part(s.box(A0, A1, N, -5.4), 0, 48.3))
    p.append(part(s.box(A0, A1, -5.4, 10.3), 0, 35.0))
    p.append(part(s.box(A0, A1, 10.3, S), 0, 24.8))
    # A stair tower in the middle step near the north-west end, standing a little above it.
    p.append(part(s.box(-62.0, -54.0, -5.4, 8.0), 35.0, 37.5))
    # The four clusters of ducts on the middle step, three tall pipes each, against the tall block's glass.
    for a in (-36.7, -11.6, 13.5, 38.6):
        p.append(part(s.box(a - 6.0, a + 6.0, -5.4, -1.0), 35.0, 37.0))
        for da in (-3.6, 0.0, 3.6):
            p.append(part(s.circle(a + da, -3.2, 1.4, 12), 37.0, 48.0, 1.0, 'dome'))
    # The concrete platform round the chimney's foot: two arms and the back of the U.
    p.append(part(s.box(-45.0, -8.2, -68.0, -48.0), 0, 11.0))
    p.append(part(s.box(16.5, 53.0, -68.0, -48.0), 0, 11.0))
    p.append(part(s.box(-8.2, 16.5, -68.0, -63.6), 0, 11.0))
    # The chimney: tapering drums from 15.5 m at the foot to 7 m at the top, with gallery rings at 76 and 118 m.
    ca, co = 4.1, -55.0
    radii = ((0, 15, 7.75), (15, 30, 7.3), (30, 45, 6.8), (45, 60, 6.2), (60, 76, 5.7), (76, 97, 5.1),
             (97, 118, 4.6), (118, 141, 4.1), (141, 165, 3.6))
    for lo, hi, r in radii:
        p.append(part(s.circle(ca, co, r, 24), lo, hi))
    for z in (76.0, 118.0):
        p.append(part(s.circle(ca, co, 6.4 if z < 100 else 5.4, 24), z, z + 1.5))
    p.append(part(s.circle(ca, co, 4.2, 24), 163.0, 165.0))
    outline = s.box(A0, A1, N, S)
    # Its mark: the long side from the river, the ducts on the step, the chimney rising behind.
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the river to the south-west, as in the river views: the camera looks north-east at the stepped side.
    return {'o': [outline], 'p': p, 'v': 31, 'g': mark}
