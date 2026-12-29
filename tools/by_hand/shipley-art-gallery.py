"""Shipley Art Gallery, Prince Consort Road, Gateshead: a stone-fronted gallery with a columned porch between two piers,
low curved front rooms on both sides, and three top-lit gallery blocks behind. The whole building is the gallery's.

Measured: every height and the plan of the roofs, from the Environment Agency's open 1 m lidar (first return), counted from
the pavement at the porch (81.5 m above sea) and moved about 1 m onto the OpenStreetMap outline (way 60671882). The ground
behind lies 2.5 m lower than the street; the model stands on one level.
Seen in photographs: the front, square on and from both sides, and the curved walls where the porch meets the front rooms.
Estimated from those: the opening (5.6 m high), its floor and steps, the recess behind the columns, and how far the
curved walls swell. The statues on the piers, the balustrades and the railings are left out.
`along` runs at 132.8 degrees (south-east along the front), `out` at 222.8 degrees (away from the street).
"""


def draw(h):
    s = h.site(132.8, 54.949938, -1.600595)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def fall(q, bearing):     # the way the roof falls, square to its ridge
        q[5] = bearing
        return q
    p = [
        # the porch: two piers, four columns, the entablature and the low roof behind it
        B(-5.2, -2.3, -27, -22, 0, 7.6),
        B(6.6, 9.4, -27, -22, 0, 7.6),
        B(-4.8, -2.7, -26.6, -24.4, 7.6, 8.6),
        B(7, 9.0, -26.6, -24.4, 7.6, 8.6),
        B(-2.3, 6.6, -26.8, -22, 5.6, 7.4),
        B(-2.3, 6.6, -23.6, -22, 0.8, 5.6),
        B(-2.3, 6.6, -27, -22, 0, 0.8),
        B(-3.2, 7.4, -28.2, -27, 0, 0.4),
        B(-5.2, 9.4, -22, -19.8, 0, 7.2),
        B(-4.6, 8.8, -24.2, -20.4, 7.2, 8.0, 0.8, 'hipped'),
        B(-4.4, 8.8, -19.8, -15, 0, 6.1),
        # the low front rooms with their shallow roofs, and the curved walls beside the porch
        fall(B(-14.4, -4.4, -20.6, -14.6, 0, 6.1, 1.2, 'gabled'), 222.8),
        fall(B(8.8, 18.6, -20.4, -14.6, 0, 6.1, 1.2, 'gabled'), 222.8),
        B(-13, -5.6, -14.6, -12, 0, 4.3),
        B(9.2, 16.2, -14.6, -12, 0, 4.4),
        P(s.arc(-5.2, -20.6, 0.05, 3.2, 180, 270, 8), 0, 4.9),
        P(s.arc(9.4, -20.4, 0.05, 2.6, 270, 360, 8), 0, 4.9),
        # the tall middle gallery
        B(-6, 9.4, -15.2, 11.2, 0, 11.7),
        B(-5, 8.4, -12.6, 9.6, 11.7, 14.3, 2.6, 'hipped'),
        # the low range behind and the terrace over the basement
        B(-15.6, -6, 7.7, 10.8, 0, 6.5),
        B(-19, -6.4, 7.7, 16.4, 0, 0.3),
    ]
    p += [P(s.circle(a, -26.1, 0.4, 12), 0.8, 5.6) for a in (-1.7, 0.8, 3.5, 6.0)]
    # the side galleries: two roofs each, hipped at the outer end and running in against the middle
    for a0, a1, i0, i1 in ((-19.6, -6, -19.6, 0), (9.4, 22.4, 3.4, 22.4)):
        for o0, o1 in ((-12.2, -1.8), (-1.8, 7.7)):
            p.append(B(i0, i1, o0, o1, 0, 10.6, 1.8, 'hipped'))
    outer = [(-19.6, -12.2), (-13, -12.2), (-13, -14.6), (-14.4, -14.6), (-14.4, -20.6), (-8.4, -20.6), (-7.5, -22.9), (-5.2, -23.8),
             (-5.2, -27), (-3.2, -27), (-3.2, -28.2), (7.4, -28.2), (7.4, -27), (9.4, -27), (9.4, -23), (11.2, -22.2), (12, -20.4),
             (18.6, -20.4), (18.6, -14.6), (16.2, -14.6), (16.2, -12.2), (22.4, -12.2), (22.4, 7.7), (9.4, 7.7), (9.4, 11.2),
             (-6, 11.2), (-6.4, 11.2), (-6.4, 16.4), (-19, 16.4), (-19, 7.7), (-19.6, 7.7)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 222,
            'g': ['..#.....#..',
                  '..#######..',
                  '..#######..',
                  '..#.#.#.#..',
                  '###.#.#.###',
                  '###.#.#.###',
                  '###.#.#.###',
                  '.#########.']}
