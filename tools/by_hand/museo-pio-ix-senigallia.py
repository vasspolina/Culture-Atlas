"""Museo Pio IX, Palazzo Mastai, Senigallia: the brick palace of three storeys on Via Mastai, a street range and two short wings round a small court.

Plan: OpenStreetMap (relation 4063139), checked against the region's aerials of 2019 and 2022 and Esri's of 2023; ridges and hips are read from those.
The map joins the palace to two long narrow wings behind it. They have other roofs, on other lines, and no source shows whose they are: left out.
No open roof heights exist for the Marche. The eaves (14.2 m above Via Mastai) are solved from one photograph of the whole front, taken with a wide
lens, from the mapped length of 25 m; good to about 1 m. The street falls about 0.9 m from left to right in the same solution; drawn level.
Estimated: the ridge (16 m, a slope of about 20 degrees) and the low piece that closes the court at the back.

`along` runs north-west with the front, `out` north-east to the street.
"""


def draw(h):
    s = h.site(315, 43.71463, 13.21738)
    r, part = s.ring, h.part

    def lean(ring, high, low, falls):
        q = part(r(ring), low, high, high - low, 'skillion')
        q[5] = (falls + 315) % 360              # 0 falls along, 90 out
        return q
    E, R = 14.2, 16
    west = [(-11.2, 10.5), (-8.9, -10.8), (1.5, -8.7), (1.5, 10.5)]
    east = [(8.2, 10.5), (8.2, -7), (16.6, -5), (13.8, 10.5)]
    p = [part(r([(-11.2, 10.5), (-10.2, .9), (14.6, .9), (13.8, 10.5)]), 0, E), part(r(west), 0, E), part(r(east), 0, E)]
    f, a, b, o = 11.6, -4.6, 10.8, 5.8            # eaves over the street; where the ridges meet
    p += [lean([(-12.3, f), (14.9, f), (b, o), (a, o)], R, E, 90),
          lean([(1.5, .9), (8.2, .9), (b, o), (a, o)], R, E, 270),
          lean([(-12.3, f), (a, o), (-3, -9.6), (-9.9, -11)], R, E, 186),
          lean([(1.5, .9), (a, o), (-3, -9.6), (1.5, -8.7)], R, E, 6),
          lean([(14.9, f), (b, o), (12.6, -5.9), (17.6, -4.8)], R, E, 9),
          lean([(8.2, .9), (b, o), (12.6, -5.9), (8.2, -7)], R, E, 189)]
    p += [part(r([(1.5, -4.6), (8.2, -3.6), (8.2, -7), (1.5, -8.7)]), 0, 9)]
    return {'o': [r([(-11.2, 10.5), (-8.9, -10.8), (1.5, -8.7), (16.6, -5), (13.8, 10.5)])], 'p': p, 'v': 235,
            'g': ['###########',
                  '#.##.#.#.##',
                  '###########',
                  '#.##.#.#.##',
                  '#.##.#.#.##',
                  '###########',
                  '#.##.#.#.##',
                  '####.######']}
