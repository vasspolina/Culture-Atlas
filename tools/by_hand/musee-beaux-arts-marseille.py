"""Musée des Beaux-Arts de Marseille: the Palais Longchamp.

The museum has the left-hand wing of the palace, as seen from the city. The palace is one composition, so it is drawn whole:
the water tower with its great arch in the middle, a curved open colonnade to either side ending in a small belvedere, and
two matching wings, the right-hand one the natural history museum. Built 1862 to 1869 (Marseille tourist office).

Measured: the outlines from OpenStreetMap (French cadastre); every height from IGN's open lidar models (LiDAR HD, surface
and terrain, half-metre cells). The palace is built against a hill: the park behind lies 12 m above the court in front. The
map's ground is flat, so all heights here are above the court, and the colonnade stands on the 12.3 m wall it really has on
that side. Seen in photographs: the front from the basin by day (Marseille tourist office) and night (Wikimedia Commons), the
water tower from the park (Wikimedia Commons), the whole from above on IGN's aerial photograph. Estimated: the number and
thickness of the columns, the openings in the belvederes and the great arch, the cascade as three steps.

`along` runs along the front from the fine arts wing to the natural history wing (south-east); `out` runs down towards the
city (south-west). The frame starts at the middle of the water tower.
"""
import math


def draw(h):
    s = h.site(147.2, 43.304299, 5.394547)
    part = h.part
    p, o = [], []

    for m in (-1, 1):
        def box(a0, a1, o0, o1):
            return s.box(min(m * a0, m * a1), max(m * a0, m * a1), o0, o1)
        # A wing: the tall block to the city, the one to the park, the long top-lit hall between, lower rooms to the court.
        p.append(part(box(39.6, 67.7, 41, 53), 0, 28.4, 3.4, 'hipped'))
        p.append(part(box(40, 67.7, -9, 3.6), 0, 27.1, 1.9, 'hipped'))
        p.append(part(box(48, 60.5, 3.6, 41), 0, 27.5, 2.2, 'gabled'))
        p.append(part(box(39.9, 48, 28, 41), 0, 21.4))
        p.append(part(box(39.9, 48, 3.6, 16.5), 0, 21.4))
        p.append(part(box(35, 48, 16.5, 28), 0, 22.6))
        # The belvedere: open arches on the upper floor, a stepped top.
        p.append(part(box(28.8, 35, 16.9, 27.3), 0, 12.3))
        for a0, a1 in ((28.8, 30.6), (33.2, 35)):
            for o0, o1 in ((16.9, 19.6), (24.6, 27.3)):
                p.append(part(box(a0, a1, o0, o1), 12.3, 19))
        p.append(part(box(28.8, 35, 16.9, 27.3), 19, 22.5))
        p.append(part(box(29.4, 35, 17.8, 26.5), 22.5, 25.6))
        p.append(part(box(30.6, 34.4, 19.6, 24.6), 25.6, 28.3))
        # The colonnade: a retaining wall, two rows of columns, the entablature.
        c = 13.6
        d0, d1 = (-90, -9.5) if m > 0 else (-170.5, -90)
        p.append(part(s.arc(m * c, 19.8, 16, 21.2, d0, d1), 0, 12.3))
        p.append(part(s.arc(m * c, 19.8, 16, 21.2, d0, d1), 18.6, 21.0))
        for r in (16.7, 20.5):
            for i in range(8):
                t = math.radians(-85 + i * 10.2)
                p.append(part(s.circle(m * (c + r * math.cos(t)), 19.8 + r * math.sin(t), 0.55, 6), 12.3, 18.6))
        # The side bay between colonnade and water tower.
        p.append(part(box(8.3, 14.3, -6.6, 4), 0, 21.0))
        # A pier of the great arch.
        p.append(part(box(4.4, 8.3, -6.4, 6), 12.3, 24))
        o.append(s.ring([(m * a, b) for a, b in ((39.6, 53), (67.7, 53), (67.7, 41), (60.5, 41), (60.5, 3.6), (67.7, 3.6), (67.7, -9),
                                                 (40, -9), (40, 16.9), (28.8, 16.9), (28.8, 27.5), (39.7, 27.5))]))

    # The water tower: its base, the wall over the arch, the stepped top that leans to the front.
    p.append(part(s.box(-8.3, 8.3, -10, 6), 0, 12.3))
    p.append(part(s.box(-8.3, 8.3, -6.4, 6), 24, 27.3))
    for half, o0, o1, base, top in ((8.3, -3.5, 7, 27.3, 29.8), (7, -2.6, 6.3, 29.8, 31.5), (5.7, -1.4, 5.6, 31.5, 33.6),
                                    (4.7, -0.5, 4.7, 33.6, 36), (3.5, 0.4, 3.7, 36, 38.3)):
        p.append(part(s.box(-half, half, o0, o1), base, top))
    # The cascade under the arch.
    for half, o0, o1, top in ((4.2, 6, 9, 11), (6, 9, 12.5, 7.5), (8, 12.5, 16, 3)):
        p.append(part(s.box(-half, half, o0, o1), 0, top))

    ends = [(-14, -6.6), (14.3, -6.6), (14.3, -1.4)]
    turn = [(13.6 + 21.2 * math.cos(math.radians(t)), 19.8 + 21.2 * math.sin(math.radians(t))) for t in range(-80, -9, 10)]
    back = [(13.6 + 16 * math.cos(math.radians(t)), 19.8 + 16 * math.sin(math.radians(t))) for t in range(-10, -91, -10)]
    half = turn + back + [(8, 6)]
    o.append(s.ring(ends + half + [(-a, b) for a, b in reversed(half)] + [(-14, -1.4)]))

    # Its mark: the arch of the water tower between the colonnades and the two wings.
    mark = ['.....#.....',
            '....###....',
            '##.#####.##',
            '##.##.##.##',
            '#####.#####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '##..###..##']
    # From the basin below, up at the front.
    return {'o': o, 'p': p, 'v': 57, 'g': mark}
