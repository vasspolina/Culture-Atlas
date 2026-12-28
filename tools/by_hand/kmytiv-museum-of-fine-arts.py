"""Kmytiv Museum of Fine Arts (named after Yosyp Buhanchuk), Kmytiv, Zhytomyr region: a purpose-built museum of 1985.

A long rendered front to the garden, cut by a saw of skylight roofs: three on each side, rising outwards, and in the
middle two larger slopes that rise towards each other and stop either side of a tall glazed slot over the entrance.

Sources: OpenStreetMap way 1167612213 (outline), an Esri aerial at zoom 18 (roofs; it lies about 6 m north-east of the
map, the map's position is kept) and five photographs of the front, one of them from about 1985.
Solved from the five photographs together, scaled by the outline (give or take 0.4 m): peaks of the middle slopes 15.9 m,
their feet 12.0, the slot 13.2, peaks of the side skylights 12.0, their feet 9.1, canopy 5.3, plinth 1.8. The bays are
6 m wide, the middle one 18 m.
Estimated: everything behind the front (link roofs, two rear rooms and the long north-west wing), seen only from above:
7.5 to 8 m from the length of their shadows, the two small end blocks 5 m; the depth of the entrance steps.
Blast damage of 2 July 2025 broke windows and doors (hmarochos.kiev.ua, 3 July 2025); the building stands.
along = north-east with the front, out = south-east to the garden, from the pin of the drawing."""


def draw(h):
    s = h.site(36, 50.294507, 28.88661)
    F, p = 16, []

    def flat(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def slope(a0, a1, o0, o1, low, high, falls):
        q = h.part(s.box(a0, a1, o0, o1), 0, high, round(high - low, 1), 'skillion')
        q[5] = falls
        p.append(q)

    # side skylights: a slope and a short level foot at its lower end
    for a in (-39, -33, -27):
        slope(a, a + 4.6, 7.6, F, 9.1, 12.0, 36)
        flat(a + 4.6, a + 6, 7.6, F, 9.1)
    for a in (-3, 3, 9):
        b = 14.7 if a == 9 else a + 6
        slope(a + 1.4, b, 8, F, 9.1, 12.0, 216)
        flat(a, a + 1.4, 8, F, 9.1)
    # the middle: two slopes with the glazed slot between
    slope(-19.2, -14.4, -0.5, F, 12.0, 15.9, 216)
    flat(-21, -19.2, -0.5, F, 12.0)
    slope(-9.6, -4.8, -0.5, F, 12.0, 15.9, 36)
    flat(-4.8, -3, -0.5, F, 12.0)
    flat(-14.4, -9.6, -0.5, F - 0.4, 13.2)
    # behind the front
    flat(-41.5, -21, 0.6, 7.6, 8)
    flat(-3, 19.2, 1, 8, 8)
    flat(-41.5, -27, -10.2, 0.6, 7.5)
    flat(-16.9, -3.4, -9.6, -0.5, 7.5)
    flat(5.7, 19.5, -43, 1, 7.5)
    flat(-43.2, -41.5, 0.7, 7.6, 5)
    flat(14.7, 20.4, 8, 9.9, 5)
    flat(19.2, 20.4, 2.1, 8, 5)
    # entrance: canopy, landing, steps
    flat(-16, -7.9, F, 19.2, 5.3, 4.2)
    flat(-17, -8, F, 18.6, 1.7)
    for i in range(4):
        flat(-17, -9.5, 18.6 + i * 0.7, 19.3 + i * 0.7, round(1.36 - i * 0.34, 2))
    o = s.ring([(-41.5, -10.3), (-41.5, 0.7), (-43.2, 0.7), (-43.2, 7.6), (-39, 7.6), (-39, F), (14.7, F), (14.7, 9.9),
                (20.4, 9.9), (20.4, 2.1), (19.3, 2.1), (19.5, -43), (5.7, -43), (5.7, 1), (-3.4, 1), (-3.4, -9.6),
                (-16.9, -9.6), (-16.9, 0.6), (-27, 0.6), (-27, -10.2)])
    return {'o': [o], 'p': p, 'v': 306, 'g': [
        '....#.#....',
        '...##.##...',
        '#.###.###.#',
        '###########',
        '###########',
        '####...####',
        '#.##...##.#',
        '####...####']}
