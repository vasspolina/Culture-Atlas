"""National War Museum, Hospital Square, Edinburgh Castle: the south range of the square and the low link on its west.

The range is one of a pair of ordnance stores of 1753-54 by William Skinner, rebuilt as a military hospital in 1897: a
long stone block, an open arcade below, an outside stair to the first floor, a steep slate roof between gables. The
museum also has rooms in the north range; that is another building, only partly the museum's, and is not drawn.
Measured: the outline (OpenStreetMap) and all levels (Historic Environment Scotland 50 cm lidar of 2010, above the paving
of the square, 115.3 m above sea): eaves 8.8 m, ridge 15.0, link 2.6. The survey lies about 0.6 m east of the map.
Seen: the front to the square, in photographs. The south side is known from the survey only; the ground falls away there.
Read off the survey: the stair's place and rise (about 4 m). The aerial photograph leans too much to help.
Left out: chimneys, the small dormers, the stepped edges of the gables, the arcade's arches, the statue in the square.

`along` runs west with the range and `out` north into the square, in metres.
"""


def draw(h):
    b = 262.2
    s = h.site(b, 55.94875, -3.20158)
    part = h.part

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):    # falls: bearing the roof falls towards
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    N = b + 90 - 360
    p = [
        box(-12.0, 23.4, -8.5, 2.2, 0, 15.0, 6.2, 'gabled', N),
        # The link along the west side of the square, its flat roof and the wall round it.
        box(18.8, 23.4, 2.2, 22.6, 0, 2.6),
        box(18.8, 19.2, 2.2, 22.6, 2.6, 3.0),
        box(23.0, 23.4, 2.2, 22.6, 2.6, 3.0),
    ]
    # The stair to the first floor, rising westwards against the front.
    p += [box(7.6 + i * .8, 14.0, 2.2, 3.7, i * .5, (i + 1) * .5) for i in range(8)]
    p.append(box(14.0, 16.0, 2.2, 3.7, 0, 4.0))
    outline = [(-12.0, -8.5), (23.4, -8.5), (23.4, 22.6), (18.8, 22.6), (18.8, 2.2), (16.0, 2.2), (16.0, 3.7), (7.6, 3.7),
               (7.6, 2.2), (-12.0, 2.2)]
    mark = ['...........',
            '.#...#...#.',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.##.##.##',
            '#...#..#..#',
            '#...#..#..#',
            '...........']
    # From the north side of the square.
    return {'o': [s.ring(outline)], 'p': p, 'v': 190, 'g': mark}
