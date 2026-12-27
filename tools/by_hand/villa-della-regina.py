"""Villa della Regina, on the hill across the Po from the centre of Turin.

A tall central block, balustraded over the city front, two long two-storey wings with dormers, and a three-storey pavilion
at each end; a double curved stair climbs from the forecourt to the hall. Designed by Ascanio Vitozzi about 1615; the
state catalogue of cultural heritage gives Juvarra the rebuilding of the central block, 1729. The garden theatre and the pavilions behind stand
apart and are left out.

Plan: OpenStreetMap's outline, whose length and steps agree with the Touring Club's plan at 1:850 (Wikimedia Commons, 2009);
the stair is taken from that plan. Roof layout from Esri's aerial photograph. Seen in photographs (Wikimedia Commons, Flickr):
the city front square on and from the west, and the garden front from above.
Every height is an estimate, scaled from the front photographs by the outline's 10.6 m central block, and checked on the
garden front by its 62.7 m. They are above the forecourt; the garden side lies about three metres higher.

`along` runs north-east with the fronts, `out` south-east toward the garden; the city front faces the other way.
"""


def draw(h):
    s = h.site(39.8, 45.058064, 7.708326)
    part, box = h.part, s.box
    NE, SE = 39.8, 129.8

    def roof(ring, base, top, rise, shape, falls=None):
        q = part(ring, base, top, rise, shape)
        q[5] = falls
        return q

    p = []
    for d in (-1, 1):
        def b(a0, a1, o0, o1):
            return box(min(d * a0, d * a1), max(d * a0, d * a1), o0, o1)
        end, far = (28.2, 32) if d < 0 else (27.2, 30.7)
        # A wing, its roof with the ridge along it, two pedimented dormers to the city and two small ones to the garden.
        p.append(part(b(5.3, 21.3, -7.1, 8.6), 0, 14.6))
        p.append(roof(b(5.3, 21.3, -7.6, 9.1), 14.6, 18.2, 3.6, 'gabled', SE))
        for a in (8.5, 16.6):
            p.append(roof(b(a - 1.2, a + 1.2, -7.4, -2.5), 14.6, 17.7, .9, 'gabled', NE))
        for a in (10.2, 18.8):
            p.append(roof(b(a - .8, a + .8, 4, 7.6), 14.8, 17.2, .6, 'gabled', NE))
        # The end pavilion, and the bay beside it on the garden side.
        p.append(part(b(21.3, end, -9.8, 8.7), 0, 17.6))
        p.append(part(b(end, far, 1.4, 8.7), 0, 17.6))
        p.append(roof(b(20.7, end + .6, -10.4, 9.3), 17.6, 20, 2.3, 'hipped'))
        p.append(roof(b(20.7, far + .6, .8, 9.3), 17.6, 20, 2.3, 'hipped'))
        # The stair: from the landing in front, round and up to the hall floor.
        n = 7
        for i in range(n):
            t0, t1 = -90 + 180 * i / n, -90 + 180 * (i + 1) / n
            if d < 0:
                t0, t1 = 180 - t1, 180 - t0
            p.append(part(s.arc(5 * d, -14.8, 4.1, 7.6, t0, t1, 4), 0, round(1.2 + 2.3 * (i + 1) / n, 2)))
    # The landing and the front steps.
    p.append(part(box(-5, 5, -22.4, -18.9), 0, 1.2))
    for i in range(3):
        p.append(part(box(-7.8 + .8 * i, 7.8 - .8 * i, -25.9 + .9 * i, -22.2), .3 * i, .3 * (i + 1)))
    # The central block: basement, walls, two cornices, the attic, the balustrade with statues, the roof behind it.
    p.append(part(box(-5.6, 5.6, -11.2, 8.6), 0, 3.5))
    p.append(part(box(-5.3, 5.3, -11, 8.8), 3.5, 19.2))
    p.append(part(box(-5.6, 5.6, -11.3, -6), 9.8, 10.2))
    p.append(part(box(-5.7, 5.7, -11.4, -6), 16, 16.5))
    p.append(part(box(-5.9, 5.9, -11.5, 9.4), 19.2, 19.6))
    for a0, a1, o0, o1 in ((-5.4, 5.4, -11.1, -10.8), (-5.4, -5.1, -10.8, -7.4), (5.1, 5.4, -10.8, -7.4)):
        p.append(part(box(a0, a1, o0, o1), 19.6, 20.8))
    for a in (-5.2, -1.75, 1.75, 5.2):
        p.append(part(box(a - .25, a + .25, -11.2, -10.7), 19.6, 22.3))
    p.append(roof(box(-6, 6, -7.4, 9.5), 19.6, 23, 3.4, 'hipped'))

    outline = s.ring([(-32, 8.7), (30.7, 8.7), (30.7, 1.4), (27.2, 1.4), (27.2, -9.8), (21.3, -9.8), (21.3, -7.1), (5.6, -7.1),
                      (9.5, -8.7), (12, -11.8), (12.6, -14.8), (12, -17.8), (9.5, -20.9), (7.8, -22.2), (7.8, -25.9), (-7.8, -25.9),
                      (-7.8, -22.2), (-9.5, -20.9), (-12, -17.8), (-12.6, -14.8), (-12, -11.8), (-9.5, -8.7), (-5.6, -7.1),
                      (-21.3, -7.1), (-21.3, -9.8), (-28.2, -9.8), (-28.2, 1.4), (-32, 1.4)])
    # Its mark: the tall middle with its statues, the wings, the end pavilions, the curved stair.
    mark = ['...#.#.#...',
            '...#####...',
            '...#.#.#...',
            '##.#####.##',
            '####.#.####',
            '#.#######.#',
            '####.#.####',
            '#.##.#.##.#',
            '###########',
            '..##...##..',
            '.#########.']
    # From the city side, looking south-east.
    return {'o': [outline], 'p': p, 'v': 116, 'g': mark}
