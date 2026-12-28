"""BRUSK, the exhibition hall of Musea Brugge beside the Groeningemuseum, Bruges, by Robbrecht en Daem architecten and Olivier
Salens architecten, opened in 2026.

Two halls on the first floor, 40 x 40 m and 40 x 20 m (published), under two hills of glass and tile: each roof climbs in one long
slope from the garden side to a ridge near the entrance side and falls steeply in glass; between them the roof folds down
to a low point on both fronts. A brick service building runs down the east side; the older gabled wing on the Garenmarkt side holds the
reading rooms (BRON) and is joined to it on the architects' plan of the first floor.
Measured: plan from OpenStreetMap (one outline for all of it) and the architects' first-floor plan; heights from the architects' elevations
and sections, scaled on the 46 m depth of the hall: ridges 20.2 m, middle fold 17.5 m, eaves 11.7 m, glass storey from 3.6 to 10.4 m,
service building 12.5 m. The drawings' own scale bars disagree with each other, so the plan was used. The older wing: Flemish surface model.
Estimated: the older wing's eaves (10.3 m) and the open corner of the service building (8 m).
Left out: the outside stairs, solar panels, the bridge to the Groeningemuseum, the white cottage in the court.
`along` runs north-east with the hall (bearing 56.5), `out` runs south-east to the garden, measured from the record's pin.
"""
import math


def facet(h, s, pts):
    """One sloping face: pts are (along, out, height), three or more in one plane. A lean-to part standing from its lowest height."""
    (a0, o0, z0), (a1, o1, z1), (a2, o2, z2) = pts[:3]
    p, q, r, t, dz, ez = a1 - a0, o1 - o0, a2 - a0, o2 - o0, z1 - z0, z2 - z0
    det = p * t - q * r
    ga, go = (dz * t - ez * q) / det, (ez * p - dz * r) / det
    lo, hi = min(x[2] for x in pts), max(x[2] for x in pts)
    m = h.part(s.ring([x[:2] for x in pts]), round(lo - .3, 2), round(hi, 2), round(hi - lo, 2), 'skillion')
    east, north = -(ga * s.u[0] + go * s.v[0]), -(ga * s.u[1] + go * s.v[1])
    m[5] = round(math.degrees(math.atan2(east, north)) % 360, 1)
    return m


def draw(h):
    s = h.site(56.5, 51.20558, 3.22781)
    P = h.part
    W, E, VA = -58.5, 8.5, -15.6         # the hall's west and east walls, the fold's low points
    N, R, S = -14, -8.2, 25.2            # the roof's entrance edge, its ridge, its garden edge
    EV, MID, TOP = 11.7, 17.5, 20.2
    p = [P(s.box(W, E, N, S), 0, 3.6),                        # ground floor, set back
         P(s.box(-60, E, -16.9, 29.1), 3.6, 10.4),            # the glass storey with its balconies
         P(s.box(W, E, N, S), 10.4, EV),
         P(s.box(-59.2, -47.9, -19.6, -16.9), 3.6, 7.5)]      # the closed stair on the entrance side
    sw, nw, se, ne = (W, S, EV), (W, N, EV), (E, S, EV), (E, N, EV)
    vs, vn = (VA, S, EV), (VA, N, EV)
    a, b, c, d = (-50.2, R, TOP), (-27, R, TOP), (-7.8, R, TOP), (3.8, R, TOP)
    m, n = (-20.4, R, MID), (-14.4, R, MID)
    for f in ((sw, vs, b, a), (nw, vn, b, a), (sw, nw, a),     # the big hill
              (vs, se, d, c), (vn, ne, d, c), (se, ne, d),     # the small hill
              (vs, m, b), (vn, m, b), (vs, n, c), (vn, n, c),  # the folded glass between them
              (vs, n, m), (vn, n, m)):
        p.append(facet(h, s, f))
    # The brick service building, with an open wedge behind its slanting wall at the garden end
    p.append(P(s.box(E, 10.3, -17, 29), 0, 10.4))
    p.append(P(s.ring([(10.3, -22), (26.9, -22.1), (26.8, 25), (26.4, 29.5), (10.3, 29)]), 0, 12.5))
    p.append(P(s.ring([(10.3, 29), (26.4, 29.5), (24.6, 50.5), (10.3, 49.8)]), 0, 12.5))
    p.append(P(s.ring([(10.3, 29), (10.3, 49.8), (1.5, 49.3), (9.9, 29)]), 0, 8))
    p.append(P(s.ring([(9.9, 29), (10.5, 29.3), (2.2, 49.4), (1.5, 49.3)]), 0, 12.5))
    p.append(P(s.box(2.4, 10.3, -22, -16.9), 0, 10.4))
    # The older wing with the reading rooms
    q = P(s.ring([(-.6, -22.4), (-5.2, -53.4), (7.7, -55.1), (13.2, -22)]), 0, 15, 4.7, 'hipped')
    p.append(q)
    out = [(-60, -16.9), (-59.2, -19.6), (-47.9, -19.6), (-47.9, -16.9), (2.4, -16.9), (2.4, -22), (-.6, -22.4), (-5.2, -53.4), (7.7, -55.1),
           (13.2, -22), (26.9, -22.1), (26.8, 25), (24.6, 50.5), (1.5, 49.3), (9.9, 29.1), (-60, 29.1)]
    # The two hills and the fold between them over the glass storey.
    mark = ['..###...#..',
            '.#####.###.',
            '.#########.',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    return {'o': [s.ring(out)], 'p': p, 'v': 350, 'g': mark}
