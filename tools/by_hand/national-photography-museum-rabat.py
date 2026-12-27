"""National Photography Museum, Rabat, in Fort Rottembourg (Borj el Kebir, later Fort Hervé), built 1888 to 1894 with the
German engineer Walter Rottembourg (guides and TelQuel): a sunken concrete mass that slopes down on the sea side and at
both ends, with a stone front of six battlemented turrets hidden behind it in a narrow court.

The foot of the slopes is OpenStreetMap's outline; the top edge, the rampart round it, the court, the two round steel
gun hoods and the middle block are read from an aerial photograph (Esri World Imagery), moved 0.7 m to lie on it. The
curved arms of the gate are OpenStreetMap's. No height is published: the front (string course 6.1 m, battlements 8.7 m,
turrets 11.5 m) is scaled from a square-on photograph to its 28.5 m length; the slopes' top (11.8 m), the rampart
(3.4 m) and the gate are estimated from other photographs (Flickr, visitrabat.com). Heights are from the floor of the
court. The covered way and gun platform out on the rocks are left out. The seaward slope was seen only from above.
`along` runs north-east with the shore road (42 degrees), `out` runs south-east to the road.
"""


def draw(h):
    s = h.site(42, 34.02505, -6.85102)
    part = h.part
    d = -0.7

    def ring(pts):
        return s.ring([(a, o + d) for a, o in pts])

    def box(a0, a1, o0, o1):
        return ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def mapped(pts):
        """Corners in metres east and north of the record's pin, as OpenStreetMap maps the gate."""
        k = 111320 * 0.82878
        return [[round(-6.85093 + e / k, 6), round(34.02513 + n / 110900, 6)] for e, n in pts + pts[:1]]

    foot = [(-24.5, 21.3), (-24.5, -3), (-22.6, -7.6), (-17, -10.6), (12, -10.6), (17, -8.4), (19.4, -3.5), (19.4, 21.3)]
    top = [(-17, 21.3), (-17, 6.4), (-16.4, 4.4), (-14.6, 3.4), (8.6, 3.4), (10, 4.3), (10.4, 6), (10.4, 21.3)]
    p = []
    # The sloping mass, in steps; above the terrace it is cut back behind the middle of the front.
    n = 10
    for i in range(n):
        t = (i + 0.5) / n
        r = [(a + (b - a) * t, c + (e - c) * t) for (a, c), (b, e) in zip(foot, top)]
        if 11.8 * (i + 0.5) / n > 7.4:
            r += [(3.6, 21.3), (3.6, 17.6), (-13.4, 17.6), (-13.4, 21.3)]
        p.append(part(ring(r), round(11.8 * i / n, 2), round(11.8 * (i + 1) / n, 2)))
    # On the roof: the round-ended middle block, the two steel gun hoods, the loophole high in the north-east slope.
    p += [
        part(ring([(-7.6, 17.6), (-7.6, 11), (-6.8, 9.6), (-5, 9), (-3.2, 9.6), (-2.4, 11), (-2.4, 17.6)]), 11.8, 12.6),
        part(s.circle(-13.4, 13.6 + d, 3.5, 20), 11.8, 13.2, 1.4, 'dome'),
        part(s.circle(3.6, 13.8 + d, 3.5, 20), 11.8, 13.2, 1.4, 'dome'),
        part(box(10, 13.4, 4.4, 9), 6.5, 10.4),
    ]
    # The stone front: string course, battlements, six turrets.
    p.append(part(box(-20, 10.4, 21.3, 21.8), 0, 7.6))
    p.append(part(box(-20, 10.4, 21.3, 22.05), 6, 6.3))
    turrets = [-19, -13.4, -7.6, -1.9, 4, 9.5]
    for a, b in zip(turrets, turrets[1:]):
        for k in range(3):
            c = a + 1.1 + (b - a - 2.2) * (k + 0.5) / 3
            p.append(part(box(c - 0.45, c + 0.45, 21.3, 21.8), 7.6, 8.7))
    for a in turrets:
        p += [
            part(box(a - 0.85, a + 0.85, 20.6, 22.2), 0, 9.8),
            part(box(a - 1.25, a + 1.25, 20.2, 22.6), 9.8, 10.8),
            part(box(a - 1.25, a - 0.45, 20.2, 22.6), 10.8, 11.5),
            part(box(a + 0.45, a + 1.25, 20.2, 22.6), 10.8, 11.5),
        ]
    # The rampart round the mass and the court, with its rounded sea corners and the stair bay facing the door.
    r = 3.4
    p += [
        part(box(19.6, 27.2, -4.5, 27.5), 0, r),
        part(ring([(19.6, -4.5), (17.2, -8.7), (12, -11), (12, -16.2), (17.5, -15.6), (22.5, -12.6), (26, -8.6), (27.2, -4.5)]), 0, r),
        part(box(-19, 12, -14.6, -11), 0, r),
        part(ring([(-19, -14.6), (-19, -11), (-22.9, -8.1), (-24.8, -3.5), (-28.2, -3.5), (-27.4, -8), (-24.6, -12)]), 0, r),
        part(box(-28.2, -24.8, -3.5, 27.5), 0, r),
        part(box(-24.8, 19.6, 26.6, 27.5), 0, r),
        part(ring([(-4.5, 27.5), (2.5, 27.5), (1, 29.3), (-3, 29.3)]), 0, r),
    ]
    # The gate on the land side: a vaulted porch between two curved arms that fall away from it.
    p += [
        part(mapped([(26.3, -8.6), (31.5, -12.8), (33.8, -10.4), (30.2, -3.8), (28.7, 0.7), (24.2, -3.7)]), 0, 4.4),
        part(mapped([(28.2, -9.4), (30.6, -11.2), (32.2, -9.6), (28.4, -2.6), (26.2, -4.8)]), 4.4, 5.3),
        part(mapped([(28.7, 0.7), (30.5, -2.4), (30.2, -3.8), (32.2, -2.7), (32.7, -1.4)]), 0, 3.4),
        part(mapped([(32.2, -2.7), (34.2, -2.0), (36.3, -1.8), (35.2, -0.8), (32.7, -1.4)]), 0, 2.2),
        part(mapped([(36.3, -1.8), (38.5, -2.0), (40.5, -2.7), (40.2, -1.1), (37.7, -0.7), (35.2, -0.8)]), 0, 1),
        part(mapped([(31.5, -12.8), (34, -13), (35.4, -10.2), (33.8, -10.4)]), 0, 3.4),
        part(mapped([(34, -13), (36.5, -13.2), (37, -10.3), (35.4, -10.2)]), 0, 2.2),
        part(mapped([(36.5, -13.2), (39.3, -13.4), (38.2, -10), (37, -10.3)]), 0, 1),
    ]
    outline = ring([(-28.2, 27.5), (-28.2, -3.5), (-27.4, -8), (-24.6, -12), (-19, -14.6), (12, -16.2), (17.5, -15.6),
                    (22.5, -12.6), (26, -8.6), (27.2, -4.5), (27.2, 27.5)])
    # The battlemented front with its keyhole door, between the ends of the slopes.
    mark = ['#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 295, 'g': mark}
