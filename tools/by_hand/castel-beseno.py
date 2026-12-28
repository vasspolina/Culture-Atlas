"""Castel Beseno, on its hill above Besenello: the largest castle of Trentino, a chain of courts along a ridge. From south to north: the round south
bastion with ruined walls behind it, the long palace round the lower court, the middle buildings with the battlemented tower, the curved central bastion
over the approach, the upper court with a house on its wall, and the round north bastion beside the upper gate. A terrace held by the outer wall, with three small
round turrets, runs along the whole west side.

Measured, from the province of Trento's open lidar (surface and ground, half-metre grid, 2014 to 2018): every plan and height. Heights count from the ground
at the foot of the north bastion and the upper gate, 424 m above sea: walls of the bastions 13 (north and south) and 21 (central), battlemented tower 30,
palaces 17 to 26. The ridge falls away on the east and south, so there the real walls and rock go down further than drawn: up to 6 m under the bastions.
Checked against the province's aerial of 2015, OpenStreetMap's outlines and photographs from the air and from the north bastion.
Estimated: the merlons of the tower (1.8 high). Ruined walls are drawn at one mean height each; the battlements of the long walls are drawn as a solid top.
Left out: the walled tournament field and the lower gate, 12 to 15 m further down the hill; wells and garden walls.

`along` runs north-east with the ridge (36 degrees), `out` south-east, toward the tournament field.
"""
import math


def draw(h):
    B, G = 36, 4                                       # G: the ground level the heights below are lowered by
    s = h.site(B, 45.930886, 11.109366)
    r, b = s.ring, s.box
    p = []

    def P(ring, top, base=G, roof=0, shape=''):
        p.append(h.part(ring, base - G, round(top - G, 1), roof, shape))

    def lean(quad, eave, top, falls):
        """A single slope; falls: the way down, in degrees from `along` toward `out`."""
        P(r(quad), top, G, round(top - eave, 1), 'skillion')
        p[-1][5] = (B + falls) % 360

    def wall(pts, t, top):
        """A wall along the points, t thick, half to each side."""
        for (a0, o0), (a1, o1) in zip(pts, pts[1:]):
            d = math.hypot(a1 - a0, o1 - o0)
            x, y = -(o1 - o0) / d * t / 2, (a1 - a0) / d * t / 2
            P(r([(a0 + x, o0 + y), (a1 + x, o1 + y), (a1 - x, o1 - y), (a0 - x, o0 - y)]), top)

    # the terrace on the west side, its wall and turrets
    t1 = [(-89, -18.6), (-68, -19.6), (-68, -14), (-89, -11.5)]
    t2 = [(-62, -18.4), (-20, -14.3), (0, -12.4), (35, -9.6), (35, -4.8), (0, -3.5), (-32, -3.6), (-50, -7.8), (-62, -14)]
    t3 = [(35, -9.6), (60, -7.8), (107, -4.4), (112, 5), (105.5, 2), (92, -1.6), (78, 2.5), (62, -.5), (43, -4.8), (35, -4.8)]
    P(r(t1), 10.5), P(r(t2), 10.1), P(r(t3), 6.4)
    wall([(-89, -18.8), (-67, -19.4)], 1, 12.6), wall([(-62, -18), (-20, -13.9), (0, -12), (35, -9.2)], 1, 13.4), wall([(38, -9), (60, -7.4), (109, -4)], 1, 10)
    P(s.circle(-64.7, -20, 3.4, 20), 14.5), P(s.circle(36.7, -10, 3.2, 20), 13), P(s.circle(112.8, -3, 3.4, 20), 10.6)
    wall([(105.4, 2), (113, 5.6)], 1.2, 13), wall([(116, -2), (114.4, 7)], 1.2, 10.6)
    # south bastion: court, thick curved wall, cross walls and the ruined block
    so = [(-89.5, -18.6), (-96, -16.6), (-103, -12.2), (-107.6, -6), (-109.6, 0), (-108.4, 5.4), (-105, 10), (-100, 12.9), (-93, 14.3), (-87, 13.4), (-82, 10.8), (-79, 7)]
    si = [(-89.5, -15), (-95, -13.3), (-100.6, -9.6), (-104.2, -4.8), (-105.8, 0), (-105, 4.2), (-102.2, 8), (-98.4, 10.3), (-93, 11.2), (-88, 10.6), (-83.6, 8.4), (-80.6, 5.6)]
    P(r(so), 11.6)
    P(r(so + si[::-1]), 17)
    wall([(-89.4, -17), (-89.4, -9.5)], 1.6, 17), wall([(-89.4, -9.5), (-89.4, 0)], 1.6, 20.4)
    P(b(-89, -79.8, -9.5, -2), 11.5), P(b(-89, -79.8, -2, 6.6), 16)
    wall([(-89, -1.7), (-79, -1.7)], 1.2, 26), wall([(-79.6, -2.4), (-79.6, 7)], 1.7, 27.3), wall([(-88.5, 5.9), (-79, 5.9)], 1.3, 26), wall([(-79.8, -9.8), (-79.8, -2)], 1.2, 18)
    wall([(-89, -9.6), (-69, -9.8)], 1.3, 19)
    # lower court with its two palaces
    court = [(-79, -9.6), (-69, -9.8), (-50, -2.5), (-32, 2), (-20, 5), (-18, 10), (-22, 12), (-21, 19), (-34, 17), (-38, 18), (-48, 24), (-66, 6), (-79, 4)]
    P(r(court), 12)
    lean([(-68.8, -14.4), (-62.5, -14.4), (-49.4, -8), (-50.2, -2.3), (-58, -4), (-70, -9.4)], 22.8, 25.6, 68)
    lean([(-79.2, -2), (-65.6, -.4), (-67.2, 11), (-79.6, 6.8)], 19.7, 21.4, 278)
    lean([(-65.6, -.4), (-47.6, 17.4), (-48.8, 29.6), (-67.2, 11)], 19.9, 21.4, 315)
    lean([(-47.6, 17.4), (-39, 9.7), (-36.6, 17.2), (-48.8, 29.6)], 19.9, 21.2, 230)
    P(b(-37.4, -21.4, 9.8, 18.2), 15.3), P(b(-34.4, -29.4, 17.6, 23.3), 23.4), wall([(-29.4, 18.6), (-21, 20.6)], 1.2, 19.4)
    # middle buildings
    lean([(-32, -3.6), (-20, -3.8), (-20, 5.2), (-32, 2.6)], 24.5, 26.2, 90)
    lean([(-20, -3.8), (-9.8, -3.8), (-9.8, 5.6), (-20, 5.6)], 26, 28.6, 270)
    lean([(-19.6, 5.6), (-9.8, 5.6), (-9.8, 10), (-12.4, 16.6), (-17.8, 20.6), (-22, 12.4)], 26.5, 30.8, 90)
    lean([(-9.8, 9.7), (2.3, 8.7), (3.2, 12.3), (-12, 16.2)], 27.5, 28.8, 78)
    P(b(-9.8, -5.8, -3.6, -.4), 26.6), P(b(-9.8, 2, -.4, 9.4), 15.6), P(b(-5.8, 2, -3.4, -.4), 16.5)
    lean([(1.2, 9.6), (4.6, 9.4), (15.4, 31), (10.6, 33.5)], 27.7, 28.8, 206)
    P(b(1.4, 3.4, .8, 9.6), 27.8)
    tw = (2.1, 6.4, -3.6, .9)
    P(b(*tw), 32.8)
    for a in (tw[0], (tw[0] + tw[1]) / 2 - .6, tw[1] - 1.2):
        for o in (tw[2], (tw[2] + tw[3]) / 2 - .6, tw[3] - 1.2):
            if not (tw[0] < a < tw[1] - 1.3 and tw[2] < o < tw[3] - 1.3):
                P(b(a, a + 1.2, o, o + 1.2), 34.6, 32.8)
    # central bastion: court and curved wall
    co = [(-20.6, 18.6), (-19, 23.6), (-14, 29.4), (-7, 34.8), (0, 38.4), (8, 41.2), (14, 42), (20, 40.4), (25, 36.4), (28.4, 31.4), (29.4, 27.6)]
    ci = [(-17, 20.4), (-15.4, 22.8), (-11.4, 27), (-4.8, 31.6), (1.6, 34.8), (9, 37.4), (14, 38), (18.4, 36.8), (22.4, 33.8), (25, 30.4), (26, 27)]
    P(r(co), 20.8)
    P(r(co + ci[::-1]), 24.8)
    # upper court, the range and the walls on its east side, the house on its north wall
    upper = [(3, -3), (43, -4.8), (43, 11), (32, 18), (18, 22), (14, 31), (4.6, 9.4)]
    P(r(upper), 14.8)
    wall([(6, -3.2), (34, -4.6)], 1.2, 17)
    P(r([(18.4, 22), (31, 18), (32.5, 22.3), (20, 26.4)]), 21.6), P(r([(20, 26.4), (32.5, 22.3), (33.2, 25.8), (20.6, 31)]), 28.2)
    P(r([(31, 18), (41.4, 13), (48, 17.4), (33.2, 25.4)]), 16)
    wall([(33, 25), (41, 21.4), (48.6, 17.6)], 1.6, 25.4), wall([(31, 18), (41.4, 13)], 1.2, 18.6), wall([(42, 11.6), (48.8, 17.4)], 2, 23)
    lean([(34, -2.6), (42.4, -2.6), (42.4, 6.8), (34, 6.8)], 22.6, 25.2, 180)
    P(b(36.4, 42.8, -5.2, -2.6), 20.3), wall([(38, -5), (42.6, -5)], .9, 26.2), P(b(39.9, 42.4, 6.8, 12.4), 23.4)
    # the narrow court to the north bastion
    P(r([(43, -4.6), (62, -.4), (62, 6), (43, 3.4)]), 14.4), P(r([(43, 3), (62, 6), (62, -.4), (78, 2.6), (91, -1), (91, 5.6), (76, 10), (48.6, 17.4), (43, 11.6)]), 11)
    wall([(43.4, -4.4), (61.6, -.6)], 1, 16), wall([(61.6, -.6), (78, 2.8), (92, -1.2)], 1.5, 18), wall([(48.6, 17.2), (60, 13.8), (75.6, 10)], 1.6, 18.8), wall([(62.2, -.4), (62.2, 6)], 1, 17)
    # north bastion with the house at its back
    no = [(75.4, 9.6), (75.2, 14), (77.8, 18.6), (81.6, 22), (87, 24.2), (92, 24.4), (97, 22.8), (101.2, 19.3), (104.2, 14), (105.3, 8), (105, 1.8)]
    ni = [(79, 10), (79.6, 14), (82.4, 17.8), (87, 20.4), (92, 20.4), (95.6, 19.2), (98.6, 16.2), (101, 12), (101.9, 8), (101.8, 5)]
    P(r(no + [(91, 5.4)]), 12.4)
    P(r(no + ni[::-1]), 17.8)
    lean([(91.4, -1.6), (104.8, -.4), (104, 5.6), (91.8, 6)], 17.8, 20.3, 90)
    return {'o': [r(q) for q in (t1, t2, t3, so, court, upper, co, no)] + [s.circle(a, o, 3.4, 20) for a, o in ((-64.7, -20), (36.7, -10), (112.8, -3))], 'p': p, 'v': 262,
            'g': ['......#.#..',
                  '......###..',
                  '......###..',
                  '...######..',
                  '...######..',
                  '#.########.',
                  '##########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '.#########.']}
