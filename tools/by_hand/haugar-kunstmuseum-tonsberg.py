"""Haugar kunstmuseum, Tønsberg: a brick building of two storeys on a hilltop, three equal wings round a court open to the north-west, under steep tiled
roofs with hipped ends; a long dormer over the entrance, a many-sided bay at the south corner.

Plan: OpenStreetMap's outline (way 199812913), which the lidar follows within about half a metre. Heights: Norway's national 1 m lidar, above the paving
of the court (30.1 m above sea): eaves 9.9 m, ridges 15.1 on all three wings, foot of the dormer's roof 11.9, low terrace behind 1.1. Photographs from
the court and from the air show the same roofs.
Outside the court the hill falls about 2.7 m, so the outer walls are that much taller than drawn.
Estimated: the slope of the porch roof (measured about 4.8 m at its middle). Left out: chimneys, the court wall and gate.

`along` runs north-east (bearing 46.2) with the entrance wing, `out` south-east, away from the court.
"""
import math

B, E, R = 46.2, 9.9, 15.1


def draw(h):
    s = h.site(B, 59.267647, 10.412166)
    p = []

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)
    plan = [(-15.9, -10.8), (-17.7, -12.7), (-17.7, -29.7), (-30.2, -29.7), (-30.4, -5.8), (-32, -4.3), (-32, 0), (-29, 3.2), (-24.5, 3.2), (-22, .8),
            (24, 1), (24.1, -29.4), (11.6, -29.4), (11.6, -12.6), (9.7, -10.7)]
    wall(plan, E)
    w, m, e = -23.9, -4.7, 17.9         # the ridges of the west, entrance and east wings
    # entrance wing
    plane([(-17.7, -10.7), (11.6, -10.7), (e, m), (w, m)], E, R, 0, -1)
    plane([(-22, .9), (w, m), (e, m), (24, .9)], E, R, 0, 1)
    # west wing
    plane([(-30.3, -29.7), (w, -22.9), (w, m), (-30.3, -5.8)], E, R, -1, 0)
    plane([(-17.7, -29.7), (-17.7, -10.7), (w, m), (w, -22.9)], E, R, 1, 0)
    plane([(-30.3, -29.7), (-17.7, -29.7), (w, -22.9)], E, R, 0, -1)
    # east wing
    plane([(11.6, -29.4), (e, -22.9), (e, m), (11.6, -10.7)], E, R, -1, 0)
    plane([(24.1, -29.4), (24, .9), (e, m), (e, -22.9)], E, R, 1, 0)
    plane([(11.6, -29.4), (24.1, -29.4), (e, -22.9)], E, R, 0, -1)
    # the bay at the south corner: its slopes meet where the two ridges do
    bay = [(-30.4, -5.8), (-32, -4.3), (-32, 0), (-29, 3.2), (-24.5, 3.2), (-22, .8)]
    for (a0, o0), (a1, o1) in zip(bay, bay[1:]):
        a, o = o1 - o0, a0 - a1         # square to the eaves
        if a * (a0 - w) + o * (o0 - m) < 0:
            a, o = -a, -o
        plane([(a0, o0), (a1, o1), (w, m)], E, R, a, o)
    # dormer over the entrance, porch, terrace behind
    d = [(-9, -9.4), (2.4, -9.4), (2.4, m), (-9, m)]
    wall(d, 11.9, E)
    plane(d, 11.9, R - .05, 0, -1)
    porch = [(-6.4, -13.3), (.4, -13.3), (.4, -10.7), (-6.4, -10.7)]
    wall(porch, 4.5)
    plane(porch, 4.5, 5.3, 0, -1)
    wall([(12.2, 1), (21.4, 1), (21.3, 5.8), (12.2, 5.7)], 1.1)
    return {'o': [s.ring(plan)], 'p': p, 'v': 122,
            'g': ['.#.......#.',
                  '###########',
                  '###########',
                  '####.#.####',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.###.#.#',
                  '#.#.#.#.#.#',
                  '#####.#####']}
