"""Galeria Arsenal, ul. Mickiewicza 2, Bialystok: the old arsenal beside the Branicki Palace, home of the city's gallery. (The gallery's
second house, the former power station on Elektryczna Street, stands elsewhere and is not drawn.)

A long two-storey wing under a steep tiled roof, with a short wing at its north-east end and two more reaching into the courtyard; the
entrance lies in the recess between these two, up a low step. The western one ends in a gable, the wider eastern one in a hip.

Plan: OpenStreetMap way 242870221, which agrees with the state aerial and the lidar within about half a metre.
Heights: the Polish state surface model (0.5 m lidar, geoportal.gov.pl), above the courtyard at the entrance (134.8 m above sea):
eaves 7.0, ridges 11.0. Photographs of the entrance side show the same two storeys and the gable.
Left out: dormers, chimneys, the garden wall.

`along` runs north-east (bearing 52.4) with the long wing, `out` runs south-east, away from the courtyard; 0, 0 is 53.130565, 23.166694.
"""


def draw(h):
    s = h.site(52.4, 53.130565, 23.166694)
    P, B = h.part, 52.4
    E, T = 7.0, 11.0

    def roof(ring, shape, facing):
        q = P(ring, E, T, T - E, shape)
        q[5] = facing % 360
        return q
    p = [P(s.box(-60.6, 0.1, 2.3, 9.4), 0, E), P(s.box(-7.2, 0.1, -7.9, 2.3), 0, E),
         P(s.box(-51.1, -40.5, -1.3, 2.3), 0, E), P(s.box(-31.9, -15.7, -1.2, 2.3), 0, E),
         P(s.box(-40.5, -31.9, -1.2, 2.3), 0, 0.6),                         # the step before the door
         roof(s.box(-61.1, 0.6, 1.9, 9.9), 'hipped', B + 90),               # the long wing
         roof(s.box(-7.7, 0.6, -8.4, 9.9), 'hipped', B),                    # the north-east wing
         roof(s.box(-51.6, -40.0, -1.6, 5.9), 'gabled', B),                 # the western courtyard wing
         # The eastern courtyard wing: its ridge runs back to the long one; the front is a steep hip.
         roof(s.box(-32.4, -15.2, 2.0, 5.9), 'gabled', B),
         roof(s.ring([(-32.4, -1.7), (-15.2, -1.7), (-23.8, 2.0)]), 'skillion', B - 90),
         roof(s.ring([(-32.4, -1.7), (-23.8, 2.0), (-32.4, 2.0)]), 'skillion', B + 180),
         roof(s.ring([(-15.2, -1.7), (-15.2, 2.0), (-23.8, 2.0)]), 'skillion', B)]
    o = s.ring([(-15.7, 2.3), (-7.2, 2.3), (-7.2, -7.9), (0.1, -7.9), (0.1, 9.4), (-60.6, 9.4), (-60.6, 2.3), (-51.1, 2.3), (-51.1, -1.3),
                (-40.5, -1.3), (-40.5, 2.3), (-31.9, 2.3), (-31.9, -1.2), (-15.7, -1.2)])
    return {'o': [o], 'p': p, 'v': 142,
            'g': ['..#######..',
                  '.########..',
                  '##########.',
                  '#######.##.',
                  '#.#...#.#.#',
                  '###.#.#####',
                  '#.#...#.#.#',
                  '###.#.#####',
                  '###.#.#####']}
