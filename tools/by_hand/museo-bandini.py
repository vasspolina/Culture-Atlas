"""Museo Bandini, Via Giovanni Dupre 1, Fiesole: one tall plastered block under a low hipped tiled roof, four windows to the street, with a lower
wing at its left end that holds the door.

Measured, from Tuscany's open data: the plan (building survey, 2011) and the roofs (1 m surface model, 2021). Heights count from the street at the
middle of the front, 293.1 m above the sea; the street falls from 0.9 m above that at the door to 1 m below at the north corner. Main roof: 10.8
at the edge of the eaves, 12.6 at the top. Door wing: 9.3 at the street, 10.1 at the back.
Photographs seen: the street front from both ends and the north end (museidifiesole.it, ansa.it, whichmuseum.com).
Estimated: the reach of the eaves, 0.9 m, and the size of the door steps. The stone building left of the door is not the museum.

Frame: h.site(20, 43.807307, 11.292943): `along` runs north down the street, `out` east; the front faces `out`.
"""


def draw(h):
    s = h.site(20, 43.807307, 11.292943)
    main = [(.2, .3), (15.2, .3), (16.3, -11), (1.4, -11.9)]
    wing = [(-3.2, .3), (.2, .3), (.6, -5.4), (-2.2, -5.6)]
    lean = h.part(s.ring([(-3.5, 1.3), (.2, 1.3), (.6, -5.4), (-2.2, -5.6)]), 9.1, 10.1, .8, 'skillion')
    lean[5] = 110
    return {
        'o': [s.ring(main), s.ring(wing)],
        'p': [h.part(s.ring(main), 0, 10.7),
              h.part(s.ring([(-.7, 1.2), (16.1, 1.2), (17.2, -11.9), (.6, -12.8)]), 10.6, 12.6, 1.8, 'hipped'),
              h.part(s.ring(wing), 0, 9.2),
              lean,
              h.part(s.box(-3, 0, .3, 1.9), 0, 1.4),      # door steps
              h.part(s.box(-2.6, -.4, .3, 1.1), 1.4, 1.9)],
        'v': 312,
        'g': ['...........',
              '...########',
              '...#......#',
              '####......#',
              '#..#......#',
              '#..#.#.#.##',
              '##.#.#.#.##',
              '##.#......#',
              '###########'],
    }
