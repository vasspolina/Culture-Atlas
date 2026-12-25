"""Casa Botines (Casa Fernández y Andrés), Plaza de San Marcelo 5, León (Antoni Gaudí, 1891-92), now the Museo Casa Botines Gaudí.

A stone block on a trapezoidal plan under a hipped slate roof, with a row of stone dormers standing on the cornice of
every front and a round tower corbelled out at each corner. Three towers carry a plain slate spire; the north-east one, on
the sharp corner towards the Palacio de los Guzmanes, has a much taller spire in stages. A stone chimney stands on either
side of each tower.

Sources. Plan: OpenStreetMap's footprint (way 45522253, "Casa Botines", Wikidata Q2547508); its sides match the published
35.5 m (north), 28.5 m (south), 25 m (east) and 20 m (west) of the Spanish and English Wikipedia articles within a metre.
Heights: the PNOA laser survey of 2025, tile 289-4720, from ITACyL, over the street at 831 m: cornice 17.8 m, roof rising
evenly at about 36 degrees to a ridge at 26.8 m, dormers 20 to 21.5 m, corner chimneys 22 m, iron flues on the ridge
27.5 m. The laser and the PNOA orthophoto put the building about 2 m north-north-east of the mapped outline; the outline
is kept. Photographs on Wikimedia Commons: the south front ("León - Casa Botines - 2025-08-23 - Frontal"), the north-east
corner from above ("Casa Botines - exterior 2021") and from the street ("Leon-Casa-Botines-Back"). Dormers are counted and
placed from these and the orthophoto: eight on the north and south fronts, the third and sixth of them larger, six on the
east and west. The towers are measured on the photographs against the 17.8 m cornice, to about half a metre: corbels from
4.8 m, windows up to 19.8 m, 2.3 to 2.6 m across, spires to 25.8 m and, at the north-east, 29 m. Estimated: the depth of
the dormers, the places of the chimneys to about half a metre. Left out: the six skylights in the roof, the moat with its
railing on the south and east sides, the entrance steps, the weather vanes.
The frame is h.site(0) at the building's middle: `along` runs north, `out` runs east, in metres.
The main facade, with the entrance and the St George over it, faces Plaza de San Marcelo on the south side.
"""
import math


def draw(h):
    s = h.site(0, 42.5984, -5.5707)
    part = h.part
    # The mapped outline, as (north, east) metres from the middle: NE, SE, a bend in the south front, SW, NW.
    corners = [(19.1, 8.8), (-4.8, 12.7), (-10.3, -0.2), (-16.2, -13.9), (0.6, -22.7)]
    ne, se, _, sw, nw = corners
    ring = s.ring(corners)
    cornice, ridge = 17.8, 26.8
    p = [part(ring, 0, cornice)]

    def wall(a, b):
        """A front from corner a to corner b: its direction, the direction into the building, its length."""
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
        return u, (-u[1], u[0]), n         # the corners run clockwise, so inside is to the right

    def inset(d):
        """The plan with every front moved in by d."""
        quad = [ne, se, sw, nw]
        lines = []
        for a, b in zip(quad, quad[1:] + quad[:1]):
            u, v, _ = wall(a, b)
            lines.append(((a[0] + v[0] * d, a[1] + v[1] * d), u))
        out = []
        for (q, u), (r, w) in zip(lines[-1:] + lines[:-1], lines):
            t = ((r[0] - q[0]) * w[1] - (r[1] - q[1]) * w[0]) / (u[0] * w[1] - u[1] * w[0])
            out.append((q[0] + u[0] * t, q[1] + u[1] * t))
        return out

    # The roof in level slices, as the laser measures it: 19.0 m at the wall line, 0.73 m up for every metre in.
    steps, low = 9, 19.3
    p.append(part(s.ring(inset(0.4)), cornice, low))
    for k in range(steps):
        z0, z1 = low + (ridge - low) * k / steps, low + (ridge - low) * (k + 1) / steps
        p.append(part(s.ring(inset(((z0 + z1) / 2 - 19.0) / 0.73)), round(z0, 2), round(z1, 2)))
    # The two rows of iron flues on the ridge.
    for a, o in ((3.0, -0.8), (-0.6, -5.4)):
        p.append(part(s.box(a - 0.4, a + 0.4, o - 0.5, o + 0.5), 26.0, 27.6))

    long_front = [(0.13, 0), (0.21, 0), (0.335, 1), (0.465, 0), (0.545, 0), (0.675, 1), (0.80, 0), (0.88, 0)]
    short_front = [(0.17 + 0.132 * i, 0) for i in range(6)]
    for a, b, dormers in ((ne, se, short_front), (se, sw, long_front), (sw, nw, short_front), (nw, ne, long_front)):
        u, v, n = wall(a, b)

        def block(t, half, depth):
            return s.ring([(a[0] + u[0] * x + v[0] * y, a[1] + u[1] * x + v[1] * y)
                           for x, y in ((t - half, 0), (t + half, 0), (t + half, depth), (t - half, depth))])
        along = math.degrees(math.atan2(u[1], u[0])) % 360
        # Stone dormers on the cornice, each under a steep gable that faces the street.
        for f, big in dormers:
            top, half = (21.3, 1.0) if big else (20.6, 0.65)
            p.append([[block(f * n, half, 2.2)], cornice, top, 2.0 if big else 1.6, 'gabled', round(along, 1), 0])
        # A stone chimney beside the tower at each end.
        for t in (2.3, n - 2.3):
            p.append(part(block(t, 0.45, 1.0), cornice, 21.9))

    # The corner towers: a corbel in two steps, the round shaft with its ring of windows, the slate spire.
    middle = [sum(q[i] for q in (ne, se, sw, nw)) / 4 for i in (0, 1)]
    for c in (ne, se, sw, nw):
        n = math.hypot(middle[0] - c[0], middle[1] - c[1])
        a, o = c[0] + (middle[0] - c[0]) / n * 0.7, c[1] + (middle[1] - c[1]) / n * 0.7
        r = 1.3 if c is ne else 1.15
        p.append(part(s.circle(a, o, r - 0.35, 20), 4.8, 5.8))
        p.append(part(s.circle(a, o, r - 0.1, 20), 5.8, 6.8))
        p.append(part(s.circle(a, o, r, 20), 6.8, 19.8))
        if c is not ne:
            p.append(part(s.circle(a, o, r + 0.1, 20), 19.8, 25.8, 6.0, 'cone'))
            continue
        # The tall spire: a flared skirt, a ring of small gabled windows, a tapering shaft, a cap over a second ring.
        for r1, z0, z1 in ((1.3, 19.8, 20.5), (1.05, 20.5, 21.3), (1.2, 21.3, 22.4), (0.75, 22.4, 24.2), (0.55, 24.2, 26.1)):
            p.append(part(s.circle(a, o, r1, 20), z0, z1))
        p.append(part(s.circle(a, o, 0.65, 20), 26.1, 29.0, 2.9, 'cone'))
    # Its mark: the south front with a tower and spire at each end, the steep roof between.
    mark = ['.#.......#.',
            '.#...#...#.',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#####.#####']
    # Seen from Plaza de San Marcelo: the camera looks north-northwest at the south front.
    return {'o': [ring], 'p': p, 'v': 337, 'g': mark}
