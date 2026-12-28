"""Glynn Vivian Art Gallery, Alexandra Road, Swansea: the gallery of 1911, the main gallery of 1974 beside it and the
extension by Powell Dobson Architects that joined the two (reopened October 2016).

The old gallery is red brick with a stone pavilion at each end of its front, each under a pediment, and glazed roofs
over the hall between them. Left of it stands the pale stone block: closed walls that lean outwards on the side of the
entrance, over a glass ground floor, under a roof that rises to the back. A lower glass link set back between the two is
the way in. A plain upper storey runs along the back, with a flat-roofed wing towards Clifton Row.

Measured: plan from OpenStreetMap (ways 146338522 and 262380060), which fits the aerial photograph; the rear wing's plan
from that photograph; heights from the Welsh Government's 1 m lidar surface, above Alexandra Road (18.4 m above sea):
stone block 12.8 m at the front to 16.6 m at the back, link 9.6 m, pavilion roofs 12.2 m, glazed roof 13.7 m, back
storey 16.7 m, rear wing 14 m. The street behind is about 9 m higher than the front, which the model does not show.
Read off photographs: the lean, the glass ground floor's height, the pediments and end parapets, the window recesses.
Seen: the front, the east side; the back from the air only. A dull old roof beyond the rear wing is left out.

`along` runs along the front from the stone block, north-east (bearing 41); `out` runs south-east, to Alexandra Road.
"""


def draw(h):
    s = h.site(41, 51.623888, -3.944444)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The stone block over its glass ground floor; the side by the entrance leans out as it rises.
    p.append(part(s.ring([(-35.6, -5), (-24.4, -8.4), (-24.4, 19.7), (-35.6, 19.7)]), 0, 3.4))
    for a, lo, hi in ((-23.8, 3.4, 6), (-23.5, 6, 8.4), (-23.2, 8.4, 10.6)):
        p.append(part(s.ring([(-36.2, -5.4), (a, -9), (a, 20.7), (-36.2, 20.7)]), lo, hi))
    roof(s.ring([(-36.2, -5.4), (-22.8, -9), (-22.8, 20.7), (-36.2, 20.7)]), 10.6, 16.6, 3.8, 'skillion', 131)
    # The glass link with the entrance, and the stair behind it.
    p.append(part(box(-24, -19.1, 5, 16.6), 0, 9.6))
    p.append(part(box(-22, -20, 16.6, 17.4), 0, 3))
    p.append(part(s.ring([(-23.4, -9.4), (-19.6, -9.6), (-16.6, -3), (-19.1, -3), (-19.1, 5), (-23.4, 5)]), 0, 14.3))
    # The back storey and the rear wing with its parapet.
    p.append(part(box(-19.1, 9.6, -3.2, -.6), 0, 14.9))
    p.append(part(box(-19.1, 9.6, -.6, 5.6), 0, 16.7))
    p.append(part(s.ring([(7, -18.3), (15.8, -21), (15.8, 5), (9.6, 5), (9.6, -3.2), (7, -3.2)]), 0, 14))
    p.append(part(s.ring([(7, -18.3), (7.6, -18.5), (7.6, -3.2), (7, -3.2)]), 14, 14.9))
    # The old gallery: hall between the pavilions, a glazed roof along its middle and a lower one behind the front.
    p.append(part(box(-11.2, 9.3, 5.6, 19.9), 0, 10.4))
    roof(box(-10.6, 8.9, 5.8, 13.8), 10.4, 13.7, 3, 'gabled', None, 0)
    roof(box(-10.6, 8.9, 14.2, 19.2), 10.4, 12, 1.6, 'gabled', None, 0)
    # The two pavilions: brick body, stone front with columns either side of a tall window recess, pediment, parapet.
    for a0, a1, side in ((-19.1, -11.2, -1), (9.3, 15.3, 1)):
        c = (a0 + a1) / 2
        p.append(part(box(a0, a1, 5, 20), 0, 10.4))
        roof(box(a0 + .5, a1 - .5, 5, 20), 10.4, 12.2, 1.8, 'gabled', None, 0)
        p.append(part(box(a0 + .2, a1 - .2, 20, 21.2), 0, 2.8))
        p.append(part(box(a0 + .2, c - 1.7, 20, 21.2), 2.8, 9.4))
        p.append(part(box(c + 1.7, a1 - .2, 20, 21.2), 2.8, 9.4))
        p.append(part(box(c - 1.7, c + 1.7, 20, 20.7), 5.8, 7))
        p.append(part(box(a0, a1, 19.6, 21.5), 9.4, 10.3))
        roof(box(a0, a1, 19.6, 21.5), 10.3, 12.8, 2.5, 'gabled', None, 1)
        e0, e1 = (a0, a0 + .6) if side < 0 else (a1 - .6, a1)
        p.append(part(box(e0, e1, 9.6, 19.6), 10.4, 11.6))
        p.append(part(box(e0, e1, 12.4, 17.4), 11.6, 12.9))

    outline = s.ring([(-36.2, -5.4), (-23.8, -9), (-19.6, -9.6), (-16.6, -3.2), (7, -3.2), (7, -18.3), (15.8, -21), (15.8, 5),
                      (15.3, 5), (15.3, 21.2), (9.3, 21.2), (9.3, 19.9), (-11.2, 19.9), (-11.2, 21.2), (-19.1, 21.2),
                      (-19.1, 16.6), (-23.8, 16.6), (-23.8, 20.7), (-36.2, 20.7)])
    # The stone block over its glass, the link, and the pavilion with its pediment.
    mark = ['####.......',
            '####....#..',
            '####...###.',
            '####..#####',
            '####..#...#',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#.#.#',
            '.....##.#.#',
            '#.#.#######',
            '#.#.#.#####']
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
