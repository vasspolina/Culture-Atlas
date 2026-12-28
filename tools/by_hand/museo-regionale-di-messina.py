"""Museo Regionale di Messina (MuMe), Viale della Liberta 465, Messina: three square blocks clad in terracotta-coloured panels, stepping forward one
after the other and joined by glazed links with pitched roofs, and three many-sided concrete halls at the north-east end.

Measured: Sicily's open 1:10,000 map (building outline and roof levels: blocks 10.4 to 10.8, halls 11.6 to 12.7 m) and 20 cm aerial of 2019
(links, halls, skylights every 6 m); its terrain model puts the terrace at the museum door 8.4 m above the sea, from which heights here count.
Photographs: the front from the south, the west and the entrance (messinaora.it, frammentirivista.it, museo.messina.it) and a view from the air
(architecna.it). OpenStreetMap's outlines lie about 3.5 m south-west of the state map and were not used.
Estimated: the height of the pointed skylights over the glass slots (1.6 m), the links' ridges, the entrance canopy. The terrace in front of the first
block lies 1.5 to 2 m lower, so that block is really taller than drawn. Left out: the skylights in the middle of the roofs, the sculpture garden, the
old Mellinghoff silk mill on the same grounds to the south-west, the museum's seat before the new building opened in 2017 (museo.messina.it/la-storia).

Frame: h.site(45, 38.217346, 15.565041): `along` runs north-east, `out` south-east; the front faces `+out`.
"""


def draw(h):
    s = h.site(45, 38.217346, 15.565041)
    r = lambda pts, *a: h.part(s.ring(pts), *a)
    b = lambda a0, a1, o0, o1, *a: h.part(s.box(a0, a1, o0, o1), *a)

    def fall(q, to):
        q[5] = to
        return q
    T = 10.7
    P = [
        b(-65.4, -41.5, -39.7, -16.2, 0, T),
        b(-35.7, -11.9, -33.1, -9.5, 0, T),
        r([(-6.7, -33), (18.2, -33), (18.2, -2.4), (-6.9, -3.5)], 0, T),
        fall(b(-41.5, -35.7, -34, -16.4, 0, 10.9, 2.4, 'gabled'), 45),                     # glazed links
        fall(b(-11.9, -6.7, -27.2, -9.7, 0, 10.9, 2.4, 'gabled'), 45),
        r([(-6.3, -33), (-6.3, -35.2), (-.7, -40.8), (13.1, -45), (11.5, -33)], 0, 12.4),  # the three halls
        r([(14.8, -33), (18.5, -47.1), (33.1, -40.9), (36.4, -32.8), (33.3, -21.2), (20.4, -20.5), (20.4, -33)], 0, 12.7),
        r([(20.4, -15), (36.5, -15.3), (36.3, -12.3), (42.2, -11.9), (41.6, -.6), (38.3, -1.4), (35.6, 2.8), (29.7, 2.8), (23.9, -3.3), (23.7, -9.8), (20.4, -9.8)], 0, 11.8),
        b(18.2, 20.4, -33, -9.8, 0, 10),
        b(20.4, 24.2, -20.5, -15, 0, 10),
        fall(b(-12.3, -6.9, -9.5, -2.6, 3.5, 5, 1.5, 'skillion'), 225),                    # entrance canopy and its posts
        b(-12.3, -12, -2.9, -2.6, 0, 3.5), b(-7.2, -6.9, -2.9, -2.6, 0, 3.5),
    ]
    # Pointed skylights: glass that rises above the wall and slopes back to the roof, over each glazed slot.
    w = 1.7
    front = [(a, -16.2) for a in (-63.3, -57.3, -51.3, -45.3)] + [(a, -9.5) for a in (-33.2, -27.2, -21.2, -15.2)] + [(a, -2.8) for a in (-3.1, 2.9, 8.9, 14.8)]
    P += [fall(b(a - w / 2, a + w / 2, o - 2.4, o, T, T + 1.6, 1.6, 'skillion'), 315) for a, o in front]
    back = [(a, -39.7) for a in (-63.3, -57.3, -51.3, -45.3)] + [(a, -33.1) for a in (-33.2, -27.2, -21.2, -15.2)]
    P += [fall(b(a - w / 2, a + w / 2, o, o + 2.4, T, T + 1.6, 1.6, 'skillion'), 135) for a, o in back]
    west = [(-65.4, o) for o in (-36.9, -30.9, -24.9, -18.9)] + [(-35.7, -12.7), (-6.8, -6.5)]
    P += [fall(b(a, a + 2.4, o - w / 2, o + w / 2, T, T + 1.6, 1.6, 'skillion'), 45) for a, o in west]
    return {
        'o': [s.ring([(-65.4, -39.7), (-41.5, -39.7), (-41.5, -34), (-35.7, -34), (-35.7, -33.1), (-11.9, -33.1), (-11.9, -27.2), (-6.7, -27.2), (-6.3, -35.2), (-.7, -40.8), (13.1, -45),
                      (11.5, -33), (14.8, -33), (18.5, -47.1), (33.1, -40.9), (36.4, -32.8), (33.3, -21.2), (24.2, -20.5), (24.2, -15), (36.5, -15.3), (36.3, -12.3), (42.2, -11.9),
                      (41.6, -.6), (38.3, -1.4), (35.6, 2.8), (29.7, 2.8), (23.9, -3.3), (23.7, -9.8), (18.2, -9.8), (18.2, -2.4), (-6.9, -3.5), (-6.9, -9.5), (-35.7, -9.5),
                      (-35.7, -16.2), (-65.4, -16.2)])],
        'p': P,
        'v': 345,
        'g': ['#..#...#..#',
              '##.##..##.#',
              '##.##..##.#',
              '##.##..##.#',
              '##.##.###.#',
              '##.##.###.#',
              '##.##.###.#',
              '#####.#####'],
    }
