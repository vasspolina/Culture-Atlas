"""Villa Della Porta Bozzolo, Viale Camillo Bozzolo 5, Casalzuigno: the two-storey country house of the villa, its long front on the terraced garden, with
wings round a court behind it.

Plan: Lombardy's town map, whose lines agree with the aerials of 2015 and 2018 (the 2021 one leans by 5 m at the eaves); roof ridges and hips are read off
the 2015 and 2018 aerials.
Eaves, 10.8 m above garden and court: from two photographs taken square to the garden front, scaled by its 31.4 m. The town map says 15.5 m for the whole
house; the photographs of front and court, both two storeys, contradict it. Ridge about 14.6, from one of the same photographs, good to about 1 m.
Low wings and passage behind (5.4 to 5.9 m): the town map. Estimated: the roof of the north-east range and of the little round turret on the passage.
The ground behind the house rises about 5 m in terraces; the drawing stands on the level of the garden front and court.
Not drawn: stables, press, ice house, ticket office and restaurant, which stand apart to the south; garden walls and stairs; chimneys.

`along` runs north-north-west with the garden front, `out` east-north-east from the court to the garden.
"""
import math

B = 337.1


def draw(h):
    s = h.site(B, 45.906966747, 8.711747932)
    part = h.part
    p = []

    def plane(ring, low, rise, a, o):
        """A roof slope standing on `low`, falling towards (a, o)."""
        q = part(s.ring(ring), low, round(low + rise, 2), rise, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def wall(ring, top):
        p.append(part(s.ring(ring), 0, top))
    E, R = 10.8, 3.8
    # house on the garden
    wall([(-19.4, 1.7), (12, 1.7), (12, 14.6), (-19.4, 14.6)], E)
    plane([(-20.3, 15.5), (12.8, 15.5), (6.5, 8.1), (-12.5, 8.1)], E, R, 0, 1)
    plane([(-20.3, .7), (3, .7), (6.5, 8.1), (-12.5, 8.1)], E, R, 0, -1)
    plane([(-20.3, .7), (-12.5, 8.1), (-20.3, 15.5)], E, R, -1, 0)
    plane([(12.8, 15.5), (12.8, 1), (6.5, 8.1)], E, R, 1, 0)
    # long wing on the north side of the court
    wall([(5.2, 1.7), (5, -13.7), (4.2, -38.3), (15, -40.2), (16.5, -24.8), (15.5, 1.7)], E)
    plane([(4.2, 6), (3.2, -39.2), (9.7, -33), (9.7, 2)], E, 3.2, -1, 0)
    plane([(16, -4), (17.2, -25), (16, -41.2), (9.7, -33), (9.7, 2)], E, 3.2, 1, 0)
    plane([(3.2, -39.2), (16, -41.2), (9.7, -33)], E, 3.2, 0, -1)
    # wing on the west side of the court
    wall([(-11.2, -15), (5, -13.7), (4.5, -22.2), (-10.9, -22.9)], E)
    plane([(-12, -14.2), (5, -12.9), (9.7, -18.2), (-6.5, -18.8)], E, 3, 0, 1)
    plane([(-11.8, -23.8), (5, -23.1), (9.7, -18.2), (-6.5, -18.8)], E, 3, 0, -1)
    plane([(-12, -14.2), (-11.8, -23.8), (-6.5, -18.8)], E, 3, -1, 0)
    # north-east range, bent round the little inner court
    wall([(12, 5.8), (24, 5.9), (24.4, -19), (22, -19), (22, -11.5), (13.4, -11.5), (12, 1.7)], E)
    plane([(10, 6.7), (24.8, 6.8), (19, -3.5), (9.7, -.5)], E, 3, 0, 1)
    plane([(24.8, 6.8), (25.2, -12), (21, -12), (19, -3.5)], E, 3, 1, 0)
    plane([(9.7, -.5), (19, -3.5), (21, -12), (13.4, -12)], E, 3, 0, -1)
    # passage, turret and low wings behind
    wall([(16.4, -24.8), (32.3, -24.4), (32.1, -19.2), (16.4, -21)], 5.6)
    p.append(part(s.circle(26, -21.8, 2.7, 16), 0, 7.4, 1.3, 'cone'))
    wall([(19.5, -36.2), (23.3, -36.5), (23.9, -24.8), (20.5, -24.9)], 5.9)
    q = part(s.ring([(4, -38.1), (-9.4, -32), (4.1, -31.8)]), 0, 5.4, 1, 'skillion')
    q[5] = B - 90
    p.append(q)
    o = [(-19.4, 1.7), (5.2, 1.7), (5, -13.7), (-11.2, -15), (-10.9, -22.9), (4.5, -22.2), (4.1, -31.8), (-9.4, -32), (4.2, -38.3), (15, -40.2), (16.4, -24.8), (20.5, -24.9), (19.5, -36.2),
         (23.3, -36.5), (23.9, -24.6), (32.3, -24.4), (32.1, -19.2), (24.4, -19), (24, 5.9), (12, 5.8), (12, 14.6), (-19.4, 14.6)]
    return {'o': [s.ring(o)], 'p': p, 'v': 225,
            'g': ['...........',
                  '..#######..',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
