"""Art Centre, Silpakorn University, in the old Wang Tha Phra palace, Bangkok: in front the throne hall, one white storey
under a steep red Thai roof in two tiers; behind it, joined by a two-storey wing, the yellow and white
residence called Tamnak Klang, two storeys under low hipped roofs.

Plan: OpenStreetMap's outline (20 x 14 m the hall, 20 x 17 m the residence), which seven dated Esri satellite pictures
(2015 to 2023) confirm; the ridges are read on them. No height is published. The hall's (floor 0.9 m, eaves 4.4, step between
the tiers 6.8, ridge 11.5) are scaled on a head-on photograph of 2008 against its 20 m; the residence's cornice
(9.2) on a courtyard photograph where it stands beside the hall's eaves; its ridges and the lower strip at the back are
estimates. The hall looks south, to the gate and the Grand Palace.
`along` runs 91 degrees, east; `out` runs 181 degrees, south, from the middle of the throne hall.
"""


def draw(h):
    s = h.site(91, 13.752814, 100.489961)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The throne hall: steps, floor, walls, the wide lower roof, the steep upper roof.
    add(-3, 3, 7, 8.6, 0, .45)
    add(-10.4, 10.4, -7.2, 7.6, 0, .9)
    add(-9.8, 9.8, -6.8, 6.8, .9, 4.4)
    add(-11, 11, -7.9, 7.9, 4.2, 9.8, 5.6, 'hipped')
    add(-8.1, 8.1, -4.6, 4.6, 6, 6.9)
    add(-8.4, 8.4, -4.8, 4.8, 6.8, 11.5, 4.7, 'gabled')
    # The porch: a flat canopy on posts before the doors.
    add(-5.2, 5.2, 6.8, 9, 3.7, 4)
    for a in (-4.8, 4.8):
        add(a - .2, a + .2, 8.5, 8.9, 0, 3.7)
    # The wing between, two storeys, its ridge running back to the residence.
    add(-4.7, 5.9, -15, -6.5, 0, 9)
    add(-5, 6.2, -21, -6.3, 8.9, 11.4, 2.5, 'gabled')
    # The residence: two storeys, a hipped roof, a lower strip along the back.
    add(-8.8, 11.3, -26, -13.3, 0, 9)
    add(-9.1, 11.6, -26.3, -13, 9, 12.4, 3, 'hipped')
    add(-8.8, 11.3, -30.6, -26, 0, 8)
    # The hall from the south: upper roof, wider lower roof, doors.
    mark = ['.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '#.#.#.#.#.#',
            '###########',
            '.#.......#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    o = [(-10, 7), (-9.8, -6.8), (-4.8, -6.8), (-4.8, -13.4), (-9.2, -13.4), (-9.1, -30.6), (11.5, -30.6), (11.4, -13.2), (6.2, -13.2),
         (6.1, -7.4), (10.1, -7.4), (10, 7)]
    return {'o': [s.ring(o)], 'p': p, 'v': 1, 'g': mark}
