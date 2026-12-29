"""The Manly Art Gallery & Museum, West Esplanade, Manly: two long one-storey brick wings with tiled gable roofs, side by side,
joined by a low white-roofed link that holds the entrance.

The gallery opened here in 1930; the entrance and the enlarged main room date from the works finished in 1982 (published).
Plan: OpenStreetMap's outline and the aerial (Esri, six dates) that shows the two ridges, the link and the lean-to behind.
Heights are estimated from photographs of the harbour side and the north-east end, against the doors: front wing 3.6 m to the
eaves and 5.8 m to the ridge, rear wing 4.8 and 7 m, link about 4 m. Also a guess: the lean-to's height; the back was seen
from above only. Left out: posters, the awning over the entrance, the brick terrace and the kiosk building to the west.
`along` runs north-east (bearing 40.5) with the ridges, `out` runs south-east towards the cove.
"""


def draw(h):
    s = h.site(40.5, -33.79845, 151.2813)
    p = [h.part(s.box(-15.4, 9.6, 4.1, 13.7), 0, 5.8, 2.2, 'gabled'),
         h.part(s.box(-13.1, 6, -9.6, -1.9), 0, 7, 2.2, 'gabled'),
         h.part(s.box(-14.8, 9.6, -1.9, 4.1), 0, 4.2, 0.6, 'gabled'),
         h.part(s.box(6, 9.2, -5.5, -1.9), 0, 3.6),
         h.part(s.box(-16, -13.1, -8.7, -1.9), 0, 3)]
    q = h.part(s.box(-11, 3.9, -14.2, -9.6), 0, 3.6, 0.6, 'skillion')
    q[5] = 310
    p.append(q)
    o = [(-15.4, 13.7), (-15.4, 4.1), (-14.8, 4.1), (-14.8, -1.9), (-16, -1.9), (-16, -8.7), (-13.1, -8.7), (-13.1, -9.6), (-11, -9.6), (-11, -14.2),
         (3.9, -14.2), (3.9, -9.6), (6, -9.6), (6, -5.5), (9.2, -5.5), (9.2, -1.9), (9.6, -1.9), (9.6, 13.7)]
    # The north-east end: the front gable, the entrance, the taller gable behind.
    mark = ['........#..',
            '..#....###.',
            '.###..#####',
            '#####.#####',
            '##.##.#####',
            '###########',
            '#####.#.###',
            '#####.#.###']
    return {'o': [s.ring(o)], 'p': p, 'v': 262, 'g': mark}
