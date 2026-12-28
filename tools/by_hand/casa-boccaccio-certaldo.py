"""Casa Boccaccio, Via Boccaccio 18, Certaldo: a brick tower on the street with a two-storey wing to its left (south-west) and a taller one to its
right that opens in a small loggia under the eaves.

Measured, from Tuscany's open data: the plan (building survey of 2006, three units: left wing, tower, right wing) and the roofs (2021 1 m surface model).
Heights count from the street in front, 127.5 m above the sea: tower 20.5; left wing front eaves 9.5, ridge 10.2, rear eaves 8.7; right wing eaves 12.7
to front and back, ridge 13.4.
Photographs seen: the front from the square (firenze.huopenair.com, siviaggia.it), along the street (alamy.com, whichmuseum.com), and the back from the
garden (fondoambiente.it).
Estimated from the photographs: the loggia's width, its opening (10.9 to 12.5 m up) and its depth.
Left out: the low brick house to the left, whose rear room opens on the same garden; no source seen says it is the museum's.

Frame: h.site(69, 43.548980555, 11.04425): `along` runs east-north-east up Via Boccaccio, `out` south-south-east; the front faces `out`.
"""


def draw(h):
    s = h.site(69, 43.548980555, 11.04425)

    def lean(ring, high, low, falls, base=0):
        q = h.part(s.ring(ring), base, high, high - low, 'skillion')
        q[5] = falls
        return q
    return {
        'o': [s.ring([(-7.9, .3), (12.1, .4), (11.1, -6.2), (4.1, -5.2), (2.6, -13.7), (-8.3, -12)])],
        'p': [
            lean([(-7.9, .3), (-1.8, .3), (-1.7, -4.6), (-8, -4.6)], 10.2, 9.5, 159),                                    # left wing, street slope
            lean([(-8, -4.6), (-1.7, -4.6), (-1.7, -5.2), (4.1, -5.2), (2.6, -13.7), (-8.3, -12)], 10.2, 8.7, 339),      # its long rear slope
            h.part(s.ring([(-1.8, .3), (2.8, .4), (3, -5.1), (-1.7, -5.2)]), 0, 20.5),                                   # tower
            h.part(s.ring([(2.8, .4), (12.1, .4), (11.7, -2.4), (2.9, -2.4)]), 0, 10.9),                                 # right wing, up to the loggia's sill
            h.part(s.ring([(7.4, .4), (12.1, .4), (11.7, -2.4), (7.4, -2.4)]), 10.9, 12.6),                              # closed end beside the loggia
            h.part(s.box(5, 5.35, 0, .35), 10.9, 12.6),                                                                  # the loggia's pillar
            lean([(2.8, .4), (12.1, .4), (11.7, -2.4), (2.9, -2.4)], 13.4, 12.7, 159, 12.5),                             # roof over it
            lean([(2.9, -2.4), (11.7, -2.4), (11.1, -6.2), (4.1, -5.2), (3, -5.1)], 13.4, 12.7, 339),                    # rear slope
        ],
        'v': 2,
        'g': ['....###....',
              '....#.#....',
              '....###....',
              '....#.#....',
              '....#######',
              '....###.#.#',
              '###########',
              '#.#.#.#####',
              '###########',
              '###.###.###',
              '###.###.###'],
    }
