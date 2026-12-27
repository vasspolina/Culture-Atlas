"""Bethlen House (Bethlenovsky dom), Dolna 8, Banska Bystrica: the seat of the Central Slovakia Gallery.

A town house grown from a tower house of the late 14th century, rebuilt after the fire of 1554 and again in 1610, when the
high attic was added over the first floor (the gallery's own page). From the street a tall plain wall with a deep cornice,
small windows and blind niches at the top, and a stone gateway at its right-hand end. It stands in a row; the houses on
either side and the buildings behind its yard are left out.

Measured: the plan from OpenStreetMap (way 61154334, 14.8 by 27 m). The roof, two low slopes with the ridge parallel to the
street, is from the aerial view.
Estimated: the heights (cornice 12.6 m, ridge 15.4 m), from the gateway and the storeys in two photographs of the front.
Seen: the front from both ends and an aerial view; the back only from above.

`along` runs north-east with the street (bearing 41); `out` runs to the street, whose wall is at 13.4.
"""


def draw(h):
    s = h.site(41, 48.7344925, 19.1434036)
    part, box = h.part, s.box
    house = [(-7.1, 13.4), (-7.6, -13.4), (7.4, -14.2), (7.5, 13.4)]
    p = [
        [[s.ring(house)], 0, 15.4, 2.8, 'gabled', 131, 0],
        # The cornice in two steps, over the street.
        part(box(-7.1, 7.5, 13.4, 13.7), 11.5, 12.1),
        part(box(-7.2, 7.6, 13.2, 14), 12.1, 12.7),
        # The gateway: two pilasters and the lintel over the arch.
        part(box(3.2, 3.8, 13.3, 13.65), 0, 3.9),
        part(box(6.4, 7, 13.3, 13.65), 0, 3.9),
        part(box(3.1, 7.1, 13.3, 13.75), 3.9, 4.6),
        # The chimney on the back slope.
        part(box(-2.9, -1.7, -10.4, -9.2), 12.5, 15.2),
    ]
    # The front: the attic's small windows, the first floor, the gate at the right.
    mark = ['###########',
            '###########',
            '#.........#',
            '#.#..#..#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#......####',
            '#.#.#..#..#',
            '#.#.#..#..#',
            '########..#']
    return {'o': [s.ring(house)], 'p': p, 'v': 325, 'g': mark}
