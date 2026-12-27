"""Vietnam Museum of Ethnology, Nguyen Van Huyen Road, Hanoi: a round white "bronze drum", a long "kite", a garden of houses.

The Bronze Drum building (architect Ha Duc Linh, shaped after a Dong Son drum) is a big sector of galleries, highest at
the middle, with a white rotunda and its steps at the entrance; low wings fan out behind it. The Kite building is one thin
flat roof, straight on the garden side and curved on the lawn side, where tall round columns carry it. In the garden stand
full-size village houses: the Bahnar communal house with its huge thatched roof, the Ede long house and others.
Plans are from OpenStreetMap, checked on Esri aerials. The Drum's heights are scaled from people on its steps (12.5 m at
the rotunda, 14.4 behind), the Bahnar house from its mapped length (18.5 m). Estimated: the Kite's height (17 m, from
its 3 to 4 storeys and the lean of its roof on the aerial), the raised strip on its roof, the number of its columns, the
Drum's low wings and all the smaller houses' heights.

In the first frame `along` runs north and `out` east. The second follows the Kite's straight side, the third the Bahnar
house.
"""
import math


def draw(h):
    lat, lon = 21.0400774, 105.7988403
    s = h.site(0, lat, lon)
    k = h.site(130, lat, lon)
    part, p = h.part, []

    # --- The Drum: the sector of galleries in rings that fall from the middle, its end walls bare.
    n, e = 59, -32
    for r0, r1, z in ((13.5, 18, 14.4), (18, 22, 13.6), (22, 26, 12.8), (26, 29.5, 12), (29.5, 32.2, 11.2)):
        p.append(part(s.arc(n, e, r0, r1, -28, 180, 24), 0, z))
    # The rotunda: a wall over the open entrance, a ring of windows, the roof disc; its dark steps to the west.
    p.append(part(s.circle(n, e, 11.6, 28), 0, 4.6))
    p.append(part(s.circle(n, e, 13.8, 32), 4.6, 9.8))
    p.append(part(s.circle(n, e, 12.6, 28), 9.8, 11.2))
    p.append(part(s.circle(n, e, 14.4, 32), 11.2, 12.6))
    for i in range(4):
        p.append(part(s.box(n - 7, n + 7, e - 21 + 1.3 * i, e - 11), .5 * i, .5 * (i + 1)))
    # The low wings: the long curved one to the north round its court, two red-roofed ones.
    north = part(s.ring([(89.1, -41.1), (92.1, -42.2), (100, -51.9), (96.4, -58), (107, -66.6), (110.8, -61), (114.8, -52),
                         (117.2, -43.5), (118.7, -33.6), (118.8, -24.7), (117.5, -16.7), (116.4, -13), (109.6, -14.9),
                         (90, -22.6), (91.4, -32)]), 0, 5.5)
    north[0].append(s.ring([(103.3, -41.6), (94.8, -38.9), (95.8, -33), (94.3, -22.8), (104, -20.4), (105.5, -31.9)]))
    p.append(north)
    p.append(part(s.ring([(109.6, -14.9), (103.3, -2.6), (98.4, 4), (82.2, -9.1), (90, -22.6)]), 0, 5))
    p.append(part(s.ring([(33.5, -11.1), (24.4, -3.6), (16.9, -21.3), (27.5, -24.7)]), 0, 5))

    # --- The Kite. Its straight side is at out 26.5; the curve has a radius of 107 m about out -51.1.
    c = 6.1, -51.1

    def bow(r, o, a=90):
        t = min(math.degrees(math.acos((o - c[1]) / r)), a)
        q = [(c[0] + r * math.sin(math.radians(-t + 2 * t * i / 30)), c[1] + r * math.cos(math.radians(-t + 2 * t * i / 30)))
             for i in range(31)]
        return k.ring([(q[0][0], o)] + q + [(q[-1][0], o)] if a < 90 else q)

    p.append(part(bow(101, 28.2, 32), 0, 16.2))
    p.append(part(bow(107, 26.5), 16.2, 17))
    p.append(part(k.box(-32, 46, 38.5, 47), 17, 17.9))
    for i in range(-9, 10):
        a = math.radians(4 * i)
        p.append(part(k.circle(c[0] + 104.3 * math.sin(a), c[1] + 104.3 * math.cos(a), .55, 8), 0, 16.2))
    # The glass wall towards the garden either side of the round glazed stair.
    p.append(part(k.box(-40, -19, 27.2, 28.2), 1, 14.5))
    p.append(part(k.box(-7, 53, 27.2, 28.2), 1, 14.5))
    p.append(part(k.circle(-13, 25.9, 6, 20), 0, 17.6))

    # --- The Bahnar communal house, on posts, its ladders to the south.
    b = h.site(79.4, lat + 70.7 / 110740, lon + 28.1 / (111320 * math.cos(math.radians(lat))))
    for a in (-7, -3.5, 0, 3.5, 7):
        for o in (-2.6, 2.6):
            p.append(part(b.circle(a, o, .35, 6), 0, 3.2))
    p.append(part(b.box(-7.3, 7.3, -2.9, 2.9), 3.2, 5.4))
    # The roof is as long at the ridge as a gable's, nearly, so it is laid up in courses that narrow to a blade.
    for z0, z1, l, w in ((5, 7.2, 7.9, 3.6), (7.2, 9.4, 7.6, 2.9), (9.4, 11.7, 7.3, 2.25), (11.7, 14, 7, 1.65),
                         (14, 16.3, 6.75, 1.05), (16.3, 18.5, 6.5, .5)):
        p.append(part(b.box(-l, l, -w, w), z0, z1))
    p.append(part(b.box(-2.6, 2.6, 2.9, 5), 2.8, 3.2))
    for a in (-2, 0, 2):
        for i in range(3):
            p.append(part(b.box(a - .35, a + .35, 5 + .8 * i, 5.8 + .8 * i), 0, 2.6 - .8 * i))

    # --- The Ede long house, low and 39 m long, on posts.
    for i in range(8):
        p.append(part(s.box(-25.6 + 5.1 * i, -25.1 + 5.1 * i, 89.8, 94.2), 0, 1.1))
    p.append(part(s.box(-26, 10.4, 89.6, 94.4), 1.1, 3))
    p.append(part(s.box(-27.3, 11.7, 88.9, 95.1), 2.8, 6.2, 3.4, 'gabled'))

    # --- The other houses: walls and roof, (ring, eaves, ridge, roof shape).
    for q, z, t, shape in (
            ([(42.4, 30.3), (28.2, 28), (26.3, 39.7), (40.5, 42)], 3.6, 7.4, 'hipped'),             # Tay
            ([(74.1, 52.5), (68.4, 58.7), (78.7, 68.3), (84.5, 62.1)], 2.4, 5.2, 'gabled'),          # Dao
            ([(93.1, 80), (85.1, 80.3), (85.6, 94.4), (93.6, 94.1)], 2.4, 5, 'gabled'),              # Hmong
            ([(146.6, 25.5), (137.5, 25.6), (137.6, 37.7), (146.7, 37.6)], 3, 5.8, 'hipped'),        # Ha Nhi, main
            ([(136.1, 37), (128, 37), (128.1, 43.5), (136.1, 43.5)], 2.6, 4.8, 'hipped'),            # Ha Nhi, second
            ([(-45.9, 49), (-50, 49.8), (-45, 74.7), (-40.9, 73.9)], 2.6, 4.8, 'gabled'),            # Viet, main
            ([(-41.2, 67.8), (-40.1, 73.6), (-23.9, 70.5), (-25.1, 64.6)], 2.5, 4.5, 'gabled'),      # Viet, cross house
            ([(-36.1, 52.4), (-37.1, 47.2), (-44.5, 48.9), (-44, 53.9)], 2.3, 4.2, 'gabled'),        # Viet, kitchen
            ([(-14.8, 5.6), (-20.1, 11.5), (-15.2, 15.9), (-10, 10)], 2.4, 4.8, 'gabled'),           # Cham, five
            ([(-20.5, 10.7), (-25.8, 5.8), (-33, 13.8), (-27.7, 18.6)], 2.4, 4.8, 'gabled'),
            ([(-19.4, 10.7), (-23.2, 7.3), (-18.6, 2.2), (-14.8, 5.6)], 2.4, 4.6, 'gabled'),
            ([(-27.9, 19.3), (-31.8, 23.3), (-26.2, 28.7), (-22.4, 24.6)], 2.4, 4.8, 'gabled'),
            ([(-27.9, 19.3), (-31, 16.2), (-34.9, 20.3), (-31.8, 23.3)], 2.2, 4, 'gabled')):
        x, y = (sum(v) / len(q) for v in zip(*q))
        p.append(part(s.ring([(x + .88 * (u - x), y + .88 * (v - y)) for u, v in q]), 0, z))
        p.append(part(s.ring(q), z - .2, t, t - z + .2, shape))

    outline = [s.ring([(118.7, -33.6), (118.8, -24.7), (116.4, -13), (109.6, -14.9), (98.4, 4), (82.2, -9.1), (69.9, -1.6),
                       (55.8, .2), (43.1, -3.7), (33.5, -11.1), (24.4, -3.6), (16.9, -21.3), (27.5, -24.7), (27, -32),
                       (43.4, -32.3), (46.6, -41.6), (55.3, -47.1), (62.7, -46.4), (70.4, -39.5), (86.2, -46.9),
                       (89.1, -41.1), (100, -51.9), (96.4, -58), (107, -66.6), (114.8, -52)]),
               bow(107, 26.5), b.box(-7.7, 7.7, -3.6, 3.6), s.box(-27.3, 11.7, 88.9, 95.1)]
    # The Bahnar communal house: the tall roof on its posts.
    mark = ['#.......#',
            '#########',
            '.#######.',
            '.#######.',
            '.#######.',
            '#########',
            '#########',
            '#########',
            '#.#.#.#.#',
            '#.#.#.#.#']
    return {'o': outline, 'p': p, 'v': 90, 'g': mark}
