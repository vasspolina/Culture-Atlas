"""Bozidar Jakac Art Museum, Grajska cesta 45, Kostanjevica na Krki: the former Cistercian monastery (founded 1234; the
Gothic church is the oldest part, its tower was added in the 15th century, the Baroque front, the gate towers and the large
arcaded court in the early 18th).

A big court closed by three-storey ranges, the church standing in its north-west corner with an octagonal tower under a
dark onion spire, an open forecourt behind the church's Baroque front, and a gate between two round towers on the west.

Measured: the plan, from OpenStreetMap (relation 3045617) and satellite imagery. Estimated, scaled from the straight view
of the west side (the west range is 34 m long): west range eaves 12.7 m and ridge 19 m, church front 14.3 m, tower masonry
28 m and the tip of the spire 44.5 m, gate towers 7.4 m to the eaves. The other ranges' heights are judged against these from
the museum's own drone photograph, less surely toward the back. Not drawn: the low walled yard and shed at the south-east.
Seen: the west side twice, from the air from the south-west, straight down.

`along` runs south-south-east with the west front (bearing 165), `out` runs west, toward the approach; the west front is at
out = 71.
"""


def draw(h):
    s = h.site(165)
    part, box, ring = h.part, s.box, s.ring
    p = []

    def house(r, eave, ridge, shape='gabled', across=0):
        p.append([[r], 0, ridge, ridge - eave, shape, None, across])

    # The ranges round the court: east, north, south (slightly askew) and its taller east end.
    house(box(-51, 36, -8.6, 8.3), 11.5, 16.5)
    house(ring([(-64.4, -8.6), (-50.6, -8.6), (-50.8, 42.3), (-67.2, 42.2)]), 9.5, 14.5, 'hipped')
    house(ring([(35.3, 20), (45, 19), (39.6, 61), (30.6, 61)]), 11.3, 15.6)
    house(ring([(37, -9), (46.4, -9), (45, 20), (35.3, 21)]), 11.3, 15.6)
    house(ring([(34.7, -22.4), (47.1, -21.7), (46.4, -4), (34, -4)]), 11.8, 17, 'hipped')
    # The south-west pavilion beside the gate, and the narrow links to the west range.
    house(box(25, 46.5, 58.5, 70.9), 10.8, 16.8, 'hipped')
    house(box(13, 26, 58.3, 70), 10.5, 14.8)
    # The west range, with the piece that steps back into the court.
    house(box(-19.8, 15, 56.5, 71.2), 12.7, 19, 'hipped')
    house(box(1, 15, 50.5, 65), 12.7, 17.5, 'gabled', 1)
    # The church: choir, transept, nave, and the lower chapels beside the choir.
    house(box(-33.4, -24, 11.6, 34), 13, 20)
    house(box(-43.9, -9.3, 26, 38), 13, 21)
    house(box(-33.5, -17, 32, 53), 13, 21)
    p.append(part(box(-24, -15, 21, 27), 0, 9, 2.5, 'skillion')); p[-1][5] = 75
    house(box(-44, -37.5, 8, 26), 6.5, 9.5)
    # The open forecourt: its two side walls, and the Baroque front with a raised middle.
    for a in (-39.2, -20.6):
        p.append(part(box(a, a + .9, 52, 71), 0, 8.3))
    p.append(part(box(-39.4, -33.5, 51.5, 52.5), 0, 8.3))
    p.append(part(box(-39.4, -19.7, 69.6, 71.8), 0, 8.3))
    p.append(part(box(-34.6, -24.6, 69.6, 72.8), 0, 12.3))
    p.append([[box(-34.6, -24.6, 69.6, 72.8)], 12.3, 14.3, 2, 'gabled', None, 1])
    p.append(part(box(-32, -27.2, 72.8, 75.2), 0, .9))
    # The tower: octagon, bell roof, onion, lantern, small onion, tip.
    t = (-26, 55.5)
    p.append(part(s.circle(*t, 4.3, 8), 0, 28))
    p.append(part(s.circle(*t, 4.5, 16), 28, 30.8, 2.8, 'dome'))
    p.append(part(s.circle(*t, 2.6, 16), 30, 31.5))
    p.append(part(s.circle(*t, 3.4, 20), 31.5, 35.8, 4.3, 'onion'))
    p.append(part(s.circle(*t, 1.1, 10), 35, 38.2))
    p.append(part(s.circle(*t, 1.6, 14), 38.2, 41.4, 3.2, 'onion'))
    p.append(part(s.circle(*t, .3, 6), 41, 44.5))
    # The gate: two round towers with cone roofs, the painted wall between them, and the walls back to the house.
    for a in (22.3, 30.6):
        p.append(part(s.circle(a, 80.2, 2.1, 20), 0, 7.4))
        p.append(part(s.circle(a, 80.2, 2.4, 20), 7.4, 10.4, 3, 'cone'))
    p.append(part(box(24, 25.2, 79, 80.4), 0, 8))
    p.append(part(box(27.8, 29, 79, 80.4), 0, 8))
    p.append(part(box(24, 29, 79, 80.4), 4.2, 8.4, 1, 'gabled'))
    p.append(part(box(23, 23.7, 70.9, 78.4), 0, 4))
    p.append(part(box(30.8, 31.5, 70.9, 78.4), 0, 4))

    outline = ring([(28.4, 81.7), (24.2, 81.7), (22.1, 82.3), (20.4, 81.3), (20.4, 79), (23, 78.1), (23, 71), (-19.7, 71.2), (-19.7, 71.8),
                    (-39.4, 71.8), (-39.2, 51.3), (-33.5, 51.3), (-33.4, 38), (-43.9, 38), (-43.7, 8.2), (-50.6, 8.1), (-50.8, 42.3),
                    (-67.2, 42.2), (-64.4, -8.6), (34, -8.6), (34.7, -22.4), (47.1, -21.7), (44.2, 28.2), (39.6, 61), (46.5, 61),
                    (46.5, 70.9), (31.5, 70.9), (31.5, 78.4), (32.7, 80.2), (31.3, 82.3), (29.6, 82.3)])
    court = ring([(15, 58.3), (31, 58.3), (35.3, 20), (36, 8.3), (-37.5, 8.3), (-37.5, 26), (-33.4, 26), (-33.4, 11.6), (-24, 11.6),
                  (-24, 21), (-15, 21), (-15, 26), (-9.3, 26), (-9.3, 38), (-17, 38), (-17, 53), (-19.8, 53), (-19.8, 56.5), (1, 56.5), (1, 50.5), (15, 50.5)])
    # The west side: the church's front and onion tower at the left, the long range, the gate's two cones at the right.
    mark = ['..#........',
            '.###.......',
            '..#........',
            '.###.......',
            '.#.#####...',
            '.########..',
            '###########',
            '###.#.#.#.#',
            '#.#########',
            '#.#.#.#.#.#']
    return {'o': [outline, court], 'p': p, 'v': 75, 'g': mark}
