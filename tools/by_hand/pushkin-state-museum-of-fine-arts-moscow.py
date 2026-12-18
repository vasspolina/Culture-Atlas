"""Pushkin State Museum of Fine Arts, main building, Volkhonka 12, Moscow (Roman Klein, with Vladimir Shukhov for the
glass roofs and Ivan Rerberg as engineer, 1898 to 1912).

OpenStreetMap outlines the building well (relation 2421978: the 74 by 88 m block, the hexastyle portico on Volkhonka,
the shallow side projections and the two courts in the back half) but stands it at one height of 20 m, marked as
guessed, with no roofs. The outline is kept here and stands to the cornice; the court rings are left at a lower height
under glass. On it, from Esri aerial imagery (roofs seen square, the image shifted about 7 m north-west of the mapped
outline) and two Wikimedia Commons photographs from the Volkhonka forecourt (Gmii.jpg; Exterior views of the Pushkin
Museum 20220731): the glazed gabled roofs of the perimeter galleries, the two large glass lanterns over the front halls,
the central staircase hall and the hall behind it, the portico with its pediment, the tall attic behind the pediment
and the glass pyramid on it.

Published: the plan (a cross inside a rectangle), the Ionic portico after the Erechtheion, columns of about 10 m, glass
roofs. Estimated from the photographs: podium 2.5 m, cornice 15 m, pediment apex 19 m, attic 20.5 m, pyramid 25 m,
gallery glass ridges 18 m, lanterns 19.5 m, central halls 21 m. Plan positions come from the mapped outline and the
aerial view.

`along` runs south-west along the Volkhonka facade from its north-east corner; `out` runs north-west, into the
building, from the facade line (the portico stands out to out = -5.8).
"""


def draw(h):
    s = h.site(211.8, 55.747335, 37.606087)
    part = h.part
    m = h.mapped
    p = []

    def glass(a0, a1, o0, o1, base, top, shape='gabled', across=0):
        q = part(s.box(a0, a1, o0, o1), base, top, top - base, shape)
        q[6] = across
        p.append(q)

    # The block to the cornice, with the two courts left open in the outline.
    p.append([m['o'], 0, 15.0, 0, '', None, 0])
    # The side projections OpenStreetMap maps at 16 m (not the portico, which is drawn below).
    for q in m['p'][1:]:
        ring = q[0][0]
        if min(s.of(c)[1] for c in ring) > -1:
            p.append([q[0], 0, 16.0, 0, '', None, 0])
    # The Greek and Italian courts, under low glass roofs.
    glass(12.2, 25.5, 48.7, 77.5, 0, 15.0)
    p[-1][1:4] = [0, 15.0, 3.0]
    glass(46.7, 60.0, 47.9, 76.7, 0, 15.0)
    p[-1][1:4] = [0, 15.0, 3.0]
    # Glazed ridges over the perimeter galleries: front (either side of the portico), the two sides, the back.
    glass(1, 27, 2, 13, 15.0, 18.0)
    glass(46.5, 72.5, 2, 13, 15.0, 18.0)
    glass(0.5, 9.5, 14, 77, 15.0, 18.0)
    glass(62, 71, 14, 77, 15.0, 18.0)
    glass(1, 72, 79, 87, 15.0, 18.0)
    # The two large glass lanterns over the front halls.
    glass(10, 28, 16, 43, 15.0, 19.5, 'hipped')
    glass(45, 62, 16, 43, 15.0, 19.5, 'hipped')
    # The central axis: the staircase hall, and the larger hall behind it between the courts.
    glass(29, 44, 14, 47, 15.0, 21.0)
    glass(26, 46, 48, 86, 15.0, 21.0)
    # The attic behind the pediment, with the glass pyramid over the vestibule.
    p.append(part(s.box(28, 45.5, 0, 13), 0, 20.5))
    p.append(part(s.box(30.5, 43, 1, 13.5), 20.5, 25.0, 4.5, 'pyramidal'))
    # The portico: six Ionic columns across, two deep, under a pediment facing Volkhonka.
    glass(27.3, 46.2, -5.8, 1, 0, 19.0, across=1)
    p[-1][3] = 4.0
    # The broad steps up to it.
    p.append(part(s.box(25.5, 48, -11, -5.8), 0, 1.2))
    p.append(part(s.box(26.5, 47, -8.5, -5.8), 0, 2.4))
    # Its mark: the portico, with the attic and the glass pyramid above the pediment.
    mark = ['....###....',
            '..#######..',
            '..#######..',
            '.....#.....',
            '...#####...',
            '.#########.',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the forecourt on Volkhonka, looking north-west at the portico.
    return {'o': [m['o'][0]], 'p': p, 'v': 302, 'g': mark}
