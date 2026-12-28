"""Galleria Regionale di Palazzo Bellomo, Via Capodieci 14-16, Ortigia, Syracuse: the stone palace of the 13th century enlarged by the Bellomo in the
15th (Electa's guide and Wikipedia), its court with an outdoor stair and a loggia, and to the west of it the plainer front and second court of the
convent of San Benedetto that took it over in 1722.

Measured: plan and wall heights from the Sicilian region's 1:2,000 map, which gives the ground and the eaves of each volume; here they are taken
from the street before the entrance (12.7 m above the sea on the same map): stone front 13.8 m, west front 12.5, wing between the courts 11.8, east
wing 11.9, loggia 10.9, west wing 8.7, gallery at the north end 11.3. Roof forms from the region's 20 cm aerial of 2019.
Worked out from photographs, within about 0.5 m: floor and arches of the loggia, the stair, the terrace that juts over the west front.
Estimated: the rise of the roof behind the stone front, the fall of the metal roof along the east lane.
The church of San Benedetto beside it is left out.

`along` runs east (bearing 90), `out` runs south to Via Capodieci.
"""


def draw(h):
    B = 90
    s = h.site(B, 37.05774, 15.29453)
    r, b, part = s.ring, s.box, h.part

    def fall(ring, base, top, rise, way):
        """A lean-to roof falling towards a bearing."""
        q = part(ring, base, top, rise, 'skillion')
        q[5] = way
        return q

    p = [  # stone front: tiled roof on the west part, terrace on the east
        part(r([(-9.7, 7.1), (0.6, 4.7), (0.7, 5.5), (6.0, 4.6), (6.0, 11.8), (-10.2, 14.4)]), 0, 13.8),
        part(r([(6.0, 4.6), (7.3, 4.3), (7.1, 2.9), (9.0, 2.7), (9.1, 0.3), (8.9, -5.2), (14.7, -5.3), (14.9, 10.4), (6.0, 11.8)]), 0, 13.2),
        fall(r([(-9.9, 10.8), (6.0, 8.2), (6.0, 11.3), (-10.1, 13.9)]), 13.8, 14.6, 0.8, 171),
        fall(r([(-9.7, 7.1), (6.0, 4.6), (6.0, 8.2), (-9.9, 10.8)]), 13.2, 14.6, 0.8, 351),
        # wing between the courts, east wing with its metal lean-to
        part(r([(-1.5, -13.1), (0.0, 1.7), (0.6, 4.7), (-9.7, 7.1), (-9.8, 2.8), (-11.0, -12.3), (-10.9, -25.4), (-1.3, -25.5)]), 0, 11.8),
        part(r([(8.3, -25.6), (12.2, -25.6), (12.3, -5.3), (8.9, -5.2)]), 0, 11.9),
        fall(r([(12.2, -25.6), (14.4, -25.6), (14.7, -5.3), (12.3, -5.3)]), 0, 11.9, 1.6, 90),
        # west front with its jutting terrace, west wing and back range of the second court
        part(r([(-9.7, 7.7), (-10.1, 13.1), (-23.0, 13.6), (-23.0, 8.4)]), 0, 12.5),
        part(r([(-10.1, 13.1), (-10.2, 14.4), (-23.0, 14.9), (-23.0, 13.6)]), 0, 11.2),
        part(r([(-10.2, 14.4), (-10.2, 15.5), (-23.0, 16.0), (-23.0, 14.9)]), 10.8, 11.2),
        part(r([(-23.0, 8.4), (-22.9, -25.2), (-16.7, -25.1), (-16.1, -13.2), (-18.6, -13.1), (-18.5, -8.4), (-19.5, -8.3), (-19.2, 3.2), (-9.8, 2.8),
                (-9.7, 7.7)]), 0, 8.7),
        # gallery across the north end
        part(r([(-10.9, -25.4), (-14.1, -25.2), (-14.6, -35.4), (7.2, -36.1), (14.7, -36.0), (14.5, -25.6)]), 0, 11.3)]
    # loggia at the head of the court
    p += [part(r([(0.0, 1.7), (9.1, 0.3), (9.0, 2.7), (7.1, 2.9), (7.3, 4.3), (0.7, 5.5), (0.6, 4.7)]), 0, 6.0),
          part(r([(0.4, 3.9), (9.0, 2.5), (9.0, 2.7), (7.1, 2.9), (7.3, 4.3), (0.7, 5.5), (0.6, 4.7)]), 6.0, 9.0),
          fall(r([(0.0, 1.7), (9.1, 0.3), (9.0, 2.7), (7.1, 2.9), (7.3, 4.3), (0.7, 5.5), (0.6, 4.7)]), 9.0, 10.9, 0.8, 351)]
    p += [part(s.circle(1.0 + 1.55 * i, 1.85 - 0.24 * i, 0.2, 8), 6.0, 9.0) for i in range(6)]
    # stair: along the loggia, then up the west side of the court
    p += [part(b(5.8 - 1.1 * i, 6.9 - 1.1 * i, -5.4, -3.2), 0, 0.6 + 0.55 * i) for i in range(5)]
    p += [part(b(-0.9, 1.4, -5.4, -3.2), 0, 3.3)]
    p += [part(b(-0.7, 1.4, -3.2 + 1.15 * i, -2.05 + 1.15 * i), 0, 4.0 + 0.65 * i) for i in range(4)]
    mark = ['...........',
            '....#######',
            '#####.#.#.#',
            '#.#.#######',
            '###########',
            '#.#.#######',
            '#####.##.##',
            '###.####.##',
            '#.#.####.##',
            '###.####.##',
            '...........']
    o = [(-23.0, 14.9), (-10.2, 14.4), (14.9, 10.4), (14.7, -5.3), (14.7, -36.0), (7.2, -36.1), (-14.6, -35.4), (-14.1, -25.2), (-22.9, -25.2)]
    # The street front, from the west end where one comes on it.
    return {'o': [r(o)], 'p': p, 'v': 12, 'g': mark}
