"""The King's Gallery, Palace of Holyroodhouse (formerly the Queen's Gallery), Horse Wynd, Edinburgh.

The former Holyrood Free Church (John Henderson, 1850) on the north and the former free church school (Archibald
Simpson, 1846) on the south, joined and made into a gallery by Benjamin Tindall Architects, 2002: two parallel gabled
blocks, a cross roof between them, and an arched gateway to a small forecourt. A tall belfry stands on the church's gable.
Measured: outlines and window gables (OpenStreetMap) and all levels (Scottish Government 50 cm lidar, phase 5, above the
pavement of Horse Wynd, 36.3 m above sea): church ridge 13.2 over eaves 7.4, school ridge 15.7 over 12.0, cross roof
11.3, belfry about 19.3 (20.1 with its cross). The survey lies 1.9 m south of the map, on the neighbouring building too,
and was moved to it; it shows both backs 1.5 m longer than the map does, and the drawing follows it there.
Seen: the west front and both its ends, and the church's north side, in photographs. The east side from the survey only.
Read off the photographs: the belfry's steps, the porch and the opening of the gateway.
Left out: crosses, chimneys, the lion and lettering over the gate, windows.

`along` runs south with Horse Wynd and `out` west to it, in metres.
"""


def draw(h):
    b = 164
    s = h.site(b, 55.9526, -3.17385)
    part = h.part

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):    # falls: bearing the roof falls towards
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    S, W = b, b + 90
    p = [
        # The church, its four window gables on the north side, the porch and the belfry.
        box(-11.4, -1.7, -9.4, 11.5, 0, 13.2, 5.8, 'gabled', S),
        box(-9.2, -4.2, 11.5, 12.8, 0, 6.4, 2.6, 'gabled', S),
        box(-8.8, -4.4, 10.1, 11.7, 0, 14.4),
        box(-7.9, -5.3, 10.1, 11.7, 14.4, 17.2),
        box(-7.9, -5.3, 10.1, 11.7, 17.2, 19.3, 2.1, 'gabled', S),
    ]
    p += [box(-11.6, -8.0, o - 1.8, o + 1.8, 0, 10.0, 2.4, 'gabled', W) for o in (-5.5, -.8, 3.9, 8.9)]
    p += [
        # The school.
        box(5.4, 13.8, -8.5, 10.7, 0, 15.7, 3.7, 'gabled', S),
        # The cross roof between them, its flat corner and the two short wings of the school.
        box(-1.7, 5.4, -3.1, 6.4, 0, 11.3, 3.2, 'gabled', W),
        box(-1.7, 1.0, -7.0, -3.1, 0, 8.0),
        box(1.0, 8.4, -7.2, -3.2, 0, 13.5, 2.5, 'gabled', W),
        box(2.9, 7.5, 6.4, 10.0, 0, 13.7, 3.5, 'gabled', W),
        # The gateway: two piers and the wall over the arch.
        box(-1.7, -.6, 9.0, 10.2, 0, 4.2), box(1.9, 2.9, 9.0, 10.2, 0, 4.2), box(-1.7, 2.9, 9.0, 10.2, 4.2, 7.0),
    ]
    outline = [(-11.6, -9.4), (-1.7, -9.4), (-1.7, -7.2), (5.4, -7.2), (5.4, -8.5), (13.8, -8.5), (13.8, 10.7), (5.4, 10.7),
               (5.4, 10.2), (-1.7, 10.2), (-1.7, 11.5), (-4.2, 11.5), (-4.2, 12.8), (-9.2, 12.8), (-9.2, 11.5), (-11.6, 11.5)]
    mark = ['..#........',
            '.###.......',
            '.#.#....#..',
            '.###...###.',
            '.###..#####',
            '#####.#.#.#',
            '###########',
            '##.####.#.#',
            '##.##.#####',
            '#####.##.##',
            '#.###.##.##']
    # From Horse Wynd, a little from the south.
    return {'o': [s.ring(outline)], 'p': p, 'v': 66, 'g': mark}
