"""National Gallery of the Cayman Islands, Esterley Tibbetts Highway, George Town. Danny Owens of OA&D Architects; opened
in January 2012.

Measured: the plan, from OpenStreetMap's outline, checked against Esri World Imagery. The levels are written on the
architect's front elevation, reproduced in Shane "Dready" Aquart's print on the gallery's site: parapet 25 ft 8 in over
the ground floor for the two-storey block, 13 ft for the curved wing, second floor at 12 ft, the skylight's tip scaled
off it at about 44 ft. The floor stands about 1 m over the drive (counted from the steps in the gallery's photograph).
From photographs: the entrance side only, with the canopy on leaning columns, the glass corners and the pyramid.
Estimated: how far the canopy stands out, and the outside stair at the north end (on the elevation and from above).
`along` runs north (bearing 5), `out` runs east toward the drive, from the pin.
"""


def draw(h):
    s = h.site(5)
    part = h.part
    p = []
    en = lambda pts: [s.of([h.pin[1] + e / s.k, h.pin[0] + n / 111320]) for e, n in pts]
    # The two-storey block: walls, the glass corners set in under the roof, the deep parapet, the skylight.
    p.append(part(s.box(5.0, 21.5, -15.3, 1.0), 0, 8.8))
    p.append(part(s.box(5.0, 8.4, 1.0, 3.9), 0, 6.9))
    p.append(part(s.box(18.2, 21.5, 1.0, 3.9), 0, 6.9))
    p.append(part(s.box(8.4, 18.2, 1.0, 3.0), 0, 6.9))
    p.append(part(s.box(5.0, 21.5, 1.0, 4.4), 6.9, 8.8))
    p.append(part(s.box(9.1, 17.4, -9.6, -1.3), 8.8, 14.4, 5.4, 'pyramidal'))
    # The entrance: platform, steps, canopy and its leaning columns.
    p.append(part(s.box(8.8, 18.2, 3.0, 6.0), 0, 1.0))
    for i in range(3):
        p.append(part(s.box(10.6, 14.6, 6.0 + i * .7, 6.7 + i * .7), 0, .75 - i * .25))
    p.append(part(s.box(8.4, 18.2, 3.0, 6.0), 5.5, 5.9))
    for foot, lean in ((9.9, -.9), (10.5, .9), (16.1, -.9), (16.7, .9)):
        for i in range(5):
            a = foot + lean * i / 4
            p.append(part(s.box(a - .15, a + .15, 5.2, 5.5), 1.0 + i * .9, 1.9 + i * .9))
    # The curved single-storey wing and the passage that joins it to the block.
    wing = en([(-9.0, 5.8), (-5.7, -14.9), (-2.6, -14.6), (-1.8, -21.2), (-0.1, -22.1), (5.8, -21.7), (11.7, -20.7),
               (13.9, -19.3), (15.4, -17.1), (15.9, -14.1), (15.4, -10.9), (13.7, -8.8), (11.7, -8.0), (9.8, -7.3),
               (8.5, -6.1), (7.7, -4.4), (8.1, -2.4), (8.4, -0.9), (7.8, 0.9), (6.9, 2.3), (5.1, 3.6), (3.5, 4.2),
               (1.6, 4.3), (-0.1, 4.2), (-1.6, 3.2), (-2.7, 2.2), (-3.3, 2.3), (-3.3, 5.5)])
    p.append(part(s.ring(wing), 0, 5.0))
    # The outside stair at the north end.
    p.append(part(s.box(21.5, 23.3, -6.0, -3.0), 4.4, 4.7))
    for i in range(6):
        p.append(part(s.box(23.3 + i * .7, 24.0 + i * .7, -6.0, -4.6), 0, 4.1 - i * .7))
    o = s.ring([(5.0, 1.0), (5.0, 3.9), (8.4, 3.9), (8.4, 6.0), (18.2, 6.0), (18.2, 3.9), (21.5, 3.9), (21.5, -15.3),
                (5.0, -15.3)] + wing)
    mark = ['.......#...',
            '......###..',
            '.....#####.',
            '....#######',
            '....#.....#',
            '....#######',
            '#####.#.#.#',
            '#...#.###.#',
            '#####.#.#.#',
            '#####.#.#.#']
    return {'o': [o], 'p': p, 'v': 278, 'g': mark}
