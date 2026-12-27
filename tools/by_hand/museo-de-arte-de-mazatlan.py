"""Museo de Arte de Mazatlan: a high one-storey corner house of 1898 round a planted court.

The date is the one the Centro Historico site gives. The outline of the two street ranges is OpenStreetMap's, and Esri's
aerial picture agrees with it to about 1 m. The wing in the court is not mapped: it is read off the aerial picture, and
photographs through the gate show it two storeys high. The front on Venustiano Carranza comes from five photographs: a
wide gate between pilasters, tall barred windows, a cornice, a parapet and a round-topped crest over the gate. No height is
published: the parapet (7.4 m) and crest (8.3 m) follow from the gate's proportions, good to about 1 m. Where the gate
stands along the front is an estimate. The IMPLAN offices at the south end of the same block are left out.

Points are metres east and north of 23.196433, -106.425475.
"""


def draw(h):
    s = h.site(90, 23.196433, -106.425475)
    R = lambda pts: s.ring([(e, -n) for e, n in pts])
    p = []

    def flat(pts, top, base=0):
        p.append(h.part(R(pts), base, top))

    outline = [(-5.9, -25.8), (4.9, -18.2), (-3.8, -5.2), (21.8, 17.4), (13.6, 26.7), (-19.3, -3.4)]
    flat(outline, 6.6)
    # f(t, d): t metres down the Carranza front from the street corner, d metres in from it. g: the same up Sixto Osuna.
    ux, uy = 13.4 / 26.1, -22.4 / 26.1
    f = lambda t, d: (-19.3 + ux * t - uy * d, -3.4 + uy * t + ux * d)
    vx, vy = 32.9 / 44.6, 30.1 / 44.6
    g = lambda t, d: (-19.3 + vx * t + vy * d, -3.4 + vy * t - vx * d)
    # Cornice and parapet on both streets.
    flat([f(26.1, -0.4), f(-0.3, -0.4), f(0.5, 0.2), f(26.1, 0.2)], 6.6, 6.2)
    flat([g(44.6, -0.4), g(-0.3, -0.4), g(0.5, 0.2), g(44.6, 0.2)], 6.6, 6.2)
    flat([f(26.1, 0), f(0, 0), f(0.6, 0.5), f(26.1, 0.5)], 7.4, 6.6)
    flat([g(44.6, 0), g(0, 0), g(0.6, 0.5), g(44.6, 0.5)], 7.4, 6.6)
    # The gate's pilasters, and the crest over them.
    c = 14.0
    for t in (c - 2.5, c + 1.8):
        flat([f(t, -0.3), f(t + 0.7, -0.3), f(t + 0.7, 0), f(t, 0)], 6.2)
    flat([f(c - 2.6, -0.1), f(c + 2.6, -0.1), f(c + 2.6, 0.5), f(c - 2.6, 0.5)], 7.6, 7.4)
    for w, z in ((1.6, 7.9), (1.2, 8.15), (0.7, 8.3)):
        flat([f(c - w, -0.1), f(c + w, -0.1), f(c + w, 0.5), f(c - w, 0.5)], z, 7.6)
    # The two-storey wing in the court.
    wing = [(6.6, 4.7), (12.5, 10.0), (21.0, 1.3), (15.5, -5.0)]
    flat(wing, 7.6)
    mark = ['....###....',
            '...#####...',
            '###########',
            '...........',
            '###########',
            '#.###.###.#',
            '#.##...##.#',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    # Seen from the south-west, across the paved street.
    return {'o': [R(outline), R(wing)], 'p': p, 'v': 60, 'g': mark}
