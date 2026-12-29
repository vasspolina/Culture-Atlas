"""Lao National Cultural Hall, Vientiane (opened 2000, a gift of the Chinese government).

A large four-storey hall under a green Lao roof: a hipped skirt over the whole block with a gabled cross roof at each
end, and at the front, towards the fountains on Samsenthai Road, a tall gabled porch on four gilded piers with a lower
roof stepping down on each side. From photographs on discoverlaos.today (the front, and the corner behind) and Esri's
satellite picture. The block's plan, 45 by 74 m, is OpenStreetMap's; the ridges are read off the satellite picture,
moved 3 and 6 m to undo its tilt. No height is published: eaves 19.5 m and the porch's point 31 m are worked out from the
frontal photograph with the block's width as the measure; the middle ridge is estimated. The low side porches are drawn
from the corner photograph (west, south) and faint edges in the satellite picture (east).
`along` runs south-east with the front (117 degrees), `out` runs to the back; the front wall is at out = -37.
"""


def draw(h):
    s = h.site(117, 17.9661553, 102.6066477)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)

    # The block, its spreading eaves, and the hipped roof over it all.
    add(-20.8, 20.8, -35.6, 35.6, 0, 19.0)
    add(-23, 23, -37.6, 37.6, 19.0, 26.5, 7.0, 'hipped')
    # The gabled cross roofs near the two ends, in two steps at the front as the satellite picture shows.
    add(-18, 18, -29, -15, 21.5, 28.6, 5.6, 'gabled')
    add(-11, 11, -29.4, -14.6, 22.0, 29.6, 5.9, 'gabled')
    add(-18.5, 18.5, 20.5, 35, 21.0, 27.6, 5.6, 'gabled')
    # The porch: steps, four piers, the wall over the arches, the lower roofs on each side and the high gable.
    add(-13, 13, -47, -35.6, 0, 1.0)
    for a in (-9.3, -4.6, 4.6, 9.3):
        high = 24.4 if abs(a) < 6 else 20.6
        add(a - 0.7, a + 0.7, -45.2, -43.8, 1.0, high)
        add(a - 0.7, a + 0.7, -38.4, -37.0, 1.0, high)
    add(-5.3, 5.3, -45.0, -44.0, 19.6, 25.0)
    for a0, a1 in ((-9.8, -5.3), (5.3, 9.8)):
        add(a0, a1, -45.0, -44.0, 18.4, 21.6)
    add(-13, -5.6, -46.4, -29, 20.6, 24.2, 3.0, 'skillion', 297)
    add(5.6, 13, -46.4, -29, 20.6, 24.2, 3.0, 'skillion', 117)
    add(-7.4, 7.4, -47, -20, 24.6, 31.0, 5.6, 'gabled')
    # The low porches at the back and the sides.
    add(-4.2, 7.4, 35.6, 41, 0, 4.4)
    add(-4.8, 8.0, 35.6, 41.6, 4.4, 7.8, 2.8, 'gabled')
    for a0, a1 in ((-26, -20.8), (20.8, 26)):
        add(a0, a1, -9, 4, 0, 7.4, 3.0, 'gabled')
    o = s.ring([(-22.5, 37), (-4.2, 37), (-4.2, 41), (7.5, 41), (7.5, 37), (22.4, 37), (22.4, -36.9), (13, -36.9), (13, -46),
                (-13, -46), (-13, -36.9), (-22.5, -36.9)])
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '#.##.#.##.#',
            '####...####',
            '##.#...#.##',
            '#.##...##.#',
            '##.#...#.##',
            '#.##...##.#',
            '###########']
    return {'o': [o], 'p': p, 'v': 207, 'g': mark}
