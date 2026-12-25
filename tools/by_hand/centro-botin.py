"""Centro Botín, Muelle de Albareda, Jardines de Pereda, Santander (Renzo Piano Building Workshop with Luis Vidal +
Architects, built 2012 to 2017, opened June 2017).

Two volumes stand on round pillars at the edge of the gardens, both reaching out over the bay. The west one holds the
two-storey galleries, the east one the auditorium and the teaching rooms. Each is closed and rounded on its outer side,
clad in ceramic discs, and cut off flat towards the gardens, the bay and the gap between them, where the fronts are
glass or metal. The underside of each climbs from the gap outwards and the roof falls a little the same way. In the gap
stand steel decks, stairs and two lift towers ("the pachinko"), with a walkway running out over the water.

Sources: the architects' plans, elevations and sections published by the Fondazione Renzo Piano (project sheet
centro-botin.pdf: ground floor, level 1, east, north and west elevations, transversal section), measured against their
scale bar and set on the ground by the roof corners in the PNOA aerial photograph (ign.es; the seven corners used agree
within 0.6 m, and OpenStreetMap's outline agrees with them). Published: 22 m overall, which is the lift towers; decks at
about 7 m. Measured on the elevations, about 0.3 m either way: the west volume from 3.5 m (gap side) and 6.2 m (outer
side) to 20.5 and 19.8 m; the east one from 3.5 and 6.2 m to 16.7 and 15.9 m; the lift towers 21.8 m; the roof terrace
of the east volume 17.6 m; the upper walkway 13.7 m.
Photographs (Wikimedia Commons: Centro-Botin.jpg from the gardens, Centro Botin seaside.jpg from the bay, Centro
Botín (36348739981).jpg from the east, Centro Botín, Santander.jpg from the west) show the same shapes.
Simplified: the sloping undersides and roofs are cut into strips and the rounded sides into steps. Left out: the stairs
in the gap and on the west side, the glass canopy between the volumes, and the glass roof over the galleries, which lies
flush.

The frame stands at the pin: `along` runs up the gap, from the bay to the gardens (bearing 352.1), `out` runs to the
right, east-north-east, in metres.
"""

# (along, out). The flat sides of each volume, then its rounded outer side, from one end to the other.
WEST_FLAT = [(-32.4, 8.4), (-21.5, 8.4), (-21.5, 14.1), (22.8, 14.1)]
WEST_ROUND = [(36.2, -5.0), (25.9, -9.0), (14.2, -12.9), (4.5, -14.9), (-4.0, -15.7), (-49.5, -15.8)]
EAST_FLAT = [(-4.4, 37.8), (2.5, 37.8), (2.5, 32.8), (33.9, 32.8)]
EAST_ROUND = [(46.0, 50.3), (34.8, 55.3), (28.0, 58.3), (20.5, 60.2), (12.4, 61.7)]
# On the ground under the west volume: the glazed hall with the café. Between the volumes: decks and walkways.
HALL = [(22.0, 4.6), (22.0, 13.5), (-1.1, 13.5), (-14.7, -1.7), (-1.1, -2.0)]
DECK = [(27.3, 17.9), (27.3, 20.1), (24.2, 20.1), (24.2, 32.8), (9.4, 32.8), (9.4, 29.1), (0.1, 29.1), (0.1, 26.7),
        (9.4, 26.7), (9.4, 20.1), (-30.0, 20.1), (-30.0, 17.9), (-21.0, 17.9), (-21.0, 14.1), (-14.9, 14.1),
        (-14.9, 17.9), (9.4, 17.9), (9.4, 14.1), (15.2, 14.1), (15.2, 17.9)]
UPPER = [(13.3, 14.1), (13.3, 20.1), (-24.2, 20.1), (-24.2, 14.1)]
PILLARS_THICK = [(15.2, 8.1), (7.9, 8.1), (3.1, 8.1), (-14.9, -4.4), (33.3, 38.7), (24.2, 38.7)]
PILLARS_THIN = [(21.2, -7.0), (9.2, -10.0), (-2.9, -11.5), (-14.9, -11.7), (-27.0, -11.7), (-2.9, 13.6), (-9.0, 7.7),
                (40.7, 49.3), (33.3, 52.5), (27.2, 54.6), (19.8, 38.7), (15.2, 38.7)]


def clip(pts, lo, hi):
    """The part of a polygon between two lines out = lo and out = hi."""
    for edge, sign in ((lo, 1), (hi, -1)):
        res = []
        for i, (a, o) in enumerate(pts):
            a0, o0 = pts[i - 1]
            if (o0 - edge) * sign >= 0:
                if (o - edge) * sign < 0:
                    res.append((a0 + (a - a0) * (edge - o0) / (o - o0), edge))
            elif (o - edge) * sign > 0:
                res.append((a0 + (a - a0) * (edge - o0) / (o - o0), edge))
            if (o - edge) * sign >= 0:
                res.append((a, o))
        pts = res
    return pts


def draw(h):
    s = h.site(352.1)
    P = h.part
    parts = []

    def volume(flat, curve, gap, side, top, fall):
        """gap: where the side facing the other volume stands; side: -1 when the volume lies to its left, 1 to its
        right. The underside climbs 2.7 m from 3.5 m and the roof falls by `fall` over the 30 m to the round side."""
        def outline(inset):
            c = [(a, o - side * inset) for a, o in curve]
            # the two ends of the round side slide along the flat fronts
            for i, near in ((0, flat[-1]), (-1, flat[0])):
                (a, o), (b, q) = curve[i], near
                f = inset / abs(q - o)
                c[i] = (a + (b - a) * f, o + (q - o) * f)
            return flat + c
        for d0, d1 in ((0, 7.5), (7.5, 15), (15, 22.5), (22.5, 31)):
            lo, hi = sorted((gap + side * d0, gap + side * d1))
            d = (d0 + d1) / 2
            under, roof = 3.5 + 2.7 * d / 28, top - fall * d / 28
            steps = [(0, 2.6, 2.0), (0.8, 1.2, 0.8), (2.4, 0, 0)] if d0 >= 7.5 else [(0, 0, 0)]
            for inset, up, down in steps:
                ring = clip(outline(inset), lo, hi)
                if len(ring) > 2:
                    parts.append(P(s.ring(ring), round(under + up, 1), round(roof - down, 1)))

    volume(WEST_FLAT, WEST_ROUND, 14.1, -1, 20.5, 0.7)
    volume(EAST_FLAT, EAST_ROUND, 32.8, 1, 16.7, 0.8)

    parts.append(P(s.ring(HALL), 0, 4.2))
    # the two lift towers, the west one wide and glazed, the east one narrow
    parts.append(P(s.box(13.4, 19.9, 14.1, 17.9), 0, 21.8))
    parts.append(P(s.box(24.0, 27.4, 29.3, 32.8), 0, 21.8))
    # the deck at 7 m with its walkways, the longest out over the water, and the upper walkway along the galleries
    parts.append(P(s.ring(DECK), 6.7, 7.0))
    parts.append(P(s.ring(UPPER), 13.4, 13.7))
    # the stair up to the deck from the gardens
    for i in range(6):
        parts.append(P(s.box(24.2 + i * 4.2, 24.2 + (i + 1) * 4.2, 26.5, 29.1), max(0, 5.0 - i * 1.17), 6.4 - i * 1.17))
    # the terrace on the roof of the east volume
    parts.append(P(s.box(12.8, 26.6, 34.2, 41.1), 17.3, 17.6))
    # the outside stair on the east side: its two landings
    for z in (7.0, 10.9):
        parts.append(P(s.ring([(35.0, 55.5), (35.6, 58.8), (19.5, 61.9), (19.3, 60.2)]), z - 0.3, z))
    # the pillars
    for ring, r in ((PILLARS_THICK, 0.9), (PILLARS_THIN, 0.4)):
        for a, o in ring:
            depth = 14.1 - o if o < 14.1 else o - 32.8
            parts.append(P(s.circle(a, o, r, 10), 0, round(3.9 + 2.7 * depth / 28, 1)))

    return {
        'o': [s.ring(WEST_FLAT + WEST_ROUND), s.ring(EAST_FLAT + EAST_ROUND), s.ring(DECK)],
        'p': parts,
        'v': 352,
        'g': [
            '...........',
            '...........',
            '.####......',
            '######.####',
            '######.####',
            '###########',
            '.####..###.',
            '.#..#..#.#.',
            '.#..#..#.#.',
            '###########',
            '...........',
        ],
    }
