"""Musee Sainte-Croix, Poitiers: a concrete museum folded round a paved court, joined to an old stone range with a
hipped slate roof beside the baptistery of Saint-Jean.

The concrete wings carry a deep blank band over a recessed ground floor; two tall concrete slabs mark the corner of
the court. West stands a gallery with ridged roof lights, south a long wing whose roof falls to the street.

Sources: photographs of the court, the entrance and the old range (tourisme-vienne.com, lanouvellerepublique.fr,
musee-saintecroix.fr, poitiers.fr); OpenStreetMap's outline; IGN's aerial photograph and LiDAR HD surface. Measured,
to about half a metre: the outline and the roofs. Estimated from photographs: the slabs (10.3 m; the LiDAR misses
them), the height of the recessed ground floor (2.7 m) and the west court wall south of the tree that hides it.

Frame: h.site(90, 46.57909689, 0.34763935): `along` is east, `out` is south, in metres.
"""


def draw(h):
    s = h.site(90, 46.57909689, 0.34763935)
    P = h.part
    r = s.ring

    def slope(pts, base, top, roof, down):
        q = P(r(pts), base, top, roof, 'skillion')
        q[5] = down
        return q
    p = [
        # old stone range and its return
        P(r([(23.9, -49.4), (56.3, -28.8), (50.9, -20.5), (18.6, -41.0)]), 0, 13.0, 5.2, 'hipped'),
        P(r([(48.8, -24.4), (57.6, -19.0), (51.0, -8.8), (42.4, -14.0)]), 0, 13.5, 5.5, 'hipped'),
        # low concrete edge of the lawn
        P(r([(14.7, -30.0), (16.2, -32.4), (41.8, -14.6), (40.3, -12.0)]), 0, 1.1),
        # flat-roofed entrance link
        P(r([(41.3, -9.6), (46.2, -6.4), (45.2, 1.6), (41.4, 5.4), (35.6, -0.6)]), 0, 3.0),
        P(r([(41.0, -11.4), (47.2, -7.2), (46.0, 2.2), (41.3, 7.0), (34.2, -0.6)]), 3.0, 4.5),
        # east wing: recessed ground floor, blank band, roof
        P(r([(19.6, -5.0), (40.0, 7.8), (42.5, 11.0), (20.4, 12.6)]), 0, 2.7),
        P(r([(17.8, -7.3), (41.3, 7.3), (44.0, 13.0), (42.5, 14.0), (22.0, 22.6), (19.3, 12.2)]), 2.7, 7.6),
        slope([(23.4, -2.2), (23.4, 12.0), (32.0, 8.4)], 7.6, 9.3, 1.6, 270),
        slope([(23.4, -2.2), (39.6, 7.8), (37.0, 6.3), (32.0, 8.4)], 7.6, 9.3, 1.6, 32),
        # the two slabs at the corner of the court
        P(r([(18.2, -8.2), (20.4, -6.8), (19.9, -6.0), (17.7, -7.4)]), 0, 10.3),
        P(r([(17.1, -6.4), (18.0, -6.6), (18.7, -4.2), (17.8, -4.0)]), 0, 9.7),
        # south wing along the street
        P(r([(-10.8, 27.6), (19.8, 13.4), (22.0, 22.6), (-8.0, 34.6)]), 0, 2.7),
        P(r([(-12.6, 26.0), (19.3, 12.2), (20.2, 14.6), (-11.6, 28.6)]), 2.7, 7.6),
        slope([(-11.6, 28.4), (37.0, 6.6), (42.5, 14.0), (-14.0, 36.8)], 2.7, 9.3, 2.4, 157),
        P(r([(-10.6, 34.4), (22.0, 21.0), (42.5, 13.4), (42.5, 14.0), (-14.0, 36.8)]), 0, 2.7),
        # block joining the south wing to the west gallery
        P(r([(-21.6, 20.6), (-12.6, 26.0), (-11.6, 28.4), (-14.0, 36.8), (-26.0, 29.3)]), 0, 8.0),
        # west gallery: low strip on the street, high roof with ridged lights
        P(r([(-29.2, -15.8), (-26.2, -15.0), (-31.6, 23.8), (-35.8, 22.8), (-32.0, 1.0)]), 0, 7.6),
        P(r([(-27.4, -9.0), (-15.0, -9.0), (-17.4, 7.2), (-25.2, 7.4), (-25.6, 13.4), (-20.8, 20.8), (-26.0, 29.3), (-32.6, 23.6), (-29.0, 0.0)]), 0, 10.0),
        slope([(-28.4, -15.6), (-15.6, -11.8), (-15.0, -9.0), (-27.4, -9.0)], 0, 9.0, 1.7, 0),
        # north-west block, high and low parts, and the strip along the street
        slope([(-15.4, -47.3), (2.0, -51.3), (11.3, -34.8), (9.3, -33.3), (1.3, -38.0), (-16.6, -40.7)], 0, 7.9, 2.9, 270),
        P(r([(-16.6, -40.7), (1.3, -38.0), (6.0, -35.2), (-0.8, -27.0), (-20.6, -29.6)]), 0, 3.8),
        P(r([(-20.6, -29.6), (-16.4, -29.0), (-20.2, -16.4), (-26.6, -16.6)]), 0, 3.0),
        # low annexe at the south-west corner, round a small open court
        P(r([(-35.8, 23.4), (-26.0, 29.3), (-29.0, 35.4), (-26.0, 37.8), (-29.4, 44.4), (-39.4, 38.4)]), 0, 4.3),
        P(r([(-26.0, 37.8), (-20.0, 35.2), (-19.4, 33.4), (-14.0, 36.8), (-14.6, 38.4), (-29.4, 44.4)]), 0, 4.3),
    ]
    for o in (-6.0, -0.6, 4.8):
        p.append(slope([(-22.6, o - 1.6), (-17.0, o - 1.3), (-17.4, o + 1.5), (-23.0, o + 1.5)], 10.0, 11.5, 1.4, 0))
    for o in (-6.4, -1.2, 4.0, 9.2, 14.4):
        a = -28.6 - max(0, o) * 0.16
        p.append(slope([(a, o - 1.6), (a + 4.0, o - 1.3), (a + 3.7, o + 1.5), (a - 0.3, o + 1.5)], 10.0, 11.2, 1.1, 0))
    out = [(-15.4, -47.3), (2.0, -51.3), (11.3, -34.8), (6.0, -35.2), (-0.8, -27.0), (-16.4, -29.0), (-20.2, -16.4), (-15.6, -11.8),
           (-17.4, 7.2), (-25.2, 7.4), (-25.6, 13.4), (-12.6, 26.0), (19.3, 12.2), (17.8, -7.3), (35.0, 1.6), (41.0, -11.4), (14.7, -30.0),
           (16.2, -32.4), (41.8, -14.6), (47.6, -22.6), (18.6, -41.0), (23.9, -49.4), (56.3, -28.8), (52.4, -22.2), (57.6, -19.0),
           (51.0, -8.8), (47.2, -7.2), (46.0, 2.2), (41.3, 7.3), (44.0, 13.0), (-29.4, 44.4), (-39.4, 38.4), (-35.8, 23.4), (-32.0, 1.0),
           (-26.6, -16.6), (-20.6, -29.6)]
    return {
        'o': [r(out)],
        'p': p,
        'v': 125,
        'g': [
            '.....#.....',
            '.....##....',
            '.....##....',
            '..#####....',
            '###########',
            '###########',
            '###########',
            '.#.#.##.#.#',
            '.#.#.##.#.#',
            '###########',
        ],
    }
