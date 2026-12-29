"""RAF Museum Midlands, Cosford: the National Cold War Exhibition hall, the visitor centre and the museum's three hangars.

The Cold War hall is by Feilden Clegg Bradley Studios, opened in 2007: two curved triangles set back to back on a straight
spine wall (architect's description).
Measured: outlines from OpenStreetMap (ways 57044679, 57044786, 57044788, 57044998, 1392177991); every roof surface,
ridge and eave from the Environment Agency's open 1 m lidar (first return), shifted 2 m east and 2 m north onto the map.
Each building is measured from its own ground. The Cold War hall counts from the yard at its north-west entrance (89.6 m
above sea), where the spine wall is 26 m high; the ground falls 4 m to the south-east end, where it stands 30 m high.
Seen in photographs: both ends of the hall, two views of it from the air, the visitor centre's front and side, the doors
of all three hangars, and the whole site from the air.
Estimated: the curve of the hall between the measured points, and the low link between hangars 2 and 3 (3.5 m).
Left out: the ladder and rail on the spine wall, the aircraft outside, and the other buildings of the RAF station.
Four frames are used, one along each building's own walls.
"""
import math


def draw(h):
    P = h.part
    p = []

    def plane(s, pts, base=0.0):
        """A part whose top is the plane through its corners (a, o, z): exact for three corners, close for four."""
        (a0, o0, z0), (a1, o1, z1), (a2, o2, z2) = pts[:3]
        d = (a1 - a0) * (o2 - o0) - (a2 - a0) * (o1 - o0)
        ga = ((z1 - z0) * (o2 - o0) - (z2 - z0) * (o1 - o0)) / d
        go = ((a1 - a0) * (z2 - z0) - (a2 - a0) * (z1 - z0)) / d
        zs = [z0 + ga * (a - a0) + go * (o - o0) for a, o, _ in pts]
        e, n = -(ga * s.u[0] + go * s.v[0]), -(ga * s.u[1] + go * s.v[1])      # the way it falls
        q = P(s.ring([(a, o) for a, o, _ in pts]), base, round(max(zs), 2), round(max(zs) - min(zs), 2), 'skillion')
        q[5] = round(math.degrees(math.atan2(e, n)) % 360, 1)
        p.append(q)

    def ridge(s, a0, a1, o0, o1, eave, top, along=True):
        q = P(s.box(a0, a1, o0, o1), 0, top, round(top - eave, 2), 'gabled')
        b = math.degrees(math.atan2(s.u[0], s.u[1]))
        q[5] = round((b + (90 if along else 0)) % 360, 1)
        p.append(q)
    box = lambda s, a0, a1, o0, o1, b, t: p.append(P(s.box(a0, a1, o0, o1), b, t))

    # the Cold War hall: spine wall, then on each side a curved surface laid out in triangles.
    # Sections across it: (along at the spine, along, out, height at the bend, along, out, height at the low edge)
    c = h.site(134.3, 52.644337, -2.315387)
    box(c, -37, 67.5, -2.2, 0, 0, 26.1)
    box(c, -67.5, 37, 0, 2.2, 0, 26.1)
    sect = [(-21.5, -21.5, -6, 14.6, -21.5, -12.6, 1.6), (-16, -16, -7.5, 14.3, -16, -16, 1.2), (0, 0, -10, 16.3, 0, -25.6, 1.0),
            (16, 16, -14, 16.3, 16, -35.2, 1.6), (36, 36, -18, 17.6, 36, -47.1, 3.4), (50.8, 51, -22, 17.5, 50.8, -55.9, 4.7),
            (67.5, 64.4, -26, 17.7, 59.5, -61.3, 5.2)]
    for k in (1, -1):
        for A, B in zip(sect, sect[1:]):
            t = [(k * v[0], -2.2 * k, 26.1) for v in (A, B)]
            m = [(k * v[1], k * v[2], v[3]) for v in (A, B)]
            e = [(k * v[4], k * v[5], v[6]) for v in (A, B)]
            plane(c, [t[0], t[1], m[1]])
            plane(c, [t[0], m[1], m[0]])
            plane(c, [m[0], m[1], e[1]])
            plane(c, [m[0], e[1], e[0]])

    # hangars 2 and 3, side by side
    g = h.site(123.6, 52.64484, -2.317337)
    ridge(g, -32, 38.8, 5, 41.5, 9.0, 15.8)
    ridge(g, -34.2, 34.6, -40.6, -2, 8.8, 15.8)
    box(g, -12.8, 1.6, -46.6, -40.6, 0, 3.4)
    box(g, -8.5, 34.5, -2, 5, 0, 3.5)

    # hangar 1: twelve ridges side by side, lean-tos on both long sides
    f = h.site(42.6, 52.643385, -2.313755)
    for i in range(12):
        ridge(f, -42.6 + 7.65 * i, -42.6 + 7.65 * (i + 1), -23.6, 23.2, 12.6, 14.8, False)
    box(f, -43.4, 49.2, -27.9, -23.6, 0, 3.3)
    box(f, -43.4, 49.2, 23.2, 29, 0, 3.4)

    # visitor centre: roofs that rise to a glass front, a pointed glass spine through the middle
    v = h.site(112.9, 52.645361, -2.31562)
    z = lambda a: 4.0 + (a + 27.5) * 0.0655
    plane(v, [(-27.5, -19.2, z(-27.5)), (-2.5, -19.2, z(-2.5)), (-27.5, 11, z(-27.5)), (-2.5, 11, z(-2.5))][:2] +
          [(-2.5, 11, z(-2.5)), (-27.5, 11, z(-27.5))])
    plane(v, [(-2.5, -28, z(-2.5)), (17.3, -28, z(17.3)), (17.3, 22, z(17.3)), (-2.5, 22, z(-2.5))])
    box(v, -2.5, 19.9, -30, 24, 6.7, 7.05)
    for o in (-28.8, -20.5, -12.2, 6.5, 14.7, 22.8):
        p.append(P(v.circle(19.2, o, 0.25, 8), 0, 6.7))
    box(v, -16.5, -2.5, -28, -19.2, 0, 2.6)
    for o in (-5.6, 0.6):                                  # the spine's two slopes, rising to the front
        plane(v, [(-27.5, -2.5, 5.7), (20.6, -2.5, 9.5), (20.6, o, 7.3), (-27.5, o, 4.2)])
    box(v, 20.6, 24, -6, 1, 2.7, 3.0)                      # canopy at the door

    o = [c.ring([(-39.6, -2.2), (50.8, -55.9), (59.5, -61.3), (67.5, -2.2), (67.5, 0), (37, 2.2), (-50.8, 55.9), (-59.5, 61.3), (-67.5, 2.2), (-67.5, 0)]),
         g.ring([(38.8, 5), (38.8, 41.5), (-32, 41.5), (-32, 5), (-8.5, 5), (-8.5, -2), (-34.2, -2), (-34.2, -40.6), (-12.8, -40.6), (-12.8, -46.6),
                 (1.6, -46.6), (1.6, -40.6), (34.6, -40.6), (34.6, 5)]),
         f.box(-43.4, 49.2, -27.9, 29),
         v.ring([(-27.5, -19.2), (-16.5, -19.2), (-16.5, -28), (-2.5, -28), (-2.5, -30), (19.9, -30), (19.9, 24), (-2.5, 24), (-2.5, 11), (-27.5, 11)])]
    return {'o': o, 'p': p, 'v': 65,
            'g': ['.....#.....',
                  '.....##....',
                  '.....###...',
                  '....#.###..',
                  '....#.####.',
                  '...##.#####',
                  '..###.#####',
                  '.####.#####',
                  '#####.#####',
                  '#####.#####']}
