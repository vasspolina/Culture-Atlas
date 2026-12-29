"""Museo Francesco Borgogna, Via Antonio Borgogna 4, Vercelli: a three-storey palace behind a front garden, and behind it one-storey picture galleries,
lit from the roof, round a small court and a large hall.

Outline: the region's town map (surveyed at 1:2,000), checked against the aerial of 2018. It is truer here than OpenStreetMap, which draws the garden
side of the palace 3 m too far east.
Measured: eaves of the palace about 14 m, found from a photograph taken in Via Borgogna by fitting its camera to the plan (a second photograph gives
the same distance between the string courses). The galleries stand at .35 of that, about 5 m, from the shift of the roofs between the aerials of 2021
and 2024. With these the mean height over the museum is 8.9 m; the region's lidar gives 9.
Read off the aerials: the hipped roof, the court, the large hall a step higher than the galleries round it.
Estimated: slope of the roof (ridge 17.2 m), the hall's extra metre, the front steps and the terrace on the court.
Not drawn: skylights, the glazed lantern on the roof, balconies, railings.

`along` runs east from the street, `out` south.
"""


def draw(h):
    s = h.site(90, 45.32558, 8.42704)
    part = h.part

    def plane(ring, falls, low=14, rise=3.2):
        q = part(s.ring(ring), low, low + rise, rise, 'skillion')
        q[5] = falls
        return q
    A, B, C, D = (-9.6, -15.1), (7.8, -15.4), (7.9, 12.9), (-9.5, 12.9)
    house = [D, (-9.5, 7.7), (-10.2, 7.7), (-10.3, -9.7), (-9.5, -9.7), A, B, (7.9, -8.4), (5.4, -8.4), (5.6, 6.4), (8.1, 6.4), C]
    n, z = (-2.6, -9.3), (-2.6, 6.4)
    court = [(7.9, -8.4), (21.1, -8.7), (21.4, 6.2), (8.1, 6.4)]
    p = [part(s.ring(house), 0, 14),
         plane([D, (-9.5, 7.7), (-10.2, 7.7), (-10.3, -9.7), (-9.5, -9.7), A, n, z], 270),
         plane([B, (7.9, -8.4), (5.4, -8.4), (5.6, 6.4), (8.1, 6.4), C, z, n], 90),
         plane([A, B, n], 0), plane([D, C, z], 180),
         part(s.ring([B, (55, -16.2), (54.6, 11.9), C, court[3], court[2], court[1], court[0]]), 0, 5.1),
         part(s.ring([(27.7, -8.6), (47.5, -9), (47.5, 5.8), (27.9, 5.9)]), 5.1, 6.1),
         part(s.box(5.5, 7.4, -8.4, 6.4), 0, 1)]
    p += [part(s.box(-12.4 + .5 * i, -10.2, -8 + .5 * i, 6 - .5 * i), .2 * i, .2 * i + .2) for i in range(4)]
    return {'o': [s.ring(house[:7] + [(55, -16.2), (54.6, 11.9), C]), s.ring([(5.5, -8.4)] + court[1:3] + [(5.6, 6.4)])], 'p': p, 'v': 65,
            'g': ['.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '####...####',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '..#######..']}
