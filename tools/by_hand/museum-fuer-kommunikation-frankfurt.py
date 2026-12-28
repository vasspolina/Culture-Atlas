"""Museum fuer Kommunikation Frankfurt, Schaumainkai 53, Frankfurt am Main: a long house of glass and metal of 1990 by Behnisch & Partner,
round-nosed towards the river above a tall porch on two columns, with a slanting glass roof that comes down to the garden and lights the
exhibition halls below ground; beside it the sandstone Villa de Neufville of 1891, which holds the museum's offices and library
(mfk-frankfurt.de, archiweb.cz; OpenStreetMap has the villa's name).

Measured: plans, flat roofs and the villa's roof planes, Hesse's open LoD2 building model as served by basemap.de; heights here are above the
pavement: long house 14.3 m, porch 10.3, villa eaves 13.2, ridges 18.3 and 19.1, the villa's garden loggia 8.9.
Seen: the porch and the round nose from the street (e-architect.com), the glass roof and the villa from the garden (the museum's own drone
picture), the glass roof from inside (Frankfurt's tourist board), the roofs on dated aerials.
Estimated: the height where the glass roof meets the wall, the thickness of the porch, its columns and steps, the openings of the loggia.
The round hole in the porch roof, the plant on the roof, the mast, the chimneys, the stepped outline of the garden gable and the outside
stair are left out. The lawn, about 1.6 m above the pavement and the roof of the halls below, is not drawn.

`along` runs along the river (bearing 60), `out` runs from the street into the garden.
"""
import math


def draw(h):
    B = 60
    s = h.site(B, 50.10422, 8.67590)
    r, b, part = s.ring, s.box, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = round(min(p[2] for p in pts), 2), round(max(p[2] for p in pts), 2)
        q = part(r([p[:2] for p in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    T, P = 14.3, 10.3        # long house, porch
    # the long house: the glass hall at the street end, and the higher part with its round nose
    nose = [(8.7 + 4.0 * math.cos(math.radians(d)), -10.4 + 4.0 * math.sin(math.radians(d))) for d in range(180, 361, 15)]
    back = [(13.3, 34.4), (12.0, 35.2), (11.0, 36.7), (10.7, 38.6), (11.2, 40.6), (12.4, 42.0), (13.6, 43.8), (1.0, 44.0), (1.0, 40.9),
            (-1.0, 39.4), (-2.1, 37.2), (-2.1, 34.5), (-1.3, 32.4), (0.4, 30.5), (1.2, 29.8)]
    body = [(0.6, -3.0), (4.7, -3.0)] + nose + back
    p = [part(b(0.6, 12.7, -14.4, -3.0), 0, P - 0.5),
         part(r([(0.6, -3.0), (12.7, -3.0)] + back), 0, P - 0.5),
         part(r(body), P - 0.5, T)]
    # the porch: terrace, steps, two columns, a beam and the slab
    p += [part(b(0.4, 12.1, -27.6, -14.4), 0, 1.5), part(b(0.4, 6.8, -31.0, -27.6), 0, 1.5),
          part(b(6.8, 11.8, -28.6, -27.6), 0, 1.0), part(b(6.8, 11.8, -29.6, -27.6), 0, 0.5),
          part(s.circle(1.5, -21.4, 0.35, 12), 1.5, 8.9), part(s.circle(11.3, -21.4, 0.35, 12), 1.5, 8.9),
          part(b(1.1, 11.7, -21.8, -21.0), 8.9, P - 0.5),
          part(b(0.5, 12.6, -23.4, -3.0), P - 0.5, P)]
    # the glass roof: straight bars from a half-circle on the lawn up to an arch on the wall
    G, K, W = 1.2, 0.82, 13.2        # its foot, its slope, the wall
    rim = [(W + 12.0 * math.sin(math.radians(t)), 22.4 - 11.8 * math.cos(math.radians(t))) for t in range(0, 181, 18)]
    p.append(part(r(rim), 0, G))
    for (a, o), (c, q) in zip(rim, rim[1:]):
        pts = [(W, o, G + (a - W) * K), (W, q, G + (c - W) * K), (c, q, G), (a, o, G)]
        pts = [x for i, x in enumerate(pts) if math.hypot(x[0] - pts[i - 1][0], x[1] - pts[i - 1][1]) > 0.05]
        p.append(face(*pts))
    # the villa
    E, R, Q = 13.2, 19.1, 18.3
    villa = [(20.5, -21.6), (29.4, -21.9), (29.3, -26.2), (44.5, -26.1), (44.8, -9.5), (44.2, -2.5), (37.4, -2.5), (36.8, 0.5), (35.0, 2.2),
             (33.0, 2.0), (31.6, 0.8), (30.6, -1.5), (27.6, -1.3), (24.5, -3.1), (24.6, -14.3), (20.5, -14.3)]
    p += [part(r(villa), 0, E),
          face((29.3, -26.2, E), (44.5, -26.1, E), (40.3, -14.2, R), (29.9, -14.0, R)),
          face((29.9, -14.0, R), (40.3, -14.2, R), (44.2, -2.5, E), (30.6, -2.5, E)),
          face((40.3, -14.2, R), (44.5, -26.1, E), (44.8, -9.5, E), (44.2, -2.5, E)),
          face((30.6, -2.5, E), (33.9, -2.5, R), (33.8, -14.0, R)),        # the garden gable
          face((37.4, -2.5, E), (33.9, -2.5, R), (33.8, -14.0, R)),
          part(b(20.5, 29.6, -21.7, -14.3), E, Q, Q - E, 'gabled'),        # the west wing with its side gable
          face((24.6, -14.3, E), (27.7, -18.0, Q), (28.0, -6.0, Q), (24.8, -3.9, E)),
          face((24.8, -3.9, E), (28.0, -6.0, Q), (30.4, -3.9, E)),
          face((30.4, -3.9, E), (28.0, -6.0, Q), (27.7, -18.0, Q), (30.0, -14.3, E))]
    # its loggia on the garden
    p.append(part(b(37.2, 43.9, -2.5, 1.1), 7.6, 8.9))
    p += [part(b(a, a + 0.6, 0.5, 1.1), 0, 7.6) for a in (37.2, 39.2, 41.3, 43.3)]
    mark = ['...###.....',
            '..#####....',
            '.######....',
            '###########',
            '#.........#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########']
    # the ground covered takes in the halls under the lawn between the house and the villa
    o = r([(0.4, -31.0), (6.8, -31.0), (6.8, -29.6), (11.8, -29.6), (11.8, -27.6), (12.6, -27.6), (12.7, -21.6)] + villa[:6] +
          [(43.9, -2.5), (43.9, 1.1), (37.2, 1.1)] + villa[7:14] + [(13.2, 10.6)] + rim[1:-1] + back)
    # From the river: the porch under the round nose, the villa on the left.
    return {'o': [o], 'p': p, 'v': 165, 'g': mark}
