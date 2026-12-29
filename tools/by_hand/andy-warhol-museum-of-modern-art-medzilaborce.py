"""Andy Warhol Museum of Modern Art, Medzilaborce, as reopened in September 2026.

The old white house of culture now stands inside a cage of steel posts and trusses, with a black ground floor, stairs
and gangways in the gap, black boxes hung in the top of the cage at three corners, a solar roof over the terrace and a
grey plant room behind. From the 2026 view from the air (slovakia.travel, photograph of the Presov region), one from the
square (xyz.pl, October 2026), and three of the works (SITA, August 2024).

Measured: the white building's outline (OpenStreetMap, way 73274186: 46 by 36.5 m). The cage was not on any map or
satellite picture seen: its size (53 by 42 m), its height (17 m), the ground floor (4 m) and the boxes (from 13 m up)
come from fitting a camera to the view from the air against that outline, good to a metre or two. The posts stand at
half their real number. The heights of the white walls' steps and of the plant room are estimates from the same view.

`along` runs southwest with the main road, from the square, and `out` northwest, toward the road, from the pin.
"""


def draw(h):
    s = h.site(215.6)
    part = h.part
    b = s.box
    a0, a1, o0, o1 = -26.5, 26.5, -20.3, 21.7     # the cage
    top = 17
    p = []
    # The black ground floor, out to the line of the cage, with the open bays on the road side.
    p.append(part(s.ring([(a0, o0), (a1, o0), (a1, o1), (18, o1), (18, 18), (13.5, 18), (13.5, o1), (-.5, o1), (-.5, 18),
                          (-5, 18), (-5, o1), (a0, o1)]), 0, 3.9))
    # The white walls, in steps up from the square to the planted roof.
    p.append(part(b(-23, 22.8, -18.3, 18.3), 3.9, 8.3))
    p.append(part(b(-17.5, 22.8, -18.3, 18.3), 8.3, 9.5))
    p.append(part(b(-6, 19, -18.3, 18.3), 9.5, 11))
    p.append(part(b(0, 19, -18.3, 18), 11, 12.6))
    p.append(part(b(5, 17, -18.3, 17.6), 12.6, 14))
    p.append(part(b(2, 7.5, -3, 0.5), 12.6, 15.6))
    # The black boxes in the top of the cage: at the square's two corners and at the far end of the road side.
    p.append(part(b(a0, a0 + 4.2, o1 - 13.5, o1), 13, top))
    p.append(part(b(a0, a0 + 16.5, o0, o0 + 5), 13, top))
    p.append(part(b(a1 - 13, a1, o1 - 14.5, o1), 13, top))
    # The plant room behind.
    p.append(part(b(a1 - 8.5, a1 - .5, o0, o0 + 25), 13.2, 19))
    # The solar roof over the terrace.
    p.append(part(b(-18, -.5, 2.5, 16), 16.6, 17))
    # The cage: posts, the top rail and a lower one, the trusses across.
    w = .22
    A = [a0 + (a1 - a0) * i / 6 for i in range(7)]
    O = [o0 + (o1 - o0) * i / 5 for i in range(6)]
    for a in A:
        for o in (o0, o1):
            p.append(part(b(a - w, a + w, o - w, o + w), 3.9, top))
    for o in O[1:-1]:
        for a in (a0, a1):
            p.append(part(b(a - w, a + w, o - w, o + w), 3.9, top))
    for z in (9.6, top - .45):
        for o in (o0, o1):
            p.append(part(b(a0, a1, o - w, o + w), z, z + .45))
        for a in (a0, a1):
            p.append(part(b(a - w, a + w, o0, o1), z, z + .45))
    for a in A[1:4]:
        p.append(part(b(a - w, a + w, o0, o1), top - 1.2, top - .5))
    outline = b(a0, a1, o0, o1)
    # From the square: the cage with a box in its top corner, the white wall inside it, the black ground floor.
    mark = ['####.......',
            '####.......',
            '###########',
            '#...#...#.#',
            '#.#######.#',
            '#.#######.#',
            '###########',
            '#.#######.#',
            '#.........#',
            '###########',
            '###########']
    return {'o': [outline], 'p': p, 'v': 165, 'g': mark}
