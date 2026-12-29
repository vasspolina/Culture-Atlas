"""Mu.ZEE, Romestraat 11, Ostend: a former co-operative department store behind a hung wall of glass.

The museum has been shut for rebuilding since January 2025; this is the building as it stood before, as the photographs show it.
Measured: plan from OpenStreetMap; heights from the Flemish 1 m surface model (2013-2015): street front 17.6 m, set-back floor
20.6 m, roof rooms about 23.8 m over the street. The surface model also shows the set-backs along the street.
Estimated: the hung glass front (from 5 to 17 m, standing 0.9 m out, ending 6 m short of the right-hand corner), from street photographs.
Left out: the upright sign, the flags, the apartments and houses on either side and behind.
`along` runs south-south-east with the Romestraat (bearing 147.5), `out` runs into the block, measured from the record's pin.
"""


def draw(h):
    s = h.site(147.5, 51.22561, 2.91456)
    P = h.part
    p = [P(s.box(-24.8, 15.3, -9.1, 15.5), 0, 17.6),
         P(s.box(-19, 15.3, -10, -9.1), 5, 17),               # the hung glass front
         P(s.box(-19.5, 10.7, -5, 7), 17.6, 20.6),            # the set-back floor
         P(s.box(-24.8, 15.3, 7, 15.5), 17.6, 20.6),
         P(s.box(-12, -7, -5, -.8), 20.6, 23.6),              # roof rooms
         P(s.box(-7, 3.6, -.8, 5), 20.6, 24),
         P(s.box(.2, 3.6, -5, -.8), 20.6, 23.6),
         P(s.box(-18.5, -13, 5.5, 15.5), 20.6, 23.2),
         P(s.box(11, 15.3, 10.5, 15.5), 20.6, 23.3)]
    # The glass front in its two bands over the shop windows.
    mark = ['..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#...###...#',
            '#...#.#...#']
    return {'o': [s.box(-24.8, 15.3, -10, 15.5)], 'p': p, 'v': 262, 'g': mark}
