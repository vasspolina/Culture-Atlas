"""Korean Art Gallery, south side of Kim Il Sung Square, Pyongyang (opened on the square in 1954; architect not published).

The twin of the Korean Central History Museum across the square: a stone block some 15 m high with a colonnade of
square piers between solid end pavilions on the square, shorter colonnades on its west and east ends, a raised hall
roof behind the parapet and a taller slab along the back. From four Wikimedia Commons photographs: the square seen
from the Grand People's Study House ("Jinrichengsquare.JPG"), the front at dusk and the east end from the river
("PYONGYANG CITY ... OCT 2012", two files), and the columns from below ("Laika ac Kim Il Sung Square"). Wikipedia
gives four storeys and over 10,000 square metres and no dimensions. The plan (87 m by 49 m) is OpenStreetMap's
outline, way 594258033, named for the gallery; every height is an estimate: the front from the people standing under
the columns, the hall and the back slab from OpenStreetMap's own estimates (20 m, 30 m) and the view from the Study
House. The roof's propaganda board is left out. The record's pin lies in the square, about 140 m north-west of the
building, so the frame is set at the building's middle, 39.018580, 125.754075. `along` runs with the front, from
the Study House end towards the river; `out` runs away from the square; the front is at out = -25.4.
"""


def draw(h):
    s = h.site(103.13, 39.018580, 125.754075)
    part = h.part
    W, E = -43.3, 44.0            # the ends of the block
    FW, FE = -39.9, 40.7          # the ends of the front that steps out to the square
    F, FB, B, BB = -25.4, -20.7, 13.0, 24.0   # the front, the line it steps out from, the back slab's face and back
    TOP, EAVE = 15.0, 12.4
    p = []
    # The plinth, and the walls that stand behind the columns.
    p.append(part(s.ring([(W, FB), (FW, FB), (FW, F), (FE, F), (FE, FB), (E, FB), (E, B), (W, B)]), 0, 1.0))
    p.append(part(s.box(W + 3.4, E - 3.4, F + 3.6, B), 1.0, EAVE))
    # The solid end pavilions of the front, and the corners of the two ends.
    p.append(part(s.box(FW, FW + 9.0, F, FB + 1), 1.0, EAVE))
    p.append(part(s.box(FE - 9.0, FE, F, FB + 1), 1.0, EAVE))
    for a0, a1 in ((W, W + 3.6), (E - 3.6, E)):
        p.append(part(s.box(a0, a1, FB, FB + 6.5), 1.0, EAVE))
        p.append(part(s.box(a0, a1, B - 6.5, B), 1.0, EAVE))
    # The colonnade on the square: fourteen square piers between the pavilions.
    n = 14
    a0, a1 = FW + 9.0, FE - 9.0
    for i in range(n):
        a = a0 + (a1 - a0) * (i + 0.5) / n
        p.append(part(s.box(a - 0.7, a + 0.7, F + 0.3, F + 1.7), 1.0, EAVE))
    # The colonnades of the two ends: six piers each.
    o0, o1 = FB + 6.5, B - 6.5
    for a in (W + 1.0, E - 1.0):
        for i in range(6):
            o = o0 + (o1 - o0) * (i + 0.5) / 6
            p.append(part(s.box(a - 0.7, a + 0.7, o - 0.7, o + 0.7), 1.0, EAVE))
    # The entablature and parapet over all of it.
    p.append(part(s.ring([(W, FB), (FW, FB), (FW, F), (FE, F), (FE, FB), (E, FB), (E, B), (W, B)]), EAVE, TOP))
    # The hall's roof behind the parapet, and the low gable over its middle.
    p.append(part(s.box(-31.3, 31.9, -17.8, B), TOP, 18.5))
    p.append(part(s.box(-9.5, 10.2, -7.4, B), 18.5, 20.0, 1.5, 'gabled'))
    # The tall slab along the back.
    p.append(part(s.box(W, E, B, BB), 0, 30.0))
    o = s.ring([(W, BB), (W, FB), (FW, FB), (FW, F), (FE, F), (FE, FB), (E, FB), (E, BB)])
    # Its mark: the piers between the end pavilions, the slab behind.
    mark = ['.#########.',
            '.#########.',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the square: the front faces north-north-east, so the camera looks south-south-west.
    return {'o': [o], 'p': p, 'v': 193, 'g': mark}
