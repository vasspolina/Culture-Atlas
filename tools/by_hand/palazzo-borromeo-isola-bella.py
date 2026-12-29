"""Palazzo Borromeo, Isola Bella, Stresa: the Borromeo palace at the north end of the island. A long front to the lake with the round-lobed hall
swelling from its middle, a lower three-storey pavilion wrapped round its west end, a court open to the landing, and wings running back between the
village and the garden.

Plan: the region's building volumes and OpenStreetMap, which agree within about 1.5 m, with roof lines read off the aerials of 2018 and 2024.
Heights: from two aerial photographs and one from the water, each through a camera fitted to that plan. Front: eaves 20 m, ridge 24; pavilion and court
fronts 15.8; hall 23.3 at the eaves, 28.6 at the top; good to about 0.5 m. Court's south range 12.2. Wings further back, good to about 2 m: garden wing
19, end block 18 to 24.5, bell tower 26. The region's lidar means (7 and 12 m) are too low for four storeys, so they were not used.
Estimated: roofs round the small inner court, the low roof between the back wings. Heights count from the terrace before the west end, which stands
about 4 m above the lake. Not drawn: the terrace, the houses that lean on the court's south range, chimneys, the iron lantern of the bell tower.

`along` runs north-east with the lake front, `out` south-east from the lake to the garden.
"""
import math


def draw(h):
    s = h.site(43, 45.8962, 8.52625)
    b, part = s.box, h.part
    p = []

    def plane(ring, low, rise, a, o):
        """A roof slope standing on `low`, falling towards (a, o)."""
        q = part(s.ring(ring), low, round(low + rise, 2), rise, 'skillion')
        q[5] = round((43 + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def wall(ring, top):
        p.append(part(s.ring(ring), 0, top))
    E, R = 20, 4.2
    # west part of the front, and the pavilion wrapped round it
    wall([(-25.5, -29.5), (4, -29.5), (4, -8.5), (-25.5, -8.5)], E)
    plane([(-26.4, -30.4), (4, -30.4), (4, -18.8), (-19, -18.8)], E, R, 0, -1)
    plane([(-26.4, -7.8), (4, -7.8), (4, -18.8), (-19, -18.8)], E, R, 0, 1)
    plane([(-26.4, -30.4), (-26.4, -7.8), (-19, -18.8)], E, R, -1, 0)
    wall([(-32, -28.6), (-25.5, -28.6), (-25.5, -8.5), (-10, -8.5), (-10, -6.5), (-32, -6.5)], 15.8)
    plane([(-33, -29.5), (-25.5, -29.5), (-25.5, -8.5), (-33, -5.6)], 15.8, 2.2, -1, 0)
    plane([(-33, -5.6), (-25.5, -8.5), (-10, -8.5), (-10, -5.6)], 15.8, .8, 0, 1)
    # east part of the front, with the wings round the small court
    wall([(20, -29.5), (47.4, -29.5), (47.4, 8), (8, 8), (8, -1.5), (28.5, -1.5), (28.5, -9), (20, -9)], E)
    plane([(20, -30.4), (48.3, -30.4), (37, -18.8), (20, -18.8)], E, R, 0, -1)
    plane([(20, -18.8), (37, -18.8), (28.5, -9), (20, -9)], E, R, 0, 1)
    plane([(48.3, -30.4), (48.3, 9), (37, -.8), (37, -18.8)], E, R, 1, 0)
    plane([(37, -18.8), (37, -.8), (28.5, -1.5), (28.5, -9)], E, R, -1, 0)
    plane([(48.3, 9), (8, 9), (8, -.8), (37, -.8)], E, R, 0, 1)
    # the hall
    hall = [(5, -36.6), (7.5, -38.6), (11.3, -39.4), (15, -38.6), (17.5, -36.8), (20.4, -36.9), (20.7, -32), (23.4, -30), (24.3, -26), (23.5, -22),
            (21, -19), (17.6, -17), (16.8, -14), (14.2, -12.2), (11.2, -11.6), (8.2, -12.2), (5.7, -14), (4.7, -17), (1.2, -19), (-1.2, -22), (-1.9, -26), (-1, -30), (1.3, -32), (1.5, -36.7)]
    p.append(part(s.ring(hall), 0, 28.6, 5.3, 'pyramidal'))
    p.append(part(b(15, 25, -19.5, -9.5), 0, 28, 2.8, 'pyramidal'))
    # middle, garden wing, and the strip towards the court
    wall([(-5, -8.5), (20, -11), (20, -1.5), (9, -1.5), (9, 35), (-5, 35)], 18.8)
    plane([(-5, -8.5), (3.5, -8.5), (3.5, 31), (-5, 35.5)], 18.8, 3, -1, 0)
    plane([(9.8, 9), (9.8, 35.7), (3.5, 31), (3.5, -8.5), (9.8, -8.5)], 18.8, 3, 1, 0)
    plane([(-5, 35.5), (9.8, 35.7), (3.5, 31)], 18.8, 3, 0, 1)
    wall([(-10, -8.5), (-5, -8.5), (-5, 36), (-10, 36)], 15.8)
    plane([(-10.6, -6.5), (-5, -6.5), (-5, 36), (-10.6, 36)], 15.8, 1.8, -1, 0)
    # south range of the court, and the low roof behind it
    wall([(-30, 13.5), (-10, 13.5), (-10, 27), (-21, 27), (-21, 18.5), (-30, 18.5)], 12.2)
    plane([(-21, 13), (-10, 13), (-10, 20), (-21, 20)], 12.2, 1.6, 0, -1)
    plane([(-21, 20), (-10, 20), (-10, 27), (-21, 27)], 12.2, 1.6, 0, 1)
    wall([(-21, 27), (-10, 27), (-10, 43), (-21, 43)], 11)
    p.append(part(b(-4.6, -2.1, 20.8, 23.3), 0, 26, .7, 'pyramidal'))
    # end block
    wall([(-10.8, 36), (-1, 36), (-1, 65.6), (-21.6, 65.6), (-21.6, 43), (-10.8, 43)], 18.3)
    plane([(-.3, 36), (-.3, 66.3), (-10.8, 58), (-10.8, 36)], 18.3, 6.2, 1, 0)
    plane([(-22.3, 42.5), (-10.8, 42.5), (-10.8, 58), (-22.3, 66.3)], 18.3, 6.2, -1, 0)
    plane([(-22.3, 66.3), (-.3, 66.3), (-10.8, 58)], 18.3, 6.2, 0, 1)
    o = [(-32, -28.6), (-25.5, -29.5), (-.9, -29.5), (1.3, -32), (1.5, -36.7)] + hall[:7] + [(23, -29.5), (47.4, -29.5), (47.4, 8), (9, 8), (9, 35), (-1, 36), (-1, 65.6), (-21.6, 65.6),
         (-21.6, 27), (-21, 18.5), (-30, 18.5), (-30, 13.5), (-10, 13.5), (-10, -6.5), (-32, -6.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 120,
            'g': ['.....#.....',
                  '....###....',
                  '...#####...',
                  '####.#.####',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########']}
