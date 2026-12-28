"""Rotorua Museum, the former Bath House in the Government Gardens, Rotorua (opened 1908), a long timber-framed
building in the Elizabethan manner: a high gabled hall in the middle with a lantern on its ridge, and on each side
a double-gabled link and a wing where two pairs of gabled ranges cross around a raised flat roof.

Drawn: the hall with its cross gable, front bay, porch and ridge lantern; the links with their front verandas; both wings
with their crossing roofs and raised middles; the low flat-roofed rooms along the back. Left out: the many small roof
turrets (ventilators), the dormers, the finials and the scaffolding of the rebuilding.

Sources: OpenStreetMap way 137197434 for the plan; the open 1 m lidar of the Bay of Plenty (LINZ, 2018-2019), flown
before the strengthening work wrapped the building; photographs on Wikimedia Commons of the front, of the south wing and
from the roof. The restoration keeps the outside, so the measured building is the one that reopens.

Measured (lidar, above the front drive): hall ridge 20.8 m, its cross ridge 19.4, lantern about 30.5, wing ridges
10.1 to 11.1, raised roofs 12.3, veranda 4.2, back rooms 4.0. The ground at the back is about 2 m lower.
Estimated: the lantern's width and the height where its roof starts (from photographs), and the bay and porch depths.

`along` runs north from the pin, `out` runs east, away from the gardens' front lawn.
"""


def draw(h):
    s = h.site(0, -38.1356, 176.259)
    P, B = h.part, s.box

    def slope(a0, a1, o0, o1, base, top, roof, falls):
        q = P(B(a0, a1, o0, o1), base, top, roof, 'skillion')
        q[5] = falls
        return q

    p = [
        # the hall, its cross gable, the front bay and porch
        P(B(-8.4, 9.0, -5.9, 21.7), 0, 20.8, 9.0, 'gabled'),
        P(B(-8.9, 9.7, 3.5, 14.5), 0, 19.4, 6.0, 'gabled'),
        P(B(-2.8, 3.4, -7.8, -5.9), 0, 11.2),
        P(B(-4.4, 5.0, -8.7, -5.9), 0, 4.5),
        # the lantern on the ridge
        P(B(-0.6, 2.2, 7.4, 10.2), 18.5, 21.5),
        P(s.circle(0.8, 8.8, 1.15, 8), 21.5, 25.2),
        P(s.circle(0.8, 8.8, 1.7, 8), 25.2, 30.5, 5.3, 'cone'),
    ]
    # each side: (link from, to), (outer end), the two cross ranges, raised roof, back rooms
    for link, end, c1, c2, mid, back in (
            ((9.0, 25.0), (25.0, 53.2), (23.0, 32.0), (32.0, 41.3), (28.2, 35.8), (20.6, 45.0)),
            ((-25.0, -8.4), (-52.0, -25.0), (-31.8, -22.8), (-40.8, -31.8), (-35.4, -27.8), (-43.0, -20.6))):
        for o0, o1 in ((-3.6, 4.2), (6.8, 14.6)):
            p.append(P(B(*link, o0, o1), 0, 10.5, 4.4, 'gabled'))
            p.append(P(B(*end, o0, o1), 0, 11.1, 4.6, 'gabled'))
        p.append(P(B(min(link[0], end[0]) + 0.5, max(link[1], end[1]) - 0.5, 4.2, 6.8), 0, 6.3))
        # veranda in front of the link, lean-to behind it
        v = (9.0, 23.0) if link[0] > 0 else (-22.8, -8.4)
        p.append(P(B(*v, -7.4, -3.6), 0, 4.2))
        p.append(P(B(*v, 14.6, 18.6), 0, 4.0))
        for c in (c1, c2):
            p.append(P(B(*c, -13.4, 21.0), 0, 10.1, 4.2, 'gabled'))
        # raised flat roof with a slope to each side
        p.append(P(B(*mid, 0.4, 11.2), 0, 12.3))
        p.append(slope(mid[0] - 3.2, mid[0], 0.4, 11.2, 8.2, 12.3, 4.1, 180))
        p.append(slope(mid[1], mid[1] + 3.2, 0.4, 11.2, 8.2, 12.3, 4.1, 0))
        p.append(P(B(*back, 14.6, 23.6), 0, 4.0))
    outline = s.ring([(-52.8, -3.6), (-40.8, -3.6), (-40.8, -13.4), (-22.8, -13.4), (-22.8, -7.4), (-4.4, -7.4), (-4.4, -8.7),
                      (5.0, -8.7), (5.0, -7.4), (23.0, -7.4), (23.0, -13.4), (41.3, -13.4), (41.3, -3.6), (53.2, -3.6), (53.2, 14.6),
                      (45.0, 14.6), (45.0, 23.6), (20.6, 23.6), (20.6, 18.6), (9.0, 18.6), (9.0, 21.7), (-8.4, 21.7),
                      (-8.4, 18.6), (-20.6, 18.6), (-20.6, 23.6), (-43.0, 23.6), (-43.0, 14.6), (-52.8, 14.6)])
    g = ['.....#.....',
         '.....#.....',
         '....###....',
         '....###....',
         '...#####...',
         '..#######..',
         '#.#######.#',
         '###########',
         '###########',
         '##.##.##.##',
         '##.##.##.##']
    return {'o': [outline], 'p': p, 'v': 75, 'g': g}
