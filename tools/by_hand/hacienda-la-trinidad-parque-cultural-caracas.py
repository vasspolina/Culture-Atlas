"""Hacienda La Trinidad Parque Cultural, Calle Rafael Rangel Sur, Caracas: an old estate, tobacco-drying houses since 1945.

The buildings the park's own signboard plan shows as its own: six brick drying houses (Secaderos) in a row, a seventh by the
car park, the old estate house (Casa Vieja), the long tiled building east of it, and the round garden pavilion. The Trapiche
next door is grey on that plan and is left out. The footprints are OpenStreetMap's, one by one, with the low west part of the
old house, the roof between the two houses and the pavilion placed from Esri's aerial picture. Heights are estimates from
visitors' photographs (door height as the measure): two-storey drying houses about 6.6 m to the eaves with tiled gables; the
old house two storeys with one-storey wings; the pavilion's and the long building's heights are guesses. The white garden
umbrellas are left out. `along` runs east and `out` runs south, in metres from the pin.
"""


def draw(h):
    s = h.site(90)

    def ring(pts):               # points given as (east, north)
        return s.ring([(e, -n) for e, n in pts])

    def gable(pts, eave, ridge, faces):      # `faces`: the bearing one slope looks along
        return [[ring(pts)], 0, ridge, round(ridge - eave, 2), 'gabled', faces, 0]

    houses = [[(-69.0, 15.5), (-59.4, 14.2), (-58.1, 23.4), (-67.8, 24.7)],
              [(-55.7, 14.1), (-46.8, 13.1), (-45.9, 20.6), (-54.8, 21.6)],
              [(-44.2, 12.5), (-35.4, 11.1), (-34.1, 18.5), (-42.9, 19.9)],
              [(-32.1, 10.3), (-23.3, 9.0), (-22.1, 17.0), (-30.9, 18.3)],
              [(-20.0, 8.1), (-10.7, 7.0), (-9.7, 15.4), (-19.0, 16.5)],
              [(-8.5, 5.0), (1.1, 3.6), (2.5, 13.0), (-7.2, 14.4)]]
    p = [gable(q, 6.6, 8.2, 188) for q in houses]
    p.append(gable([(-57.4, 30.0), (-65.3, 32.0), (-64.3, 40.8), (-56.0, 41.2)], 6.6, 8.2, 188))
    # The low brick rooms between the last four of the row.
    for q, r in ((2, 3), (3, 4), (4, 5)):
        a, b = houses[q], houses[r]
        p.append(h.part(ring([(a[1][0], a[1][1] + 1.5), (b[0][0], b[0][1] + 1.5), (b[3][0], b[3][1] - 2), (a[2][0], a[2][1] - 2)]), 0, 3.6))
    # The old house: the two-storey hall, its low wing on the court, and the low rooms to the west.
    p.append(gable([(2.5, -25.2), (26.4, -27.0), (25.2, -43.2), (1.6, -41.2)], 5.6, 8.4, 176))
    p.append(gable([(1.4, -41.2), (12.2, -42.1), (11.7, -48.4), (0.9, -47.4)], 3.2, 4.8, 176))
    p.append(gable([(-9.4, -32.4), (1.9, -33.4), (1.5, -39.4), (-9.8, -38.4)], 3.2, 4.8, 176))
    p.append(gable([(-9.8, -38.4), (1.5, -39.4), (0.9, -47.4), (-9.0, -46.4)], 3.2, 5.2, 176))
    # The roof between the houses, and the long tiled building.
    p.append(h.part(ring([(26.3, -25.6), (38.9, -26.4), (38.3, -31.6), (26.0, -31.0)]), 0, 3.3))
    p.append(gable([(38.3, -32.0), (39.9, -22.1), (76.7, -28.0), (75.1, -37.9)], 3.4, 5.8, 189))
    p.append(h.part(ring([(68.1, -26.6), (68.5, -23.9), (77.2, -25.3), (76.7, -28.0)]), 0, 3.3))
    # The round pavilion in the garden: posts and a tiled cone.
    c = s.circle(44.7, 41.5, 4.8, 8)
    p.append(h.part(c, 2.6, 5.0, 2.2, 'cone'))
    for a, o in ((48.5, 41.5), (47.4, 44.2), (44.7, 45.3), (42.0, 44.2), (40.9, 41.5), (42.0, 38.8), (44.7, 37.7), (47.4, 38.8)):
        p.append(h.part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, 2.6))
    outline = [ring(q) for q in houses]
    outline.append(ring([(-57.4, 30.0), (-65.3, 32.0), (-64.3, 40.8), (-56.0, 41.2)]))
    outline.append(ring([(-9.4, -32.4), (2.0, -33.4), (2.5, -25.2), (38.9, -26.4), (39.9, -22.1), (68.1, -26.6), (68.5, -23.9),
                         (77.2, -25.3), (75.1, -37.9), (38.3, -32.0), (25.9, -31.0), (25.2, -43.2), (12.2, -42.1),
                         (11.7, -48.4), (-9.0, -46.4)]))
    outline.append(c)
    # Its mark: two drying houses side by side.
    mark = ['..#.....#..',
            '.###...###.',
            '#####.#####',
            '#.###.###.#',
            '#####.#####',
            '###########',
            '#.#.###.#.#',
            '#.#####.###']
    # Seen from the lawn before the row of drying houses, from the south-west: the camera looks north-east.
    return {'o': outline, 'p': p, 'v': 25, 'g': mark}
