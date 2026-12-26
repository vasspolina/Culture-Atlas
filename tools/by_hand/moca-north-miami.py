"""Museum of Contemporary Art North Miami, the Joan Lehman Building (Gwathmey Siegel & Associates, opened 1996).

Plan: OpenStreetMap's outline, which fits the aerial photograph (Esri World Imagery); the parts inside it are read from
that aerial. Photographs on Wikimedia Commons (north and north-west sides) and the architects' own page show the art
pavilion with its butterfly roof draining through a spout over the round basin, a low box set through it at an angle, the
porch, the yellow drum and the vaulted end of the long gallery. No height is published. OpenStreetMap gives 10.2 m for the
whole. The heights here are estimated from the photographs against the plan (pavilion 7.3 m at its corners, drum
7 m, vault 9.3 m) and, for the south wing (7.5 m), from the length of its shadow. `e` runs east and `n` north of the middle.
"""


def draw(h):
    s = h.site(90, 25.8898, -80.18304)

    def q(*pts):
        return s.ring([(e, -n) for e, n in pts])

    part = h.part
    well = s.circle(17.6, 8.6, 3.4, 20)
    outline = q((4.5, 24.1), (10.8, 18.7), (11.1, 20.7), (12.8, 22.3), (14.7, 22.4), (16.3, 21.4), (16.8, 20.1), (20.3, 20.3), (20.7, 19.3), (22.1, 16.0),
                (23.8, 11.6), (25.3, 7.3), (26.1, 2.9), (26.4, -1.6), (26.4, -6.1), (25.8, -10.5), (25.0, -15.0), (23.8, -19.3), (22.2, -23.5), (5.1, -15.8),
                (-1.6, -9.6), (-6.9, -15.0), (-15.0, -24.1), (-20.3, -31.2), (-20.2, -35.8), (17.9, -34.0), (17.8, -31.5), (22.3, -31.4), (22.8, -47.1),
                (-24.3, -49.1), (-30.2, -24.1), (-28.0, -21.0), (-30.5, -18.7), (-10.0, 4.0), (-12.9, 6.4), (-15.3, 4.9), (-18.4, 11.8), (-21.0, 14.0),
                (-20.1, 15.1), (-21.3, 17.8), (-15.4, 20.4), (-12.5, 23.7), (-11.4, 22.6), (-8.7, 23.9), (-5.6, 17.1), (-3.7, 15.3))
    # The fan-shaped wing on the east, with its round open court.
    fan = q((12.3, 8.2), (16.8, 20.1), (20.3, 20.3), (22.1, 16.0), (23.8, 11.6), (25.3, 7.3), (26.1, 2.9), (26.4, -1.6), (26.4, -6.1), (25.8, -10.5),
            (25.0, -15.0), (23.8, -19.3), (22.2, -23.5), (5.1, -15.8))
    p = [[[fan, well], 0, 6.0, 0, '', None, 0]]
    p.append(part(q((12.3, 8.2), (5.1, -15.8), (-1.6, -9.6), (-3.0, -7.4)), 0, 5.6))
    # The porch towards the plaza, on piers.
    p.append(part(q((-3.7, 15.3), (4.5, 24.1), (10.8, 18.7), (16.8, 20.1), (12.3, 8.2), (2.7, 17.3), (-2.0, 12.4)), 3.9, 5.0))
    p.append(part(q((0.0, 14.6), (3.6, 18.5), (13.6, 16.2), (12.3, 8.2)), 0, 3.9))
    for e, n in ((4.4, 23.0), (9.6, 18.6), (0.4, 18.7)):
        p.append(part(q((e - .5, n), (e, n + .5), (e + .5, n), (e, n - .5)), 0, 3.9))
    # The yellow drum, its roof tipped back.
    p.append([[s.circle(13.7, -19.8, 2.75, 28)], 0, 7.0, 0.6, 'skillion', 190, 0])
    # The long gallery: a low wall on the street side, a strip of windows set back, and the vault.
    p.append(part(q((-30.5, -18.7), (2.7, 17.3), (12.3, 8.2), (-1.6, -7.0), (-6.9, -15.0), (-15.0, -24.1), (-20.3, -29.0)), 0, 6.0))
    p.append(part(q((-28.6, -18.6), (3.0, 15.8), (11.9, 7.7), (-19.7, -26.8)), 6.0, 9.3, 1.9, 'round'))
    # The south wing and the piece that joins it to the gallery.
    p.append(part(q((-30.2, -24.1), (-28.0, -21.0), (-20.3, -29.0), (-20.2, -35.8), (22.3, -33.9), (22.8, -47.1), (-24.3, -49.1)), 0, 5.8))
    p.append(part(q((-19.9, -35.8), (18.4, -34.0), (18.7, -42.8), (-19.9, -44.6)), 5.8, 7.5))
    p.append(part(q((17.8, -31.5), (22.3, -31.4), (22.4, -34.0), (17.9, -34.0)), 0, 5.8))
    # The art pavilion: a low square box, and through it at an angle the block with the butterfly roof.
    p.append(part(q((-21.3, 17.8), (-8.7, 23.9), (-2.7, 11.0), (-15.3, 4.9)), 0, 4.1))
    p.append([[q((-21.0, 14.0), (-16.5, 18.9), (-7.0, 10.0), (-11.4, 5.2))], 0, 7.3, 1.5, 'skillion', 43, 0])
    p.append([[q((-16.5, 18.9), (-12.4, 23.5), (-2.6, 14.8), (-7.0, 10.0))], 0, 7.3, 1.5, 'skillion', 223, 0])
    p.append(part(q((-18.3, 19.9), (-17.6, 20.6), (-15.9, 19.0), (-16.6, 18.3)), 5.5, 6.0))      # the spout
    # The butterfly roof, its spout and the low box before it.
    mark = ['#.........#',
            '###.....###',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '###.....###',
            '###.###.###',
            '###.###.###',
            '###.###.###']
    return {'o': [outline], 'p': p, 'v': 135, 'g': mark}
