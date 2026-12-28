"""Museo archeologico e d'arte della Maremma, Grosseto: the 19th-century former courthouse on Piazza Baccarini, three storeys
and seven windows wide, running back round narrow courts to a rounded corner. The diocese's museum of sacred art is inside.

Plan: Regione Toscana's building survey of 2007 (front range and long east range, a middle wing, a south range on the
street behind), with the west ends of the middle and south wings where OpenStreetMap ends the museum; the survey shows no
wall at the south one, whose roof runs on over the neighbour. Heights, above the piazza: the survey's eaves, 15.75 m, and
the region's 1 m surface model of 2021: ridges 17.7 m on the front and east ranges, 16.2 m on the middle and south wings,
whose street eaves are 14.6 m. From the survey alone: the stair block (13.7 m) and the low room (4.2 m) in the front court.
Photographs seen: the front and its east corner, with low hipped roofs and shallow eaves (archeologiatoscana.it,
italia.it, Grosseto Naturalmente Culturale); the region's aerial shows the courts and roofs. Estimated: the reach of
the eaves, 0.8 m, and the slope of the hip at the front's west end.
`along` runs east-north-east on the front; `out` runs south-south-east, away from the piazza.
"""
import math


def draw(h):
    s = h.site(65.9, 42.761321, 11.113758)
    part = h.part
    E, S, W, N = 65.9, 155.9, 245.9, 335.9

    def slope(pts, base, top, roof, down):
        return [[s.ring(pts)], base, top, roof, 'skillion', down % 360, 0]
    # front range, east range and the rounded corner
    main = s.ring([(-10.2, -20), (15.3, -20), (14.6, 9.4), (12.8, 14.9), (10.3, 22.4), (8.8, 24.8), (6.6, 26.7), (3.7, 27.9),
                   (.4, 27.8), (1.5, 8.3), (.7, -9.3), (-10.4, -9.8)])
    middle = s.ring([(-20.2, 6), (-18, -3.3), (1, -1.3), (1.5, 8.3)])
    south = s.ring([(-13.4, 12.4), (-6.7, 13.8), (-6.8, 14.9), (1, 16.8), (.4, 27.8), (-14.3, 24.1)])
    p = [part(main, 0, 15.7),
         part(middle, 0, 15.5),
         part(south, 0, 14.6),
         # front range: slopes to the piazza and the court, hipped at the west end
         slope([(-11, -20.8), (16.1, -20.8), (9, -15), (-5.2, -15)], 15.6, 17.7, 1.9, N),
         slope([(-11, -20.8), (-5.2, -15), (-11, -9.2)], 15.6, 17.7, 1.9, W),
         slope([(-11, -9.2), (-5.2, -15), (9, -15), (2.9, -9.2)], 15.6, 17.7, 1.9, S),
         # east range: ridge down its length, then a fan of roof round the corner
         slope([(16.1, -20.8), (15.4, 9.6), (7.5, 18), (9, -15)], 15.6, 17.7, 1.9, E + 2),
         slope([(9, -15), (7.5, 18), (.8, 17), (2.9, -9.2)], 15.6, 17.7, 1.9, W + 4)]
    rim = [(15.4, 9.6), (13.6, 15.2), (11, 22.8), (9.4, 25.3), (7, 27.4), (3.9, 28.7), (.3, 28.6)]
    for a, b in zip(rim, rim[1:]):
        # each piece of the fan falls square to its own edge
        p.append(slope([a, b, (7.5, 18)], 15.6, 17.7, 1.9, E + math.degrees(math.atan2(a[0] - b[0], b[1] - a[1]))))
    p += [slope([(7.5, 18), (.3, 28.6), (.8, 17)], 15.6, 17.7, 1.9, W + 4),
          # middle wing
          part(s.ring([(-20.4, 6.6), (-18.1, -3.9), (2, -1.8), (2.2, 8.9)]), 15.4, 16.2, .8, 'gabled'),
          # south wing: the ridge nearer the street behind
          slope([(-13.3, 11.9), (1.5, 16.2), (1, 21.8), (-13.9, 18.2)], 14.6, 16.2, .9, N + 14),
          slope([(-13.9, 18.2), (1, 21.8), (.4, 28.5), (-14.4, 24.8)], 14.5, 16.2, 1.6, S + 14),
          # stair block and low room in the front court
          part(s.ring([(-3, -9.4), (.9, -9.3), (.7, -1.3), (-3.4, -1.7)]), 0, 13.7),
          part(s.ring([(-10.4, -9.8), (-3, -9.4), (-3.4, -1.7), (-10.7, -2.5)]), 0, 4.2)]
    mark = ['...........',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#####.#####']
    # Seen from the piazza, looking south at the front and its east side.
    return {'o': [main, middle, south], 'p': p, 'v': 182, 'g': mark}

