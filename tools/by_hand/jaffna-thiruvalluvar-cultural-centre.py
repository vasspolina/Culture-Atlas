"""Thiruvalluvar (formerly Jaffna) Cultural Centre, Esplanade Road, Jaffna (Madhura Prematilleke, Team Architrave; built
2016 to 2020).

Three buildings round a raised square: the white colonnaded museum facing the road, the auditorium behind its south end,
and the learning tower, turned a little, at the back by the lake. Plan and heights are measured from the architects' own
plan at +2.55 m and section A-A (puuinfo.fi), both with scale bars: museum roof 13 m, wire dome 17.3, auditorium 14.4,
stage 18, tower floors to 48.45, the screen round the tower's roof terrace 58.4. Photographs from the air on the same page
and on awards.slia.lk confirm the massing. The plan is set on the ground by OpenStreetMap's outline of the museum (way
1180581538); aerial imagery leans here, so the place is good to 3 m or so. Estimated: the block behind the stage (12 m),
the stair block at the museum's north end (11.5 m) and the low stores under the tower.

`along` runs north-east with the museum's front (bearing 28.7), `out` runs towards the road; `x`, `y` below are positions on
the published plan, 9.5 to the metre.
"""
import math


def draw(h):
    s = h.site(28.7, 9.662838, 80.012266)
    part, p = h.part, []

    def at(x, y):
        return ((x - 320) / 9.5 - 33, 10 - (1188 - y) / 9.5)

    def box(x0, x1, y0, y1, z0, z1):
        (a0, o0), (a1, o1) = at(x0, y0), at(x1, y1)
        p.append(part(s.box(a0, a1, o0, o1), z0, z1))

    # The museum: a plinth, a hall set back behind a row of broad white piers, the cornice, and a glazed floor above.
    box(320, 892, 1078, 1188, 0, 2.5)
    box(334, 878, 1078, 1172, 2.5, 9.4)
    for x in [333 + 29.4 * k for k in range(9)] + [644 + 29.4 * k for k in range(9)]:
        box(x - 7.5, x + 7.5, 1172, 1188, 2.5, 9.4)
    for y in (1111, 1140):
        box(320, 334, y - 8, y + 8, 2.5, 9.4)
        box(878, 892, y - 8, y + 8, 2.5, 9.4)
    box(314, 898, 1078, 1194, 9.4, 10)
    box(328, 884, 1078, 1180, 10, 12.5)
    box(322, 890, 1078, 1186, 12.5, 13)
    # The formal entrance: steps up to the gap between the piers.
    for k, y in enumerate((1236, 1226, 1216, 1206)):
        box(548, 664, 1188, y, 0, .6 * (k + 1))
    # The wire dome over its skylight.
    a, o = at(605, 1130)
    p.append(part(s.circle(a, o, 3.4, 24), 13, 13.8))
    p.append(part(s.circle(a, o, 3.4, 24), 13.8, 17.3, 3.3, 'dome'))
    # The stair block at the north end, and the glazed lobby that leads to the auditorium.
    box(771, 833, 940, 1078, 0, 11.5)
    box(346, 476, 940, 1078, 0, 14)
    # The auditorium, the taller stage with its two side bays, and the block behind it.
    box(314, 507, 675, 940, 0, 14.4)
    box(314, 507, 543, 675, 0, 18)
    box(303, 523, 588, 657, 0, 18)
    box(507, 542, 692, 908, 0, 2.4)
    box(327, 490, 440, 543, 0, 12)
    p.append(part(s.ring([at(*q) for q in ((327, 440), (327, 310), (407, 253), (447, 308), (352, 350), (390, 440))]), 0, 5))

    # The learning tower: a solid foot, then screens of timber that step in as they rise.
    (cx, cy), t = at(499, 365), math.atan2(248 - 350, 588 - 352)

    def tower(x0, x1, y0, y1, z0, z1):
        c, n = math.cos(t), math.sin(t)
        p.append(part(s.ring([(cx + x * c - y * n, cy + x * n + y * c) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]), z0, z1))

    tower(-13.2, 13.2, -7.4, 7.4, 0, 12.1)
    for x, y, z0, z1 in ((13.7, 7.8, 12.1, 18.6), (13.7, 7.8, 18.8, 25.4), (13.2, 7.3, 25.6, 32.8), (13.2, 7.3, 33, 40.2),
                         (12.8, 6.9, 40.4, 48.4), (12.8, 6.9, 48.4, 52)):
        tower(-x, x, -y, y, z0, z1)
        tower(-x + .6, x - .6, -y + .6, y - .6, z1, z1 + .2)
    # The open screen round the roof terrace.
    for q in ((-12.4, 12.4, -6.5, -6.1), (-12.4, 12.4, 6.1, 6.5), (-12.4, -12, -6.5, 6.5), (12, 12.4, -6.5, 6.5)):
        tower(*q, 52, 58.4)
    # The viewing boxes at the gallery floor.
    tower(-7, 6, -8.2, -6.9, 44, 46.4)
    tower(-7, 6, 6.9, 8.2, 44, 46.4)
    # The stair from the square up to the tower's first floor.
    tower(-1, 7, 7.4, 13, 0, 7.3)

    outline = [s.ring([at(*q) for q in ((320, 1078), (320, 1188), (892, 1188), (892, 1078), (833, 1078), (833, 940), (771, 940), (771, 1078),
                                        (476, 1078), (476, 940), (507, 940), (507, 675), (523, 657), (523, 588), (507, 543), (490, 543),
                                        (490, 448), (645, 382), (588, 248), (447, 308), (407, 253), (327, 310), (327, 543), (314, 543),
                                        (303, 588), (303, 657), (314, 675), (314, 940), (346, 940), (346, 1078))])]
    # The tower over the colonnade, the small dome on its roof.
    mark = ['.......###.',
            '.......#.#.',
            '.......###.',
            '.......###.',
            '..##...###.',
            '..##...###.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 265, 'g': mark}
