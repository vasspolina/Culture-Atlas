"""Museu da Fotografia Fortaleza, Rua Frederico Borges 545, by Marcus Novais Arquitetura (2017, ArchDaily): a concrete
wall and roof slab folded over a metal box that hangs above the glass entrance.

Plan and heights are OpenStreetMap's, which carries the city's building survey part by part: 13.6 m to the roof slab,
16 m to the stair and tank tower, 12.8 and 10.1 m for the rear range, 4.4 m for the ground floor round it. Inside those
the front is read from photographs (Flickr, ArchDaily): the slab is taken as 0.9 m thick, the box as set back 2.6 m
from its front edge and 1.4 m from its south edge, hung from 3 to 12.3 m, the sign slot and the door canopy to scale.
The rims on the roof are from an aerial photograph. The rear was seen only from above and from its own terrace.
`along` runs east from the street, `out` runs south.
"""


def draw(h):
    s = h.site(90, -3.734436, -38.48906)
    part, box = h.part, s.box

    outline = s.ring([(-4.3, -14.8), (30, -15), (36.1, -15.1), (36.2, -11.8), (37.3, -11.8), (37.7, 0.9), (32, 1), (32, 4.4),
                      (-1.1, 4.7), (-1.1, 0.8), (-4.3, 0.8)])
    p = [
        # The folded concrete: the north wall and the slab over the front.
        part(box(-4.3, 9.8, -14.8, -13.9), 0, 12.7),
        part(box(-4.3, 9.8, -14.8, 0.8), 12.7, 13.3),
        # Its rims, which frame a long panel to the north and a narrow one over the street.
        part(box(-4.3, 9.8, -14.8, -14.2), 13.3, 13.6),
        part(box(-4.3, 9.8, -9.9, -9.4), 13.3, 13.6),
        part(box(-4.3, -3.8, -14.2, 0.8), 13.3, 13.6),
        part(box(-1.9, -1.5, -9.4, 0.8), 13.3, 13.6),
        part(box(9.3, 9.8, -14.2, -9.9), 13.3, 13.6),
        # The hung metal box, with the slot of the sign cut in its front.
        part(box(-1.7, 6, -10.6, -0.6), 3, 4.9),
        part(box(-1.3, 6, -10.6, -0.6), 4.9, 6),
        part(box(-1.7, -1.3, -3.6, -0.6), 4.9, 6),
        part(box(-1.7, 6, -10.6, -0.6), 6, 12.3),
        part(box(-1.9, -1.3, -10.2, -3.6), 5, 5.9),
        # The glass hall under it, the white canopy, the steps and the ramp.
        part(box(0.6, 9.8, -13.9, -3.8), 0, 3),
        part(box(1.2, 12.8, -3.8, 0.8), 0, 3),
        part(box(-3.6, 0.6, -14, -4.4), 2.6, 3),
        part(box(-3.2, 0.6, -10.5, -4), 0, 0.45),
        part(box(-2.4, 0.6, -10.5, -4), 0.45, 0.8),
        part(box(-4.3, -2.6, -14.8, -10.8), 0, 0.9),
        part(box(-2.4, 1.2, -1.2, -0.9), 0, 1.3),
        # The body behind the box.
        part(box(6, 12.8, -13.9, 0), 3, 12.7),
        # The stair and tank tower.
        part(s.ring([(9.3, -3.7), (12.8, -3.7), (12.9, -5.9), (15.8, -5.9), (15.8, -7.9), (9.3, -7.9)]), 0, 16),
        # The rear range, stepping down to the south, and its roof along the north.
        part(s.ring([(12.8, -9.8), (23.9, -9.8), (23.9, -12.3), (30, -12.3), (30, -5.9), (12.8, -5.9)]), 0, 13.6),
        part(box(12.8, 17.4, -5.9, 0), 0, 12.8),
        part(box(17.4, 32.1, -5.9, -3.5), 0, 12.8),
        part(box(30, 32.1, -10.1, -5.9), 0, 12.8),
        part(box(17.4, 32.1, -3.5, -0.1), 0, 10.1),
        part(s.ring([(30, -11.8), (36.2, -11.8), (36.1, -15.1), (30, -15)]), 0, 6.2),
        part(s.ring([(9.8, -14.9), (30, -15), (30, -12.3), (23.9, -12.3), (23.9, -9.8), (9.8, -9.8)]), 0, 3.9),
        # The ground floor round it.
        part(s.ring([(32.1, -11.8), (37.3, -11.8), (37.7, 0.9), (32, 1), (32, 4.4), (-1.1, 4.7), (-1.1, 0.8), (12.8, 0), (32.1, 0)]), 0, 4.4),
    ]
    # The folded slab and wall round the hung box with its sign.
    mark = ['###########',
            '###########',
            '##.........',
            '##.#######.',
            '##.#######.',
            '##.#######.',
            '##.#.....#.',
            '##.#######.',
            '##.........',
            '########...',
            '##.#.#.#...']
    return {'o': [outline], 'p': p, 'v': 65, 'g': mark}
