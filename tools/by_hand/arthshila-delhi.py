"""Arthshila Delhi, Okhla: a raw concrete box raised over an open ground floor, in front of a taller screen of rusted
steel, on a narrow plot between factories (Archohm, architects; opened January 2024).

From photographs of the street front, seen straight on and from the side, and of the roof terrace (Archohm's page on
Archinect; the centre's own site), and the Esri aerial, which gives the plot, 12.8 by 24.5 m, and the terrace, stair
block and skylight behind the screen; OpenStreetMap's outline is the same block, 2 m longer. No height is published. All
are estimated from the photographs by proportion to the width: the box from 3 to 13.3 m, the screen to 18 m.
Not seen, so plain: the back wall. The factories on both sides are left out.
`along` runs with the street front from its north corner to its east corner, `out` runs back from the street (the front
of the box is at 0).
"""


def draw(h):
    s = h.site(148.5, 28.5357346 + 5.3 / 111320, 77.2761754 - 4.6 / 97790)
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The concrete box: a frame round the great window of steel fins, over the recessed glazed ground floor.
    box(1.4, 11.4, 0.5, 4.6, 3.0, 13.3)
    box(1.4, 3.8, 0, 0.5, 3.0, 13.3)
    box(9.0, 11.4, 0, 0.5, 3.0, 13.3)
    box(3.8, 9.0, 0, 0.5, 3.0, 5.7)
    box(3.8, 9.0, 0, 0.5, 10.4, 13.3)
    for i in range(6):
        box(4.1 + i * 0.87, 4.3 + i * 0.87, 0.15, 0.5, 5.7, 10.4)
    box(3.2, 9.6, 0.8, 4.6, 13.3, 14.6)
    box(6.5, 11.0, 3.2, 4.6, 0, 3.0)
    # The solid base on the north side, and the open stair climbing across its front to the side passage.
    box(1.6, 6.5, 0.4, 4.6, 0, 3.0)
    for i in range(6):
        box(0.1, 6.5 - i * 0.95, -1.4, 0.4, 0.5 * i, 0.5 * (i + 1))
    box(0.1, 1.4, 0.4, 4.6, 0, 3.0)
    # The steel screen across the whole plot, standing clear of the terrace behind.
    box(0, 12.8, 4.6, 5.6, 0, 18.0)
    # The gallery floors behind it: terrace between a wall and the stair block, a long skylight on the north side.
    box(0, 12.8, 5.6, 24.5, 0, 13.4)
    box(2.9, 3.2, 5.6, 24.5, 13.4, 17.2)
    box(12.5, 12.8, 5.6, 14.0, 13.4, 17.2)
    box(9.2, 12.8, 14.0, 24.5, 13.4, 17.2)
    box(0.3, 2.6, 6.2, 24.0, 13.4, 14.0)
    # The street wall with its steel gates.
    box(0.0, 6.7, -7.8, -7.4, 0, 2.2)
    box(9.8, 12.8, -7.8, -7.4, 0, 2.2)
    return {
        'o': [s.box(0, 12.8, 0, 24.5)],
        'p': p,
        'v': 220,
        'g': ['###########',
              '###########',
              '#.........#',
              '#.#######.#',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '#.#######.#',
              '#.........#',
              '###########',
              '..#..####..'],
    }
