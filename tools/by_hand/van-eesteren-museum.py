"""Van Eesteren Paviljoen, Noordzijde 31, on the north bank of the Sloterplas, Amsterdam Nieuw-West (Korteknie
Stuhlmacher Architecten, designed 2012 to 2016, opened 22 October 2017).

The museum's own building; its museum flat at Freek Oxstraat 27 is a home in a block of flats and is not drawn.
From the photograph on Wikimedia Commons ("VAN EESTEREN PAVILJOEN.jpg", September 2017, the long east side with the
lettered fascia), the Dutch Wikipedia article (a rectangle with much glass, larch beams, black outside, an overhang on
both long sides) and OpenStreetMap's BAG outline (a rectangle of 28.4 by 12.0 m, its long sides running 14 degrees east of
north), with the 3DBAG height of 6.4 m. Taken from the photograph and estimated: a glazed ground floor about 2.9 m high,
set in under a black roof slab whose deep fascia (to about 4.8 m) covers the whole outline; on it a smaller glazed upper
box about 15.5 m long and 7 m deep, nearer the south end, its top at 6.5 m. The ground floor's insets (1.8 m on the long
sides, 1 m at the ends) are estimates.
`along` runs north up the east side from the south-east corner of the outline; `out` runs east, so the building lies at
out = -12 to 0.
"""


def draw(h):
    corner = (4.8262575, 52.3727772)          # the outline's south-east corner
    s = h.site(14.2, corner[1], corner[0])
    part = h.part
    L, W = 28.4, 12.0
    p = []
    # The glazed ground floor, set in under the slab.
    p.append(part(s.box(1.0, L - 1.0, -W + 1.8, -1.8), 0, 2.9))
    # The roof slab with its deep black fascia, over the whole outline.
    p.append(part(s.box(0, L, -W, 0), 2.9, 4.8))
    # The glazed upper box, set back, nearer the south end.
    p.append(part(s.box(3.0, 18.5, -W / 2 - 3.5, -W / 2 + 3.5), 4.8, 6.5))
    o = s.box(0, L, -W, 0)
    # Its mark: the long side, the upper box on the wide slab over the glass.
    mark = ['..#######..',
            '..#.#.#.#..',
            '###########',
            '###########',
            '.#.#.#.##.#',
            '.#.#.#.##.#',
            '.#########.']
    # Seen as in the photograph: the camera looks west-north-west at the lettered east side.
    return {'o': [o], 'p': p, 'v': 284, 'g': mark}
