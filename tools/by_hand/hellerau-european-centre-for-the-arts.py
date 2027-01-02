"""HELLERAU - European Centre for the Arts, Karl-Liebknecht-Strasse 56, Dresden: the Festspielhaus alone, a tall gabled
hall with a portico of four square pillars between corner piers at both ends, and lower hipped ranges round two
inner courts. The east and west wings and the gate houses round the forecourt are buildings of their own and are left out.

Sources: OpenStreetMap relation 545035 and its parts (walls, ridges, pillars, dormers, terrace); the 1 m surface
model, LoD2 model and aerial of the state of Saxony; photographs in the record's folder of the south front, obliquely from
the south-west, and from the air.

Measured above the forecourt (0.5 m above the reader's zero): ridge of the hall 23.1 m (OpenStreetMap gives 23.05), its
eaves 15.1; ridge of the lower ranges 13.3, their outer eaves about 8.4 and inner eaves 11.0 to 11.7; the filled-in courts
6.6 with glass roofs to 7.4; flat link at the back 8.7; porches at the sides 4.9; terrace 0.5. Read from the photographs:
height of the pillars, 13.6 m, against the eaves. The dormers stand where they are mapped; their height is estimated from
single points of the surface model.

`along` runs east with the south front (bearing 97); `out` runs south, to the forecourt.
"""


def plane(h, s, pts, low, high, fall):
    """A roof plane over a piece of ground: `low` to `high` metres, falling towards the compass bearing `fall`."""
    q = h.part(s.ring(pts), 0, high, round(high - low, 2), "skillion")
    q[5] = fall % 360
    return q


def draw(h):
    s = h.site(97, 51.11385, 13.75312)
    N, S, W, E = 7, 187, 277, 97
    m = -0.25                      # the axis of the hall
    parts = [
        plane(h, s, [(-9.4, -27.4), (m, -27.4), (m, 21.2), (-9.4, 21.2)], 15.1, 23.1, W),
        plane(h, s, [(8.9, -27.4), (m, -27.4), (m, 21.2), (8.9, 21.2)], 15.1, 23.1, E),
    ]
    for o0, o1, p0, p1 in ((21.2, 24.3, 22.9, 24.1), (-30.6, -27.4, -30.4, -29.2)):        # the two porticoes
        for a, f in ((-9.4, W), (8.9, E)):
            q = plane(h, s, [(a, o0), (m, o0), (m, o1), (a, o1)], 15.1, 23.1, f)
            q[1] = 13.6
            parts.append(q)
        parts += [h.part(s.box(-9.4, -7.3, o0, o1), 0, 13.6), h.part(s.box(6.8, 8.9, o0, o1), 0, 13.6)]
        parts += [h.part(s.box(a - 0.5, a + 0.5, p0, p1), 0, 13.6) for a in (-4.8, -1.8, 1.3, 4.3)]
    for k, out, back in ((-1, W, E), (1, E, W)):                                          # the lower ranges, west and east
        x = lambda a: round(m + k * a, 2)
        A, B, C, D = x(26.7), x(21.1), x(17.3), x(9.15)
        parts += [
            plane(h, s, [(A, -26.9), (B, -21), (B, 14.5), (A, 20.1)], 8.4, 13.3, out),
            plane(h, s, [(B, -21), (C, -18.7), (C, 7.8), (B, 14.5)], 11.7, 13.3, back),
            plane(h, s, [(A, 20.1), (B, 14.5), (D, 14.5), (D, 20.1)], 8.4, 13.3, S),
            plane(h, s, [(B, 14.5), (C, 7.8), (D, 7.8), (D, 14.5)], 11.0, 13.3, N),
            plane(h, s, [(A, -26.9), (B, -21), (D, -21), (D, -26.9)], 8.4, 13.3, N),
            plane(h, s, [(B, -21), (C, -18.7), (C, -16), (D, -16), (D, -21)], 9.6, 13.3, S),
            h.part(s.ring([(C, -16), (D, -16), (D, -11), (C, -11)]), 0, 8.7),
            h.part(s.ring([(C, -11), (D, -11), (D, 7.8), (C, 7.8)]), 0, 6.6),
            h.part(s.ring([(x(16.1), -9.8), (x(10.9), -9.8), (x(10.9), 2.3), (x(16.1), 2.3)]), 6.6, 7.4),
            h.part(s.ring([(A, -8.8), (x(31.4), -8.8), (x(31.4), -1.7), (A, -1.7)]), 0, 4.9),
        ]
        box = lambda a0, a1, o0, o1, z0, z1: h.part(s.ring([(x(a0), o0), (x(a1), o0), (x(a1), o1), (x(a0), o1)]), z0, z1)
        parts += [box(23.3, 25.9, o - 0.75, o + 0.75, 9.3, 11.3) for o in (-20.8, -10.1, -6.7, -3.2, 0.2, 3.7, 14.2)]
        parts += [box(a - 0.65, a + 0.65, 16.7, 19.3, 9.3, 11.3) for a in (13.5, 17.1)]
        parts += [box(a - 0.65, a + 0.65, -26.1, -23.5, 9.3, 11.3) for a in (12.3, 16.2, 20.0)]
        parts += [box(6.0, 8.7, o - 0.65, o + 0.65, 15.4, 17.9) for o in (-16.6, -7.5, 1.1, 9.6)]
    parts += [h.part(s.box(-14.5, 13.8, 24.3, 36.6), 0, 0.5), h.part(s.box(-9.2, 8.3, 24.3, 26.0), 0, 0.75)]
    ring = [(-9.4, -30.6), (8.9, -30.6), (8.9, -26.9), (26.45, -26.9), (26.45, -8.8), (31.15, -8.8), (31.15, -1.7), (26.45, -1.7),
            (26.45, 20.1), (13.8, 20.1), (13.8, 36.6), (-14.5, 36.6), (-14.5, 20.1), (-26.95, 20.1), (-26.95, -1.7), (-31.65, -1.7),
            (-31.65, -8.8), (-26.95, -8.8), (-26.95, -26.9), (-9.4, -26.9)]
    return {'o': [s.ring(ring)], 'p': parts, 'v': 7,
            'g': ['.....#.....', '....###....', '...#####...', '..#######..', '..#.#.#.#..', '###.#.#.###', '###.#.#.###', '###.#.#.###', '###.#.#.###']}
