"""National Museum of Kandy, in the Palle Vahala of the old royal palace: one low white-walled storey round a closed
square, a tiled roof on every wing, three more tiled roofs side by side across the middle with a slot of light on each side.

Size and place are OpenStreetMap's outline (32 x 34 m). The roofs' plan (wings 6.8 m deep, ridges, the three middle
roofs, the two slots) is read on eight dated Esri satellite pictures of 2019 to 2024. No height is published: the eaves
(3.4 m) and the ridge (5.7) are scaled on a photograph of the front from its doorway; the middle roofs' heights (5.4 to
5.8) are estimates, since no photograph shows them from the side. The front, with the carved door, looks west.
`along` runs 357 degrees, north; `out` runs 87 degrees, east, away from the front.
"""


def draw(h):
    s = h.site(357, 7.293349, 80.642082)
    p = []
    A, O, D = 17.4, 16.6, 6.8     # half length and half width at the eaves, depth of a wing's roof

    def add(r, base, top, roof=0, shape=''):
        p.append(h.part(r, base, top, roof, shape))

    # The walls, on a brick footing, and the ground of the two slots.
    w = D - .7
    for q in (-1, 1):
        add(s.box(-A + .7, A - .7, *sorted((q * (O - .7), q * (O - w)))), 0, 3.4)
        add(s.box(*sorted((q * (A - .7), q * (A - w))), -O + .7, O - .7), 0, 3.4)
        add(s.box(-A + .5, A - .5, *sorted((q * (O - .5), q * (O - 1)))), 0, .5)
    add(s.box(-9.3, 9.6, -O + w, O - w), 0, 3.3)
    # The wings' roofs, meeting at the corners.
    for q in (-1, 1):
        add(s.box(-A, A, *sorted((q * O, q * (O - D)))), 3.2, 5.7, 2.3, 'hipped')
        add(s.box(*sorted((q * A, q * (A - D))), -O + D / 2, O - D / 2), 3.2, 5.7, 2.3, 'gabled')
    # Three hipped roofs across the middle.
    for a0, a1, top in ((3.8, 9.8, 5.4), (-3.7, 3.8, 5.8), (-9.4, -3.7, 5.4)):
        add(s.box(a0, a1, -O + D - .4, O - D + .4), 3.2, top, top - 3.4, 'hipped')
    # The doorway in the middle of the front, its timber frame up to the eaves, with the step before it.
    add(s.box(-1.2, 1.2, -O + .45, -O + .9), 0, 3.2)
    add(s.box(-1.8, 1.8, -O - .5, -O + .5), 0, .3)
    # The long low front: roof, wall with small windows, the door.
    mark = ['.#########.',
            '###########',
            '###########',
            '#.........#',
            '#.#.###.#.#',
            '#...###...#',
            '#...###...#',
            '###########']
    return {'o': [s.box(-A + .5, A - .5, -O + .5, O - .5)], 'p': p, 'v': 87, 'g': mark}
