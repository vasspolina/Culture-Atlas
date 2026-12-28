"""Palazzo Mazzetti, Corso Vittorio Alfieri 357, Asti: a three-storey corner palace whose long street front bends slightly, with a range down the side
street and a lower wing behind it between a yard and the garden.

Outline: OpenStreetMap, checked against Piedmont's aerials of 2018, 2021 and 2024 (they lean, the feet of the walls agree).
Measured: the eaves, 16.5 m above Corso Alfieri, from open street photographs of 2016 (camera 2.56 m up, found from the width of the street; the
distance it gives to the corner agrees with the map to 0.3 m). The region's lidar mean for the whole plot, courts' wings included, is 14 m.
From the shift of the roofs between two aerials: back wing about 10 m at the eaves, the piece joining it to the palace about 14 m.
Read off the aerials: ridges, hips, the bend of the front. Estimated: the slope of the roofs, so the ridge (19.5 m).
Not drawn: the two-storey garden building behind the east end (mapped apart from the palace), the corner balcony, the portal.

`along` runs a little north of east with the longer part of the front, `out` south to the street.
"""
import math


def draw(h):
    s = h.site(80, 44.89952, 8.20068)
    part = h.part

    def plane(ring, low, rise, a, o):
        """A roof slope standing on `low`, falling towards (a, o)."""
        q = part(s.ring(ring), low, low + rise, rise, 'skillion')
        q[5] = round((80 + math.degrees(math.atan2(o, a))) % 360, 1)
        return q
    E = 16.5
    main = [(-39.8, 5.3), (-12.4, 10.2), (37.2, 8.8), (35.8, -6.2), (25.2, -5.8), (24.9, -8.8), (15.1, -7.6), (-4, -6.7), (-19.1, -6.7),
            (-27.3, -8), (-26.8, -17), (-35.4, -17.2)]
    x, b, e, n = (-32.5, -1.3), (-12.9, 2.2), (36.6, 1.5), (-30.2, -17.1)     # ridge: west hip, bend, east gable, end of the side range
    p = [part(s.ring(main), 0, E),
         plane([(-39.8, 5.3), (-12.4, 10.2), b, x], E, 3, -.176, .984),
         plane([(-12.4, 10.2), (37.2, 8.8), e, b], E, 3, .028, 1),
         plane([b, e, (35.8, -6.2), (25.2, -5.8), (24.9, -8.8), (15.1, -7.6), (-4, -6.7), (-11.4, -6.7)], E, 3, 0, -1),
         plane([x, b, (-11.4, -6.7), (-19.1, -6.7), (-27.3, -8)], E, 3, .176, -.984),
         plane([(-39.8, 5.3), x, n, (-35.4, -17.2)], E, 3, -.983, -.192),
         plane([x, (-27.3, -8), (-26.8, -17), n], E, 3, .983, .192),
         part(s.ring([(-27, -12), (-23.6, -11.8), (-23.4, -16.9), (-26.8, -17)]), 0, 14)]
    # wing between the yard and the garden, its roof lower than the piece that joins it to the palace
    p += [part(s.ring([(-18.9, -12.4), (-18.4, -23.2), (-3.6, -22.9), (-3.9, -10)]), 0, 10),
          plane([(-18.9, -12.4), (-18.4, -23.2), (-10.8, -23), (-11.2, -12.4)], 10, 2.7, -1, 0),
          plane([(-11.2, -10), (-10.8, -23), (-3.6, -22.9), (-3.9, -10)], 10, 2.7, 1, 0),
          part(s.ring([(-19.1, -6.7), (-18.9, -12.4), (-11.5, -12.4), (-11.5, -6.7)]), 0, 14),
          plane([(-19.1, -6.7), (-18.9, -12.4), (-14, -12.4), (-14, -6.7)], 14, 1.6, -1, 0),
          plane([(-14, -6.7), (-14, -12.4), (-11.5, -12.4), (-11.5, -6.7)], 14, 1.6, 1, 0),
          part(s.ring([(-11.5, -6.7), (-11.5, -10), (-3.9, -10), (-4, -6.7)]), 0, 14.5),
          plane([(-11.5, -5), (-11.5, -10), (-3.9, -10), (-4, -5)], 14.5, 2, 0, -1)]
    return {'o': [s.ring(main[:7] + [(-4, -6.7), (-3.6, -22.9), (-18.4, -23.2), (-19.1, -6.7), (-27.3, -8), (-27, -12), (-23.6, -11.8), (-23.4, -16.9)] + main[10:])],
            'p': p, 'v': 25,
            'g': ['.......####',
                  '..#########',
                  '.##########',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########']}
