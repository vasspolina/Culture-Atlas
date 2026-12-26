"""NSU Art Museum Fort Lauderdale (Edward Larrabee Barnes, opened 1986; both from the museum's own page).

Plan: OpenStreetMap's outline, which fits the aerial photograph (Esri World Imagery). Photographs on Wikimedia Commons
show the plain white walls from the south, the south-west, Andrews Avenue and the court: the long curved wall on Las
Olas Boulevard, the wing on Andrews Avenue ending in a sharp prow, and between them a terrace over an open passage
with a steel stair and bridge before it. No height is published: 15.5 m is worked out from a photograph of the west wall
against its 27 m length in plan, and all the walls meet at one level in the photographs. The terrace, the passage and the
bridge are estimated. The glass tower behind in the photographs is another building. `e` runs east, `n` north of the pin.
"""


def draw(h):
    s = h.site(90, 26.1196, -80.1429)

    def q(*pts):
        return s.ring([(e, -n) for e, n in pts])

    part = h.part
    top, roof = 15.5, 14.6
    outline = q((-31.5, 26.9), (-30.6, 0.3), (-21.0, 5.6), (-13.2, 8.5), (-5.6, 9.2), (5.0, 9.4), (5.6, 0.2), (7.4, -7.9), (10.3, -14.9), (16.0, -21.0),
                (21.6, -26.2), (28.5, -30.1), (35.1, -32.3), (43.0, -32.2), (41.6, 30.2))
    # The gallery block behind the curved wall, its roof a little below the top of the walls.
    block = q((4.6, 28.5), (5.0, 9.4), (5.6, 0.2), (7.4, -7.9), (10.3, -14.9), (16.0, -21.0), (21.6, -26.2), (28.5, -30.1), (35.1, -32.3), (43.0, -32.2), (41.6, 30.2))
    inner = q((5.3, 27.9), (5.7, 9.4), (6.3, 0.4), (8.1, -7.6), (10.9, -14.5), (16.5, -20.5), (22.0, -25.6), (28.8, -29.4), (35.2, -31.6), (42.3, -31.5), (41.0, 29.5))
    p = [[[block, inner], 0, top, 0, '', None, 0], part(inner, 0, roof)]
    p.append(part(q((11.2, 1.9), (15.0, -2.0), (11.4, -5.8), (7.6, -1.9)), roof, 16.0, 1.4, 'pyramidal'))      # the skylight
    p.append(part(q((5.7, 4.9), (41.5, 5.3), (41.5, 4.7), (5.7, 4.3)), roof, 15.2))
    p.append(part(q((35.0, 28.3), (40.6, 28.5), (40.8, 22.8), (35.2, 22.6)), roof, 15.5))
    # The wing on Andrews Avenue: a sharp prow on the south, a hollow curve towards the court.
    p.append(part(q((-31.5, 26.9), (-30.6, 0.3), (-21.0, 5.6), (-13.2, 8.5), (-5.6, 9.2), (-3.0, 9.3), (-3.2, 28.2)), 0, top))
    # Between the two: rooms with windows over an open passage, and a terrace before them.
    p.append(part(q((-3.0, 15.6), (4.8, 15.8), (4.6, 28.5), (-3.2, 28.2)), 5.0, top))
    p.append(part(q((-3.0, 9.3), (5.0, 9.4), (4.8, 15.8), (-3.0, 15.6)), 5.0, 7.6))
    p.append(part(q((0.8, 11.0), (4.9, 11.0), (4.6, 28.5), (0.8, 28.4)), 0, 5.0))
    # The steel bridge and its stair in the court.
    p.append(part(q((-1.6, 9.4), (0.2, 9.4), (-8.0, -1.6), (-9.6, -0.5)), 6.0, 7.2))
    p.append(part(q((-9.6, -0.5), (-8.0, -1.6), (-7.4, -0.7), (-9.0, 0.4)), 0, 6.0))
    for i in range(6):
        k = i / 6
        e, n = -7.4 + 5.0 * k, -2.0 + 7.2 * k
        p.append(part(q((e, n), (e + 1.4, n - 1.0), (e + 2.2, n + .2), (e + .8, n + 1.2)), 5.2 - 5.2 * k - .1, 6.0 - 5.2 * k))
    # The prow on the left, the court, and the great curved wall.
    mark = ['...........',
            '#.....#####',
            '##...######',
            '###########',
            '###########',
            '###..######',
            '###..######',
            '###..######']
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
