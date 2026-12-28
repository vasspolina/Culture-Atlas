"""Holstebro Art Museum: the white villa of the tobacco manufacturer Soren Faerch by Andreas Clemmensen (1904-06), and the
galleries Hanne Kjaerholm built behind it, opened in 1981; the Faerch Wing followed in 2011, finished by Niels Christian
Andersen of Soren Andersen Architects (holstebrokunstmuseum.dk).

The villa has two storeys on a base, a hipped roof of black tiles and a rounded gable over the door; a lower hipped
pavilion stands in front of it to the north. The galleries are flat-roofed rows, stepped back beside the main road
and round a square court, each with a long glazed barrel vault 3 m wide. The Faerch Wing is the taller block to the
south-east.

From the map: the outline and the court. From dated aerials: the vaults and the taller block, with its height from the
shadows beside the others. Estimated from photographs from the ground and from drones: the heights of the villa, the
pavilion, the galleries (about 4.2 m) and the vaults. Left out: the lattice walk in the garden, the forecourt,
chimneys and dormers, and the Holstebro Museum to the south, a museum of its own that shares the entrance.

`along` runs east (bearing 88.5), `out` runs south.
"""


def draw(h):
    s = h.site(88.5, 56.35425, 8.62115)
    b, part = s.box, h.part
    N, E, S, W = 358.5, 88.5, 178.5, 268.5
    court = b(14.5, 24.4, -29.7, -18.5)
    galleries = s.ring([(-29.4, -14.4), (-26.2, -14.4), (-26.1, -20.8), (-10.7, -20.8), (-10.7, -29.4), (9.4, -29.4), (9.4, -38.0),
                        (14.7, -38.0), (14.7, -43.1), (29.0, -43.1), (29.0, -28.7), (34.8, -28.7), (34.8, -24.0), (40.2, -24.0),
                        (40.2, 2.2), (9.0, 2.2), (9.0, -2.7), (4.0, -2.7), (4.0, -13.5), (5.3, -13.5), (5.3, -16.1), (-7.0, -16.1),
                        (-7.0, -12.6), (-6.0, -12.6), (-6.0, -7.7), (-20.7, -7.7), (-20.7, -5.4), (-29.4, -5.4)])
    p = [part(b(-33.9, -20.7, -5.4, 13.2), 0, 14.2, 5.2, 'hipped'),           # the villa
         [[b(-34.1, -29.0, 0.3, 7.5)], 0, 11.6, 2.6, 'round', None, 1],       # the rounded gable over the door
         [[b(-24.5, -19.4, 0.9, 6.9)], 0, 12.0, 2.8, 'gabled', None, 1],      # the bay on the garden side
         part(b(-42.0, -29.4, -14.3, -5.3), 0, 8.8, 4.2, 'hipped'),           # the pavilion
         [[galleries, court], 0, 4.2, 0, '', None, 0],                        # the galleries round their court
         part(b(17.6, 37.4, -15.0, 0.9), 4.2, 6.1)]                           # the Faerch Wing
    # The barrel vaults over the galleries.
    for a0, a1, o0, o1 in ((-26.0, -7.0, -16.0, -12.7), (-10.7, 14.4, -24.2, -20.9), (9.5, 28.8, -37.8, -34.5),
                           (24.6, 35.6, -20.6, -17.4), (5.4, 17.4, -15.6, -12.5)):
        p.append(part(b(a0, a1, o0, o1), 4.2, 6.4, 1.6, 'round'))
    outline = s.ring([(-42.0, -14.3), (-26.2, -14.4), (-26.1, -20.8), (-10.7, -20.8), (-10.7, -29.4), (9.4, -29.4), (9.4, -38.0),
                      (14.7, -38.0), (14.7, -43.1), (29.0, -43.1), (29.0, -28.7), (34.8, -28.7), (34.8, -24.0), (40.2, -24.0),
                      (40.2, 2.2), (9.0, 2.2), (9.0, -2.7), (4.0, -2.7), (4.0, -13.5), (5.3, -13.5), (5.3, -16.1), (-7.0, -16.1),
                      (-7.0, -12.6), (-6.0, -12.6), (-6.0, -7.7), (-20.7, -7.7), (-20.7, 13.2), (-33.9, 13.2), (-33.9, -5.3),
                      (-42.0, -5.3)])
    # Its mark: the villa's front, the rounded gable under the hipped roof.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '####...####',
            '###.###.###',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '#####.#####']
    # From the forecourt and the main road, to the north-west.
    return {'o': [outline], 'p': p, 'v': 112, 'g': mark}
