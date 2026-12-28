"""Abby Kortrijk, Begijnhofpark, Kortrijk: the museum in Groeninge abbey, by Barozzi Veiga with Tab Architects, opened in 2025.

Three old ranges make an H: the church along the street, the dormitory range on the park and a wing between them. A new pavilion of dark
brick, a long block whose four walls all lean in to a flat top, stands at the corner of the park. The main galleries are under the courts.
Measured: plan from OpenStreetMap; heights from the architects' sections and from the Flemish 1 m surface model (2013-2015): church ridge
14.5 m, middle wing 13.3 m, park range 12.6 m; pavilion 13.3 m high, 29.4 x 9.1 m on the ground and 26.6 x 4.5 m at the top (sections).
Estimated: the eaves to about half a metre, the low link (4.3 m).
Left out: the houses west of the church, garden walls, the park kiosk.
`along` runs with the ranges (bearing 76.6), `out` runs south to the park, measured from the record's pin, which stands in the park.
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


def hip_roof(h, s, a0, a1, o0, o1, eave, top, west, east):
    """A roof with its ridge along `along`, the ends sloping in by `west` and `east` metres (0: an upright gable)."""
    m = (o0 + o1) / 2
    r0, r1 = (a0 + west, m, top), (a1 - east, m, top)
    f = [facet(h, s, [(a0, o0, eave), (a1, o0, eave), r1, r0]), facet(h, s, [(a0, o1, eave), (a1, o1, eave), r1, r0])]
    if west:
        f.append(facet(h, s, [(a0, o0, eave), (a0, o1, eave), r0]))
    if east:
        f.append(facet(h, s, [(a1, o0, eave), (a1, o1, eave), r1]))
    return f


def draw(h):
    s = h.site(76.6, 50.829328, 3.270322)
    P = h.part
    # The church on the street, its east end cut to three sides
    p = [P(s.ring([(-36, -69), (-1, -68.9), (3.4, -66.5), (3.4, -61.7), (-1, -59.2), (-36.2, -59.2)]), 0, 8.2)]
    e, t, m, r = 8.2, 14.5, -64.1, -2
    p.append(facet(h, s, [(-36, -69, e), (-1, -69, e), (r, m, t), (-35.4, m, t)]))
    p.append(facet(h, s, [(-36, -59.2, e), (-1, -59.2, e), (r, m, t), (-35.4, m, t)]))
    p.append(facet(h, s, [(-1, -69, e), (3.4, -66.5, e), (r, m, t)]))
    p.append(facet(h, s, [(3.4, -66.5, e), (3.4, -61.7, e), (r, m, t)]))
    p.append(facet(h, s, [(3.4, -61.7, e), (-1, -59.2, e), (r, m, t)]))
    # The wing between, and the range on the park with its east end hipped
    q = P(s.box(-22.1, -12.4, -64.1, -30.8), 0, 13.3, 4.5, 'gabled')
    q[5] = 76.6
    p.append(q)
    p.append(P(s.box(-28.1, 8.3, -34.8, -26.8), 0, 7.4))
    p += hip_roof(h, s, -28.1, 8.3, -34.8, -26.8, 7.4, 12.6, 0, 4.4)
    # The low link and the pavilion
    p.append(P(s.box(-34.6, -28.1, -33.6, -31.2), 0, 4.3))
    a0, a1, o0, o1, z = -43.7, -34.6, -37.2, -7.8, 13.3
    b0, b1, q0, q1 = a0 + 2.3, a1 - 2.3, o0 + 1.4, o1 - 1.4
    p.append(P(s.box(b0, b1, q0, q1), 0, z))
    for f in ([(a0, o0, .3), (a0, o1, .3), (b0, q1, z), (b0, q0, z)], [(a1, o0, .3), (a1, o1, .3), (b1, q1, z), (b1, q0, z)],
              [(a0, o0, .3), (a1, o0, .3), (b1, q0, z), (b0, q0, z)], [(a0, o1, .3), (a1, o1, .3), (b1, q1, z), (b0, q1, z)]):
        w = facet(h, s, f)
        w[1] = 0
        p.append(w)
    old = [(-36, -69), (-1, -68.9), (3.4, -66.5), (3.4, -61.7), (-1, -59.2), (-12.4, -59.2), (-12.4, -34.8), (8.3, -34.8), (8.3, -26.8), (-28.1, -26.8),
           (-28.1, -31.2), (-34.6, -31.2), (-34.6, -7.8), (-43.7, -7.8), (-43.7, -37.2), (-34.6, -37.2), (-34.6, -33.6), (-28.1, -33.6), (-28.1, -34.8),
           (-22.1, -34.8), (-22.1, -59.2), (-36.2, -59.2)]
    # The leaning pavilion with the long low range beside it.
    mark = ['..##.......',
            '..##.......',
            '.####......',
            '.####.####.',
            '.####.#####',
            '.##########',
            '######.#.#.',
            '###########',
            '##..##.#.#.',
            '##..##.#.#.']
    return {'o': [s.ring(old)], 'p': p, 'v': 25, 'g': mark}
