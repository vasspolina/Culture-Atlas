"""Centro Storico Fiat, Via Gabriele Chiabrera 20, Turin: the two-storey Art Nouveau building on the corner of Corso Dante where Fiat
began, a museum of the company since 1963.

Measured, from the City of Turin's survey of building volumes (open, 1:1,000): the four walls (57.8 m on Corso Dante, 36.7 m on
Via Chiabrera) and the height, 12.1 m above the pavement. A photograph of the corner, its camera placed by the plan, puts the eaves about 1 m
lower; the survey is followed.
From the region's 2018 and 2024 aerials: the flat roof and the place and size of the long glazed roof light.
From that photograph: the corner block, about 10 m wide on Via Chiabrera and 8 m on Corso Dante, with its cornice a step higher and a
curved gable over each street front. Estimated: the height of those gables (2 m) and of the roof light (2.2 m).
Left out: the lettering, the scrolls on the gables, pipes and machines on the roof, and the lower hall behind, which has another address.

`along` runs west-north-west (bearing 285) from the street corner down Corso Dante, `out` north-north-east, so the building lies at out -36.7 to 0.
"""


def draw(h):
    s = h.site(285, 45.045984, 7.680062)
    r, b, part = s.ring, s.box, h.part
    o = r([(0, 0), (57.8, .2), (57.6, -37.1), (.4, -36.5)])
    E, C = 12.1, 12.5
    ps = [
        part(o, 0, E),
        part(b(-.3, 8, -10, .3), 0, C),
        part(b(14, 49.5, -20, -11.5), E, 13.1),                             # the roof light: kerb and glass
        part(b(15, 48.5, -18.5, -13), 13.1, 14.3, 1.2, 'gabled'),
    ]
    # the gable over each street front of the corner block: a low wall, then its curve in steps
    for half, top in ((4.6, 13.4), (3.1, 13.9), (2.5, 14.2), (1.7, 14.45)):
        ps.append(part(b(-.3, .3, -4.85 - half, -4.85 + half), C, top))
    for half, top in ((3.8, 13.4), (2.6, 13.9), (2.1, 14.2), (1.4, 14.45)):
        ps.append(part(b(3.85 - half, 3.85 + half, -.3, .3), C, top))
    mark = ['......###..',
            '.....#####.',
            '....#######',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.....#',
            '#.#.#.....#',
            '###########']
    return {'o': [o], 'p': ps, 'v': 235, 'g': mark}
