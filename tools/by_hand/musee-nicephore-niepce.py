"""Musee Nicephore Niepce, Chalon-sur-Saone: the former Hotel des Messageries, a long three-storey range on the
Saone quay with a small pediment over its carriage gate, and two lower wings running back round a planted court.

Sources: photographs of the quay front from both ends and head on (communes.com, artabsolument.com, mapstr.com,
achalon.com, journals.openedition.org); OpenStreetMap's outline; IGN's aerial photograph and LiDAR HD surface.
Measured, to about half a metre: the outline and the roofs. Estimated from photographs: the pediment (12.3 m). No
photograph of the court side was found, so the wings follow the LiDAR and the aerial photograph. The gate passage is
not opened, and the tall house that closes the court to the north is another building.

Frame: h.site(58.6, 46.78014, 4.85589): `along` runs north-east with the quay, `out` towards the river, in metres.
"""


def draw(h):
    s = h.site(58.6, 46.78014, 4.85589)
    P = h.part
    r = s.ring

    def slope(pts, base, top, roof, down):
        q = P(r(pts), base, top, roof, 'skillion')
        q[5] = down
        return q
    pediment = P(s.box(-6.2, 1.0, -0.8, 3.7), 0, 12.3, 2.0, 'gabled')
    pediment[6] = 1
    p = [
        # quay range and its pediment
        P(s.box(-27.2, 22.0, -5.2, 3.3), 0, 14.3, 3.7, 'hipped'),
        pediment,
        # west wing: deeper end by the quay, long part behind
        P(s.box(-27.2, -15.6, -10.2, 3.2), 0, 14.2, 3.6, 'hipped'),
        P(r([(-26.6, -39.0), (-18.8, -38.8), (-18.8, -30.6), (-15.4, -30.6), (-15.4, -10.0), (-26.6, -10.0)]), 0, 8.3),
        slope([(-26.6, -39.0), (-20.6, -39.0), (-20.6, -8.0), (-26.6, -8.0)], 8.3, 13.7, 5.3, 238.6),
        slope([(-20.6, -30.6), (-15.4, -30.6), (-15.4, -8.0), (-20.6, -8.0)], 8.3, 13.7, 5.3, 58.6),
        slope([(-20.6, -38.9), (-18.8, -38.9), (-18.8, -30.6), (-20.6, -30.6)], 8.3, 13.7, 2.0, 58.6),
        # low link on the west side
        P(r([(-32.4, -13.1), (-26.6, -13.1), (-26.6, -6.2), (-32.4, -7.0)]), 0, 5.8),
        # east wing, its ridge off centre
        slope([(12.0, -34.6), (18.0, -35.0), (18.0, -3.0), (12.0, -3.0)], 0, 13.9, 5.6, 238.6),
        slope([(18.0, -35.0), (22.0, -35.2), (22.0, -3.0), (18.0, -3.0)], 0, 13.9, 4.2, 58.6),
    ]
    out = [(-27.2, 3.3), (-6.2, 3.3), (-6.2, 3.7), (1.0, 3.7), (1.0, 3.3), (22.0, 3.3), (22.0, -35.2), (12.0, -34.6), (12.0, -5.2), (-15.4, -5.2),
           (-15.4, -30.6), (-18.8, -30.6), (-18.8, -38.8), (-26.6, -39.0), (-26.6, -13.1), (-32.4, -13.1), (-32.4, -7.0), (-27.2, -6.2)]
    return {
        'o': [r(out)],
        'p': p,
        'v': 345,
        'g': [
            '.....#.....',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '####...####',
            '#.#.###.#.#',
            '####...####',
            '#.##...##.#',
            '####...####',
        ],
    }
