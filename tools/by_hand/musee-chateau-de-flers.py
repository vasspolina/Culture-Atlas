"""Château de Flers, Villeneuve-d'Ascq: a moated brick manor with stepped gables.

A low range with a steep tiled roof lies along the moat between two tall square pavilions. In its middle, over the bridge,
stands a narrow gatehouse with the slots of a drawbridge, under a stepped gable like those of the pavilions. Behind the
western pavilion a wing runs back along the court, high at first and then low; the other sides of the court are open.

Measured: the outline from OpenStreetMap (French cadastre); the heights of the ridges from IGN's open lidar surface model
(LiDAR HD, height above ground). Seen in photographs: the gate front and the view from the west corner (both Wikimedia
Commons), and the roofs from above on IGN's aerial photograph.
Estimated: the eaves and the steps of the gables, read off the photographs. The bridge is left out.

`along` runs along the gate front to the east-north-east; `out` runs into the court, to the south-south-east.
"""


def draw(h):
    s = h.site(77.7, 50.635833333, 3.132777777)
    part = h.part
    p = [
        # The low ranges either side of the gate.
        part(s.box(-1.5, 9.4, -13.0, -6.5), 0, 10.3, 5.0, 'gabled'),
        part(s.box(12.8, 22.1, -13.0, -6.6), 0, 10.3, 5.0, 'gabled'),
        # The gatehouse.
        part(s.box(9.4, 12.8, -13.3, -6.5), 0, 12.4, 2.6, 'gabled'),
        # The wing along the court.
        part(s.box(-8.3, -1.4, -6.4, 0.4), 0, 8.0),
        part(s.box(-8.3, -1.4, -8.5, 0.45), 8.0, 12.5, 4.4, 'gabled'),
        part(s.box(-8.2, -1.4, 0.4, 14.6), 0, 10.4, 4.9, 'gabled'),
    ]
    # The pavilions, their ridges running back from the gable on the moat.
    for a0, a1 in ((-9.4, -1.6), (22.1, 30.0)):
        p += [part(s.box(a0, a1, -13.8, -6.4), 0, 10.1), part(s.box(a0, a1, -14.0, -5.6), 10.1, 16.0, 5.9, 'gabled')]
    # A stepped gable: a thin wall in front of the roof, narrowing upwards.
    def steps(mid, half, o0, o1, base, top, n):
        for i in range(n):
            w = half * (1 - i / n)
            p.append(part(s.box(mid - w, mid + w, o0, o1), base + (top - base) * i / n, base + (top - base) * (i + 1) / n))
    steps(-5.5, 3.95, -14.2, -13.6, 9.9, 17.2, 6)
    steps(26.05, 3.95, -14.2, -13.6, 9.9, 17.2, 6)
    steps(11.1, 1.75, -13.5, -13.0, 9.6, 13.6, 4)
    o = s.ring([(-1.4, 14.5), (-1.3, -6.5), (30.0, -6.6), (30.1, -13.9), (22.1, -13.9), (22.1, -13.0), (-1.5, -13.0), (-1.7, -14.0),
                (-9.4, -13.9), (-9.4, -6.3), (-8.3, -6.3), (-8.2, 14.6)])
    # Its mark: the stepped gables of the pavilions, the gatehouse between them.
    mark = ['.#.......#.',
            '.#.......#.',
            '###..#..###',
            '###..#..###',
            '###.###.###',
            '###########',
            '#.#######.#',
            '#.###.###.#',
            '#####.#####']
    # Over the bridge, to the gate.
    return {'o': [o], 'p': p, 'v': 168, 'g': mark}
