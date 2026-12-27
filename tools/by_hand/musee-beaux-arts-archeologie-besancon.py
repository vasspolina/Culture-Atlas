"""Musée des Beaux-Arts et d'Archéologie, Besançon: the former grain hall on the Place de la Révolution.

Four two-storey ranges of arched stone under tiled roofs stand round a square court, which is roofed over: a broad ridge with
glazed edges lies inside, a little higher than the ranges. The hall is by Pierre Marnotte, 1834 to 1842; Louis Miquel later
built the concrete galleries that fill the court (ministry of culture, Bourgogne-Franche-Comté).

Measured: the plan from OpenStreetMap, which the lidar confirms, and all roof heights from IGN's LiDAR HD, read against the
IGN aerial photograph. Seen in photographs (Wikimedia Commons): the front on the square from two sides. The court roof was
seen only from above. The glass canopy over the street behind belongs to the neighbouring block and is left out.
Estimated: how far the corner bays stand forward, and the string course between the storeys.

`along` runs south-east with the front, `out` south-west toward the square.
"""


def draw(h):
    s = h.site(136.2, 47.240212, 6.023171)
    part, box = h.part, s.box

    def slope(pts, low, high, falls):
        q = part(s.ring(pts), low, high, high - low, 'skillion')
        q[5] = falls % 360
        return q

    b = 136.2
    corners = [(-25.1, -24.9), (24.7, -24.9), (24.7, 24.7), (-25.1, 24.7)]
    p = [part(box(-24.7, 24.2, -24.5, 24.2), 0, 14.2)]
    # The corner bays, standing a little forward.
    for a0, a1 in ((-25.1, -14), (13.7, 24.7)):
        for o0, o1 in ((-24.9, -13.9), (13.7, 24.7)):
            p.append(part(box(a0, a1, o0, o1), 0, 14.2))
    p.append(part(box(-25.3, 24.9, -25.1, 24.9), 7, 7.4))
    # The four ranges' roofs: an outer slope down to the streets, an inner one to the court, meeting at the corners.
    E, R, I = [(-25.6, -25.4), (25.2, -25.4), (25.2, 25.2), (-25.6, 25.2)], [(-19.5, -19.2), (19, -19.2), (19, 19), (-19.5, 19)], \
        [(-15.2, -13), (14.8, -13), (14.8, 13.5), (-15.2, 13.5)]
    # sides in order: north-east, south-east, south-west (the front), north-west; `falls` is where the outer slope goes down
    for i, falls in enumerate((b - 90, b, b + 90, b + 180)):
        j = (i + 1) % 4
        p.append(slope([E[i], E[j], R[j], R[i]], 14.2, 17.8, falls))
        p.append(slope([R[i], R[j], I[j], I[i]], 16.4 if i == 0 else 14.8 if i == 2 else 15.5, 17.8, falls + 180))
    # The court: walls up to its roof, the broad ridge, its raised glazed ends, the lift tower and the chimney.
    for a0, a1, top in ((-10.8, 9.4, 19.1), (-15.2, -10.8, 19.7), (9.4, 14.8, 19.9)):
        r = part(box(a0, a1, -13, 13.5), 14.2, top, top - 14.8, 'gabled')
        r[5] = b + 90
        p.append(r)
    p.append(part(box(-10.2, -6.6, -16.2, -10), 14.2, 19))
    p.append(part(box(1.6, 4, -2.4, 1.6), 18, 21.5))

    # Its mark: the front on the square, arches on two storeys between the corner bays, under the hipped roof.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the square, looking north-east and a little east.
    return {'o': [s.ring(corners)], 'p': p, 'v': 62, 'g': mark}
