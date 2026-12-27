"""Sergey Kuryokhin Center for Contemporary Art, 93 Sredny Prospekt, Vasilievsky Island, St Petersburg.

The former Priboi cinema, rebuilt and reopened on 11 September 2025: three pale volumes stacked and fanned out from one
corner, each with a long glazed front that curves inwards to the square, the top one overhanging like a prow; behind
them the box of the hall.

Sources: Esri World Imagery of the finished building (every roof edge below is read from it); the published view of the
project and a photograph of the front under construction (sobaka.ru); OpenStreetMap way 22870120, which still has a
simplified outline and was used only for position. Opening date and floors: dp.ru, peterburg2.ru.
Measured from the aerial picture: the plan, to about a metre; the roofs are moved back about 0.2 m for each metre of
height to undo the picture's tilt. Read off the project view with standing people as the scale: ground floor 5.3 m,
first floor 10.3 m, top box from 11 to 16.8 m; about a metre of doubt. Estimated: the hall's box and the low rear strip.

Coordinates below are metres east and north of the pin.
"""


def draw(h):
    g = h.site(0, 59.93397, 30.245997)
    P = h.part

    def R(pts, z=0.0):                     # a roof edge read at height z, as (east, north), set back on its foot
        return g.ring([(n - 0.2 * z, e + 0.07 * z) for e, n in pts])
    # fronts, from the shared south-east corner to the north, curving in
    low = [(34.8, -4.8), (32.4, 4.0), (31.0, 10.5), (30.4, 17.4), (30.3, 26.4)]
    mid = [(34.5, -3.6), (30.5, 5.0), (26.4, 12.0), (23.2, 17.5), (21.4, 23.0), (20.7, 29.4)]
    top = [(27.0, 3.9), (22.5, 6.5), (18.6, 9.4), (14.1, 14.0), (9.5, 19.3), (5.7, 24.3)]
    body = [(5.0, 25.8), (-35.4, -3.6), (-21.3, -28.2), (-2.4, -18.0), (9.6, -13.2)]
    outline = R([(36.6, 33.6), (30.0, 32.4)] + low[::-1][:1] + mid[::-1][:1] + body + [low[0], (39.0, 9.6)])
    p = [
        # terrace and ramps before the front
        P(R([(30.0, 32.4), (36.6, 33.6), (39.0, 9.6), (36.0, -3.0), (32.4, 4.0), (30.4, 17.4)]), 0, 0.9),
        # ground floor
        P(R(low + [(22.4, 24.2), (20.7, 29.4)] + body, 5.3), 0, 5.3),
        # first floor
        P(R(mid + body, 10.3), 5.3, 10.3),
    ]
    # a parapet on each curved front, so that the curve reads
    for line, z in ((low, 5.3), (mid, 10.3)):
        p.append(P(R(line + [(e - 0.7, n - 0.3) for e, n in line[::-1]], z), z, z + 0.6))
    # the thin canopy over the entrance
    p.append(P(g.ring([(n, e) for e, n in [(30.8, 21.0), (30.9, 11.0), (33.9, 11.5), (33.7, 21.5)]]), 3.7, 4.0))
    # top box, its prow overhanging the first floor's roof
    box = top + [(-15.0, 5.7), (-2.4, -15.3)]
    p.append(P(R(box, 16.8), 11.0, 16.8))
    inner = [(16.0, 5.0), (12.0, 11.0), (4.0, 18.0), (-11.0, 5.0), (-3.0, -11.0)]
    p.append(P(R(inner, 11.0), 10.3, 11.0))
    # the hall's box behind it
    p.append(P(R([(-15.0, 4.8), (-25.8, -6.6), (-15.6, -23.7), (-2.4, -15.3)], 16.0), 10.3, 16.0))
    # cross walls that stand above the roofs, and plant
    p.append(P(R([(-15.4, 4.6), (-14.4, 5.2), (-2.0, -15.4), (-3.0, -16.0)], 17), 16.0, 17.5))
    p.append(P(R([(-24.6, -10.0), (-23.6, -9.4), (-15.4, -22.8), (-16.4, -23.4)], 16), 16.0, 16.8))
    p.append(P(R([(-1.8, 17.0), (5.2, 22.6), (12.6, 12.4), (5.4, 7.0)], 17), 16.8, 18.3))
    p.append(P(R([(-28.4, -12.6), (-25.6, -10.8), (-18.0, -23.4), (-20.8, -25.2)], 10), 10.3, 12.0))
    return {
        'o': [outline],
        'p': p,
        'v': 250,
        'g': ['...######..',
              '.#########.',
              '...#.#.#.#.',
              '#########..',
              '##########.',
              '#.#.#.#.##.',
              '##########.',
              '###########',
              '##.#.#.#.##',
              '##.#.#.#.##'],
    }
