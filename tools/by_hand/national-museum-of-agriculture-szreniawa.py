"""National Museum of Agriculture, Szreniawa: the palace of 1852-53 (dates from the map's heritage tag), the museum's emblem: a square two-storey villa on
a raised basement, one hipped tile roof, and a stepped gable in the middle of each side.

The museum is a farm estate of some twenty halls and sheds in the open; only the palace is drawn, and it stands about 230 m south-west of the pin.
Plan and heights: OpenStreetMap's outline (way 234416176), which fits Poland's national lidar surface model within half a metre; heights are that model's
less 93.1 m above sea, the ground at the front: eaves 11.0 m, top of the roof 16.3, ridges behind the gables 14.7 (front and back) and 13.7 (sides).
Scaled from straight-on photographs of the front and the east side: the steps of the gables (front 15.9 m, sides 15.0), the canopy over the side door and
the front steps. The west gable is seen aslant only, the north one only from the air: both are drawn as their opposite numbers. The roof's small dormers and
its chimney are left out.

`along` runs along the front to the south-east (bearing 118.3), `out` to the front garden, from the point given.
"""


def draw(h):
    s = h.site(118.3, 52.31447, 16.79577)
    plan = [(-9.5, 8.3), (-2.8, 8.3), (-2.8, 9), (4.5, 9), (4.5, 8.3), (11.1, 8.3), (11.1, 2.4), (11.8, 2.4), (11.8, -1.6), (11.1, -1.6), (11.1, -7.6),
            (4.5, -7.6), (4.5, -8.3), (-2.8, -8.3), (-2.8, -7.6), (-9.5, -7.6), (-9.5, -2.1), (-10.1, -2.1), (-10.1, 2.9), (-9.5, 2.9)]
    p = [h.part(s.ring(plan), 0, 11),
         h.part(s.box(-9.8, 11.4, -7.9, 8.6), 11, 16.3, 5.3, 'pyramidal')]

    def pitch(a0, a1, o0, o1, base, top, down):
        q = h.part(s.box(a0, a1, o0, o1), 11, top, round(top - base, 2), 'skillion')
        q[5] = (118.3 + down) % 360
        p.append(q)

    for o0, o1 in ((1, 8.6), (-7.9, -1)):                    # roofs behind the front and back gables
        pitch(-2.8, .85, o0, o1, 11.6, 14.7, 180)
        pitch(.85, 4.5, o0, o1, 11.6, 14.7, 0)
    for a0, a1, o0, o1 in ((2, 11.4, -1.6, 2.4), (-9.7, -1, -2.1, 2.9)):        # and behind the side ones
        m = (o0 + o1) / 2
        pitch(a0, a1, o0, m, 12.3, 13.7, -90)
        pitch(a0, a1, m, o1, 12.3, 13.7, 90)
    wide = ((3.65, 12.8), (2.5, 13.6), (1.85, 14.4), (1.2, 15.2), (.45, 15.9))
    slim = ((1, 12.9), (.72, 13.6), (.47, 14.3), (.2, 15))
    for o0, o1 in ((8.5, 9), (-8.3, -7.8)):
        base = 11
        for w, top in wide:
            p.append(h.part(s.box(.85 - w, .85 + w, o0, o1), base, top))
            base = top
    for a0, a1, o0, o1 in ((11.3, 11.8, -1.6, 2.4), (-10.1, -9.6, -2.1, 2.9)):
        base, m = 11, (o0 + o1) / 2
        for w, top in slim:
            w *= (o1 - o0) / 2
            p.append(h.part(s.box(a0, a1, m - w, m + w), base, top))
            base = top
    q = h.part(s.box(11.8, 13.4, -1.6, 2.4), 3.8, 4.6, .7, 'skillion')         # canopy over the side door
    q[5] = 118.3
    p.append(q)
    for i in range(4):                                                         # front steps
        p.append(h.part(s.box(-.8, 2.5, 9, 11.4 - i * .55), 0, round(.45 * (i + 1), 2)))
    return {'o': [s.ring(plan)], 'p': p, 'v': 48,
            'g': ['.....#.....',
                  '....###....',
                  '...#####...',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#####.#####']}
