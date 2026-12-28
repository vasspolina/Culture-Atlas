"""Kunsthalle Erfurt in the Haus zum Roten Ochsen, Fischmarkt 7, Erfurt (built in 1562 for Jakob Naffzer, archiport.de):
a Renaissance town house in a closed row, three storeys to the eaves under a steep tiled roof whose ridge runs along
the square, with a two-stage gable in the middle of the front and a wing with its own steep roof behind.

Measured: the state's building model (LoD2, DETHL51P0000ewac, read through basemap.de): walls, eaves 12.7 m, ridge 21.2,
wing ridge 19. It leaves the front gable out, so that is scaled from two photographs taken square on, by the width of
the front (12.9 m): first stage to 16.5 m, second to 18.5, its small pediment to 19.4. OpenStreetMap way 144330769 agrees
to within half a metre. Photographs seen: the front (ten, from both sides). Not seen: the back, which comes from the building
model and the aerial. Estimated: how deep the gable runs into the roof. Left out: scrolls, statue, frieze, portal
columns, four small dormers. The low buildings and the hall in the yard behind are separate in both maps; no source
found says that they belong to the Kunsthalle, so they are not drawn.

Frame: h.site(159, 50.977686, 11.028408), the record's pin: `along` runs south-south-east along the front, `out` west-south-west,
away from the square (the front wall is at out = -5).
"""


def draw(h):
    s = h.site(159, 50.977686, 11.028408)

    def p(ring, base, top, roof=0, shape='', falls=None):
        q = h.part(s.ring(ring), base, top, roof, shape)
        q[5] = falls
        return q

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    P = [
        p([(-7.6, -5), (5.3, -4.8), (5.6, 7.3), (-7, 7.9)], 0, 21.2, 8.5, 'gabled', 249),      # house on the square
        p([(-6.8, 4), (1.4, 4), (2.6, 13.1), (-6.9, 12.5)], 0, 19, 6.5, 'gabled', 159),        # wing in the yard
        p(box(-4.7, 2.2, -5.1, -1.5), 12, 16.5),                                               # the gable's first stage
        p(box(-4.7, 2.2, -4.5, -.4), 16.5, 18.2, 1.7, 'gabled', 159),                          # its roof, behind
        p(box(-2.7, .2, -5.1, -4.4), 16.5, 18.5),                                              # second stage
        p(box(-2.9, .4, -5.2, -4.4), 18.5, 19.4, .9, 'gabled', 159),
    ]
    return {
        'o': [s.ring([(-7.6, -5), (5.3, -4.8), (5.6, 7.3), (1.7, 7.4), (2.6, 13.1), (-6.9, 12.5), (-7, 7.9)])],
        'p': P,
        'v': 230,           # from the square, a little from the north
        'g': ['.....#.....',
              '....###....',
              '.#..###..#.',
              '.#########.',
              '.##.#.#.##.',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '####...####',
              '####...####'],
    }
