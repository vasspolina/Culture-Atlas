"""Nommo Gallery, 4 Victoria Avenue, Nakasero, Kampala.

From photographs of the front and its left end that show the gallery's painted name (Wikimedia Commons, "Nommo Art Gallery.jpg";
trek.zone; blogkla.com) and Esri's
aerial view. A long single-storey house on a raised base: a tan corrugated roof whose ends are cut back below a small
gable at the ridge, a lower roof carried on over the rooms at the back, a stone-faced terrace with two flights of steps
along the front.

Which building: the only one in the grounds with a long, straight, tan roof, a drive at its south-west corner and the
lawn before it, as in the photographs; about 73 m south-east of the record's pin.
The place marker Wanderlog takes from Google (0.319532, 32.580238) falls on the drive at its south-west corner. Bing's aerial view,
with fewer leaves, shows the ribbed tan roof, its ridge and the drive bending round to the front. That it is this one, and that
the front is the south side, is read from the aerial view, where trees hide part of the roof. The outline is OpenStreetMap's, 22 by
13 m. Estimated from the steps and windows: floor 0.9 m, eaves 3.9 m, ridge 6.3 m. `along` runs east with the front,
`out` south, out of it.
"""


def draw(h):
    lat, lon = 0.31955 + 7.7 / 111320, 32.58051 - 3.85 / 111318
    s = h.site(96.7, lat, lon)
    part = h.part
    A, back, mid, front = 11.05, -6.45, -2.6, 6.45
    p = [part(s.box(-A, A, mid, front), 0, 3.9)]
    p.append(part(s.box(-A - 0.5, A + 0.5, mid - 0.2, front + 0.6), 3.7, 6.3, 2.4, 'half-hipped'))
    p.append([[s.box(-A - 0.3, A + 0.3, back - 0.4, mid)], 0, 4.1, 1.1, 'skillion', 6.7, 0])
    p.append(part(s.box(-A - 0.05, A + 0.05, mid, front + 0.08), 0, 0.9))
    # The terrace with its two flights of steps.
    p.append(part(s.box(-A, -7.6, front, front + 1.5), 0, 0.7))
    p.append(part(s.box(-5.0, 1.0, front, front + 1.5), 0, 0.7))
    p.append(part(s.box(3.0, 8.0, front, front + 1.5), 0, 0.7))
    for a0, a1 in ((-7.3, -5.3), (1.0, 3.0)):
        for i in range(4):
            p.append(part(s.box(a0, a1, front + 0.4 * i, front + 0.4 * (i + 1)), 0, 0.9 - 0.2 * i))
    for a in (-7.6, -5.3):
        p.append(part(s.box(a, a + 0.3, front, front + 1.6), 0, 1.2))
    mark = ['..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.###.###.#',
            '#####.#####',
            '###########']
    return {'o': [s.box(-A, A, back, front)], 'p': p, 'v': 35, 'g': mark}
