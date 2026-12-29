"""Fujita Art Museum, Osaka: a white windowless box over a thin flat roof that floats out past a glass hall.

By Taisei Design Planners (Taisei Corporation), built 2020, opened 2022; two storeys above ground, one below, 10.94 m at the highest point and 10.08 m to the
eaves (Japan Institute of Architects yearbook). The outline of the broad roof is OpenStreetMap's and agrees with a recent aerial, which also gives
the white box. The height of the broad roof (5.3 m) is measured on a photograph from across the street at the scale of the published
height. Estimated: how far the glass stands back under the roof, and the tea room under the roof's southern tail. Left out: plant behind the
parapet, the garden, the old pagoda and the storehouse beside it.
`along` runs 138 degrees, down the street to the crossing; `out` runs from the street towards the park.
"""


def draw(h):
    s = h.site(138, 34.694978, 135.525124)
    roof = [(-19.4, 14), (28.8, 14.9), (28.8, 21.3), (41.2, 20.6), (41.2, 15.4), (44.4, 15.3), (45.1, -20.5), (-18.9, -21.3)]
    inner = [(-17.4, 12.6), (30.4, 13.5), (30.4, 19.6), (39.4, 19.4), (39.4, 13.6), (42.6, 13.5), (43.2, -18.8), (-17, -19.4)]
    p = [
        h.part(s.box(-14, 30.8, -14.5, 12.2), 0, 4.6),                    # the solid ground floor
        h.part(s.ring([(-14, -18), (40.6, -17.4), (40.2, 11.5), (30.8, 11.3), (30.8, -14.5), (-14, -14.5)]), 0, 4.6),   # the glass hall
        h.part(s.box(31.5, 38.4, 11.5, 18.4), 0, 4.6),                    # the tea room
        h.part(s.ring(inner), 4.6, 5),
        h.part(s.ring(roof), 5, 5.3),
        h.part(s.box(-14, 30.8, -17.7, 12.2), 5.3, 10.1),
    ]
    mark = ['...########',
            '...########',
            '...########',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#',
            '.#..#..#..#']
    return {'o': [s.ring(roof)], 'p': p, 'v': 282, 'g': mark}
