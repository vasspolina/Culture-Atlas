"""Musée d'Archéologie nationale, in the château of Saint-Germain-en-Laye: a lopsided pentagon round one court.

The keep at the north-west corner is medieval, the chapel is of the 1230s, the rest was rebuilt for François I from 1539
(Pierre Chambiges) and restored for the museum by Eugène Millet from 1862. OpenStreetMap maps the outline and the court
but no heights.

Measured: the plan from OpenStreetMap, checked on the IGN aerial photograph; every height from IGN's open lidar surface
model (LiDAR HD, height above the ground at the foot of the walls, which is the floor of the dry moat). Seen in
photographs (Wikimedia Commons): the north-east corner from the parterre twice, the court, and the roofs with the belfry.
Estimated: the terrace roofs drawn as single slopes to the court; four chimney stacks stand for about a dozen.

The frame is plain: `along` is metres east and `out` metres south of the middle of the site (48.8978, 2.0956).
"""


def draw(h):
    s = h.site(90, 48.8978, 2.0956)
    part, ring = h.part, s.ring
    p = []
    outer = ring([(-5, -32.7), (6, -32.7), (43, -43.5), (43, -46), (51, -48), (52, -45.5), (86.8, -57.5), (89.8, -55), (89.3, -9), (88, -5.8),
                  (41.2, 20.8), (37, 26.4), (33, 26), (32, 23), (27, 29.5), (3, 28), (2, 33.5), (-12.6, 30.5), (-16.2, 31.1), (-17.9, 28.3),
                  (-13.5, 18)])
    court = ring([(10.3, -9.6), (12.9, -17), (66, -34.2), (74, -27.3), (74, -11.5), (24, 16.3), (9.2, 14.2), (5.4, 7.4)])
    p.append([[outer, court], 0, 11.5, 0, '', None, 0])

    def wing(pts, falls):
        q = part(ring(pts), 11.5, 24.4, 2.6, 'skillion')
        q[5] = falls
        p.append(q)
    # The lowest storey, which stands a little forward under a balcony, is the base above. On it the
    # four ranges, their stone terraces falling to the court: west, north, east, south.
    wing([(-5, -22), (9, -20), (12.5, -16), (10.5, -9), (7.5, 7), (5, 20), (-11.5, 18)], 98)
    wing([(6, -31.2), (73, -50), (75, -37), (66, -32.8), (13.3, -15.6), (6, -21.5)], 163)
    wing([(75, -39), (87.7, -42), (87.7, -16), (72.8, -16), (72.8, -27), (69, -32)], 270)
    wing([(39.5, 19.5), (77.5, -2), (72.5, -12), (26, 14), (33, 20)], 331)
    # The corner pavilions, a storey higher, each with its round turret; the keep; the block in the middle of the north side.
    p.append(part(ring([(73, -51), (86.5, -55.5), (87.9, -42), (75.5, -37)]), 11.5, 28.2))
    p.append(part(ring([(73, -16), (87.9, -16), (87.9, -7.5), (77.5, -1.8), (72.5, -11.8)]), 11.5, 26.8))
    p.append(part(ring([(27.5, 15), (35.5, 10.5), (41, 20.5), (33, 24)]), 11.5, 27.3))
    p.append(part(ring([(-11.6, 18), (3.6, 21), (2.3, 29.8), (-14, 28)]), 11.5, 28.7))
    p.append(part(ring([(-5, -32.7), (6, -32.7), (6.5, -21.5), (-6.3, -21.5)]), 11.5, 30.6))
    p.append(part(ring([(43, -46), (51, -48), (53.5, -37.5), (45.5, -35.5)]), 11.5, 26.9))
    for a, o, r, top in ((87, -55.3, 3.1, 28.8), (86.5, -8.3, 3.1, 28.6), (35.8, 23.4, 3.1, 28.5), (-15, 28.3, 2.9, 28.9)):
        p.append(part(s.circle(a, o, r, 16), 0, top))
    # The belfry on the keep.
    p.append(part(s.box(3.3, 6.3, -24.5, -21.5), 30.6, 32.5))
    p.append(part(s.circle(4.8, -23, 1.2, 10), 32.5, 40, 3.5, 'cone'))
    # The stair turrets in the corners of the court, under small domes.
    for a, o, top in ((10.5, -15, 26.2), (6.6, 11, 27.3), (72, -35, 27)):
        p.append(part(s.circle(a, o, 2.9, 16), 0, top, 2.2, 'dome'))
    # The chapel of Saint Louis, with its apse to the east.
    chapel = ring([(3.8, 15), (24, 16), (28.5, 18.5), (30, 22), (27.5, 25.5), (24, 26.6), (3.3, 25.2)])
    p.append(part(chapel, 0, 25.4, 5.0, 'hipped'))
    # Chimney stacks.
    for a, o in ((17, -25), (28, -29), (46, 9), (53, 5.5)):
        p.append(part(s.box(a - 1.2, a + 1.2, o - 2, o + 2), 21, 29.4))
    # Its mark: the corner towards the parterre, with the turret and the belfry on the keep behind.
    mark = ['...#.......',
            '..###....#.',
            '..###....#.',
            '..#####.###',
            '#.#########',
            '###########',
            '#.###.#.#.#',
            '#.###.#.#.#',
            '###########',
            '###########']
    # From the parterre, to the north-east corner.
    return {'o': [outer, court], 'p': p, 'v': 215, 'g': mark}
