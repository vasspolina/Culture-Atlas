"""The Albany, Douglas Way, Deptford, London: a low brick arts centre of about 1981 (the site board in an old photograph gives
that year for the opening) that fills the length of the street, with a round theatre inside.

One storey of brick under a deep band of tiled roof that slopes in from every street side and hides a flat roof behind. At
the east end a broad pyramid roof stands over the theatre; at the back a garden court is cut into the plan, one side of it
at a slant. The entrance has a flat canopy on the street, under a narrow break in the roof.

Sources: photographs of the Douglas Way front, the south-east corner and the entrance (the Albany's own site, press, stock,
Geograph), Esri aerial, OpenStreetMap's outline, Environment Agency 1 m lidar. Measured: the outline; the roof levels above
the pavement (ridge 8 m, flat roof 5.5, pyramid 11.3). The lidar lies about 2.5 m west of the map here; the roofs are set to
the map. Estimated: the overhang of the eaves, the canopy's thickness. Left out: roof windows, eaves brackets, banners.

Frame: h.site(90): `along` is east, `out` south towards Douglas Way, in metres from the point given.
"""


def draw(h):
    s = h.site(90, 51.4777, -0.0276)
    P, b, r = h.part, s.box, s.ring

    def slope(pts, base, eave, top, faces):               # a roof that falls towards the bearing given
        q = P(r(pts), base, top, round(top - eave, 2), 'skillion')
        q[5] = faces
        return q

    o = [(-44.8, -28), (-28.7, -28), (-28.7, -15.6), (-26, -11.5), (-10.7, -11.8), (.4, -21.5), (.4, -28), (42.7, -28), (42.7, 5.9), (-44.8, 5.9)]
    p = [
        # brick walls, set in under the eaves
        P(r([(-43.9, -27.1), (-30.6, -27.1), (-30.6, -9), (-9.4, -9.3), (1.9, -19.2), (1.3, -27.1), (41.8, -27.1), (41.8, 5), (-43.9, 5)]), 0, 3.6),
        P(r([(-30.6, -27.1), (-29.4, -27.1), (-29.4, -15), (-26.4, -10.8), (-10.4, -11.1), (.9, -21), (1.9, -19), (-9, -8), (-30.6, -8)]), 0, 2.4),   # lower round the court
        # flat roofs behind the slopes
        P(b(-40.2, -34.5, -23.2, .8), 3.6, 5.5), P(b(-34.5, 5.5, -3.2, .8), 3.6, 5.5), P(b(5.5, 38, -23.3, .8), 3.6, 5.5),
        P(r([(5.5, -16), (5.5, -3.2), (-2.8, -3.2), (-6.2, -7)]), 3.6, 5.5),
        # street front, broken over the entrance; west and east ends
        slope([(-44.8, 5.9), (9.2, 5.9), (9.2, .8), (-39.8, .8)], 3.4, 3.7, 8, 180),
        slope([(10.8, 5.9), (42.7, 5.9), (37.7, .8), (10.8, .8)], 3.4, 3.7, 8, 180),
        slope([(9.2, 5.9), (10.8, 5.9), (10.8, 2), (9.2, 2)], 3.4, 3.7, 7, 180),
        slope([(-44.8, -28), (-44.8, 5.9), (-39.8, .8), (-39.8, -23.2)], 3.4, 3.7, 8, 270),
        slope([(42.7, 5.9), (42.7, -28), (38, -23.2), (38, .8)], 3.4, 3.7, 7.6, 90),
        # north ends and the slopes round the court
        slope([(-44.8, -28), (-28.7, -28), (-34.5, -23.2), (-39.8, -23.2)], 3.4, 3.7, 7, 0),
        slope([(-28.7, -28), (-28.7, -10), (-34.5, -3.2), (-34.5, -23.2)], 2.2, 2.4, 6.8, 90),
        slope([(-28.7, -11.5), (-10.7, -11.8), (-6.2, -3.2), (-34.5, -3.2)], 2.2, 2.6, 6.5, 0),
        slope([(-10.7, -11.8), (.4, -21.5), (5.5, -16), (-6.2, -5.6)], 2.4, 2.8, 6.4, 319),
        slope([(.4, -28), (42.7, -28), (38, -23.2), (5.2, -23.2)], 3.4, 3.7, 7.4, 0),
        slope([(.4, -28), (.4, -21.5), (5.2, -16.3), (5.2, -23.2)], 3.4, 3.7, 7.4, 270),
        # the theatre, a plant room on the flat roof
        P(b(15.4, 36, -20.6, -2.4), 5.5, 11.3, 5.8, 'pyramidal'), P(b(6.3, 11.3, -18.3, -13.3), 5.5, 7.1),
        # the canopy
        P(b(5.7, 12.4, 5, 9), 2.9, 3.3), P(b(6.6, 6.8, 8.1, 8.3), 0, 2.9), P(b(11.3, 11.5, 8.1, 8.3), 0, 2.9)]
    return {'o': [r(o[:8] + [(42.7, 5.9), (12.4, 5.9), (12.4, 9), (5.7, 9), (5.7, 5.9), (-44.8, 5.9)])], 'p': p, 'v': 325, 'g': [
        '.......#...',
        '......###..',
        '.....#####.',
        '.#########.',
        '###########',
        '###########',
        '#.#.....#.#',
        '#.#.#.#.#.#',
        '###########']}
