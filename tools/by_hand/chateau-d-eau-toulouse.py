"""Le Chateau d'Eau, place Laganne, Toulouse: the brick water tower at the west end of the Pont-Neuf, a photography gallery
founded in 1974 by Jean Dieuzaide. A tall round tower, slightly narrower at the top, with a parapet and a small domed
lantern, stands on a wide round drum; a footbridge on one arch leaves the drum on the east; a small gabled brick
pavilion stands by the gate court on the south.

Sources: photographs by the city (metropole.toulouse.fr), visit-occitanie, La Depeche, travel pages (from the street, from
the entrance, from the gate court, the bridge); OpenStreetMap; IGN aerial photograph and LiDAR HD. Measured: drum 9.6 m
in radius, terrace at 5.9 m, tower 4.5 m in radius with its parapet at 21.2 m, dome top at 26.4 m, bridge deck at
4.6 m. Estimated: taper of the tower, lantern drum, the arch, the bridge's far end (trees hide it), the entrance steps
and the pavilion's heights. The lightning rod, brackets, fences and the shallow piers of the tower are left out.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres.
"""


def draw(h):
    s = h.site(0)
    P = h.part
    a, o = 0.45, 0.2
    p = [
        P(s.circle(0.35, 0.5, 9.6), 0, 5.9),
        P(s.arc(0.35, 0.5, 9.15, 9.75, 0, 360, 48), 5.3, 6.5),
        P(s.circle(a, o, 4.75), 5.9, 11.0),
        P(s.circle(a, o, 4.6), 11.0, 16.0),
        P(s.circle(a, o, 4.45), 16.0, 20.1),
        P(s.arc(a, o, 4.25, 4.7, 0, 360, 36), 19.6, 21.2),
        P(s.circle(a, o + 0.3, 2.3, 24), 20.1, 23.6),
        P(s.circle(a, o + 0.3, 2.55, 24), 23.6, 26.4, 2.6, 'dome'),
        # footbridge on its arch, with parapets
        P(s.box(-5.6, -1.6, 8.6, 9.6), 0, 4.6),
        P(s.box(-5.6, -1.6, 16.2, 17.4), 0, 4.6),
        P(s.box(-5.6, -1.6, 9.6, 10.8), 2.4, 4.6),
        P(s.box(-5.6, -1.6, 10.8, 15.0), 3.7, 4.6),
        P(s.box(-5.6, -1.6, 15.0, 16.2), 2.4, 4.6),
        P(s.box(-5.6, -5.3, 9.2, 17.4), 4.6, 5.5),
        P(s.box(-1.9, -1.6, 9.8, 17.4), 4.6, 5.5),
        # gate pavilion
        P(s.ring([(-15.9, -4.0), (-11.0, -2.4), (-13.8, 6.0), (-18.7, 4.4)]), 0, 6.0, 1.4, 'gabled'),
    ]
    # entrance steps on the north-west
    u, w = 0.75, 0.66
    for i in range(4):
        r0, r1, t = 9.2, 10.3 + 0.7 * i, 1.8 - 0.45 * i
        q = [(0.35 + u * r - w * k, 0.5 - w * r - u * k) for r, k in ((r0, -1.6), (r1, -1.6), (r1, 1.6), (r0, 1.6))]
        p.append(P(s.ring(q), 0, t))
    return {
        'o': [s.circle(0.35, 0.5, 9.6), s.ring([(-15.9, -4.0), (-11.0, -2.4), (-13.8, 6.0), (-18.7, 4.4)])],
        'p': p,
        'v': 140,
        'g': [
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '...##.##...',
            '...#####...',
            '...##.##...',
            '...#####...',
            '###########',
            '#####.#####',
            '#####.#####',
        ],
    }
