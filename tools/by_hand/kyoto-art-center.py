"""Kyoto Art Center, the former Meirin elementary school of 1931: two long school blocks around a yard, the hall block and a tower.

BELCA's prize sheet (2002) gives the year, the city's building office as probable designer and the works of 1999. From photographs
of the approach from Muromachi street and of the yard (the centre's site), the yard side of the hall block (BELCA) and two aerial
pictures. The plan and the heights are measured in the city's 3D model (Project PLATEAU, 2025): hall block 12.5 m at the tiled
eaves and 14.1 m on top, tower 14.6 and 17.8 m, entrance 5 and 6.9 m, north block 13.2 m, its rounded west end 9.2 m, south
block 12.9 and 17.3 m, lift 17.1 m. Estimated from the photographs: the porch on the approach, the loggia on the yard and the
arched bridge between the hall block and the north block.
`along` runs 91 degrees (east, from the street to the yard), `out` runs south.
"""


def draw(h):
    s = h.site(91, 35.0055, 135.7586)
    hall = [(-41.1, -.4), (5, .2), (4.8, 18.3), (-1, 18.3), (-.9, 17.5), (-41.1, 16.9)]
    p = [
        # The hall block with its sloping tiled edge.
        h.part(s.ring(hall), 0, 12.5),
        h.part(s.ring([(-40.7, 0), (4.6, .6), (4.4, 18.3), (-1, 18.3), (-.9, 17.1), (-40.7, 16.5)]), 12.5, 13.3),
        h.part(s.ring([(-39.8, .8), (3.5, 1.3), (3.3, 18.3), (-1, 18.3), (-.9, 16.6), (-40, 16.1)]), 13.3, 14.1),
        # The porch on the approach, the entrance and the tower over it.
        h.part(s.box(-36, -32, 16.8, 20.6), 0, 5.2, 1.9, 'gabled'),
        h.part(s.box(-8.8, -1.2, 18.4, 28.2), 0, 5),
        h.part(s.box(-8.1, -1.2, 19, 27.6), 5, 6.9),
        h.part(s.box(-.8, 3.9, 19.3, 27.7), 0, 14.6),
        h.part(s.box(-1.2, 4.4, 18.7, 28.2), 14.6, 17.8, 3.2, 'hipped'),
        # The lift by the yard, the loggia, the arched bridge.
        h.part(s.ring([(4.8, 11.6), (9.8, 11.7), (9.7, 16.4), (4.8, 16.3)]), 0, 17.1),
        h.part(s.box(5, 8, .4, 11.6), 3.3, 3.7),
        *[h.part(s.box(7.4, 7.8, o, o + .4), 0, 3.3) for o in (.6, 5.8, 11)],
        h.part(s.box(1.4, 6, -7.3, .3), 3.2, 6),
        *[h.part(s.box(1.4, 6, o, o + .8), 0, 3.2) for o in (-7.3, -3.9, -.5)],
        # The north block and its rounded west end.
        h.part(s.box(2.3, 45.9, -28.1, -16.7), 0, 13.2),
        h.part(s.ring([(.3, -27.7), (2.3, -27.6), (2.3, -11), (7.1, -11), (7.1, -9.3), (6.9, -8.6), (6, -7.6), (5.3, -7.3), (.3, -7.3)]), 0, 9.2),
        h.part(s.box(2.3, 7.1, -16.7, -11), 0, 10.7),
        # The south block.
        h.part(s.ring([(15.6, 16.6), (46.9, 16.6), (46.7, 35.4), (29, 35.2), (29.1, 28), (15.5, 27.8)]), 0, 12.9),
        h.part(s.ring([(5.7, 16.5), (15.6, 16.6), (15.5, 27.8), (5.5, 27.7)]), 0, 17.3),
    ]
    o = [s.ring([(-41.1, -.4), (5, .2), (8, .4), (9.8, 11.7), (9.7, 16.5), (46.9, 16.6), (46.7, 35.4), (29, 35.2), (29.1, 28), (-8.8, 28.2), (-8.8, 17.4), (-41.1, 16.9)]),
         s.ring([(.3, -28), (45.9, -28.1), (45.9, -16.7), (7.1, -16.7), (7.1, -9.3), (5.3, -7.3), (.3, -7.3)])]
    mark = ['......#####',
            '......#####',
            '......#.#.#',
            '##....#####',
            '####..#####',
            '#.####.....',
            '#.#.#######',
            '#.#.#######',
            '#####..#..#',
            '#.#.#..#..#']
    return {'o': o, 'p': p, 'v': 62, 'g': mark}
