"""The Place, 17 Duke's Road, London: the drill hall of the Artists' Rifles (R. W. Edis, 1888 to 1889), a brick and
terracotta front house with a shaped gable and the long hall behind it, joined to the dance school's studios on Flaxman
Terrace (Allies and Morrison, 2001), entered through a glazed stair tower.

Measured: every main height, from the Environment Agency's open 1 m laser survey (first and last return), above the
pavement: front house ridge 13.1, hall ridge 12.6, studios 9.0, 11.0, 13.3 and 13.9. The plan is OpenStreetMap's (way
513152399), which fits the survey to half a metre, with the parts told apart by the survey and the aerial.
OpenStreetMap's outline also takes in the two-storey office block 20 Flaxman Terrace / 18 Duke's Road, let on its own:
not drawn. Scaled from a photograph of the front: its parapet (10.4) and the gable's steps (11, 12.4, 13.8).
Estimated: the hall's eaves (7.4) and how far the slanted upper floor on Flaxman Terrace leans back.
Left out: dormers, chimneys, roof plant, railings.

`along` runs from Duke's Road into the block, north-east (bearing 57); `out` runs towards Flaxman Terrace, south-east.
"""


def draw(h):
    s = h.site(57, 51.52737, -0.12858)
    part, box, ring = h.part, s.box, s.ring

    def st(a, back=0):                                      # the line of Flaxman Terrace
        return (a, round(-9 + (27.4 - a) * .729 - back, 2))
    g = -7.75                                               # middle of the front
    p = [
        # The house on Duke's Road
        part(box(-43.7, -36, -16, .5), 0, 13.1, 2.7, 'gabled'),
        part(box(-36, -31, -16, .5), 0, 11.6),
        part(box(-43.8, -42.6, g - 2.05, g + 2.05), 0, 11),
        part(box(-43.8, -41.6, g - 1.45, g + 1.45), 11, 12.4),
        part(box(-43.8, -42.8, g - .6, g + .6), 12.4, 13.8),
        # The drill hall
        part(box(-31, -25.5, -11, .5), 0, 11.2),
        part(box(-31, -25.5, -16, -11), 0, 8.9),
        part(box(-25.5, 1.6, -16, -.3), 0, 12.6, 5.2, 'gabled'),
        # Between the hall and the studios
        part(box(1.6, 9.5, -15.7, -.3), 0, 9.6),
        part(ring([(2.8, -.3), (9.5, -.3), st(9.5), (2.8, 8.5)]), 0, 10.4),
        part(box(9.5, 20, -15.7, -9), 0, 2.4),
        # Studios on Flaxman Terrace: brick below, slanted glazed floor above
        part(ring([(9.5, -8.8), (16, -10.6), (20.5, -13.6), (23.4, -13.6), st(26.5), st(9.5)]), 0, 6.2),
        part(ring([(9.5, -8.8), (16, -10.6), (20.5, -13.6), (23.4, -13.6), st(26.5, .5), st(9.5, .5)]), 6.2, 8.6),
        part(ring([(9.5, -8.8), (16, -10.6), (20.5, -13.6), (23.4, -13.6), st(26.5, 1.2), st(9.5, 1.2)]), 8.6, 11),
        part(ring([(23.4, -15.7), (36.6, -15.7), (27.4, -9), st(26.5), (23.4, -13.6)]), 0, 9),
        # Range behind, ending in the glazed stair tower, and the last block of studios
        part(ring([(1.6, -23.4), (36.3, -23.4), (36.6, -15.7), (1.6, -15.7)]), 0, 13.3),
        part(ring([(18.7, -32.7), (43.5, -32.5), (43.5, -31.4), (46, -31.4), (46, -26.7), (43.2, -26.7), (43.1, -22), (36.3, -22.2),
                   (36.3, -23.4), (18.6, -23.4)]), 0, 13.9),
    ]
    outline = ring([(-43.7, -16), (1.6, -15.7), (1.6, -23.4), (18.6, -23.4), (18.7, -32.7), (43.5, -32.5), (43.5, -31.4), (46, -31.4),
                    (46, -26.7), (43.2, -26.7), (43.1, -22), (36.3, -22.2), (36.6, -15.7), (27.4, -9), st(9.5), (2.8, 8.5), (2.8, -.3),
                    (-31, .5), (-43.7, .5)])
    # The front: shaped gable, tall windows, the door under its pediment.
    mark = ['.....#.....',
            '....###....',
            '.#..###..#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
