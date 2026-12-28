"""Viborg Kunsthal, in the old distillery Braenderigaarden: four white ranges with red tiled roofs round three sides of a cobbled
court. The main house was built in 1734 by Johann Gottfried Hoedrich and was given a storey more in the 19th century (Wikipedia).

The main house stands on the north, two storeys high between two gables. A lower range runs south from it along the road, with
an arched gateway beside the main house, and turns the corner into a small hipped building. On the east stands a deep barn-like
range with half-hipped gables.

Seen in photographs: two drone pictures from the south-east, the court from the south and from inside, the north side and the
north-east corner. Measured: the plan, from OpenStreetMap, checked on dated Esri aerials (within about 1.5 m, by their lean).
Estimated: all heights, scaled on the photographs by the mapped widths, doors and storeys: main eaves 7.2 m and ridge 11.8,
east range 5.5 and 11, road range 3.8 and 8, corner building 3 and 7.2. The ground is drawn level; it falls slightly to the east.
Left out: dormers, chimneys, the terrace on the north side, the garden wall with its tiles.

`along` runs north (bearing 0), `out` runs east from the road.
"""


def draw(h):
    s = h.site(0, 56.4497, 9.4157)
    r, part = s.ring, h.part
    main = [(24.4, -18.2), (33.3, -18.0), (32.7, 14.2), (24.1, 14.2)]
    east = [(12.2, 14.2), (32.7, 14.4), (32.5, 25.0), (12.0, 24.7)]
    road = [(-8.1, -18.3), (24.4, -18.2), (24.4, -10.9), (-8.3, -11.1)]
    corner = [(-8.3, -11.6), (-0.6, -11.1), (-0.7, 3.7), (-8.5, 3.6)]
    # the roof of the east range: gable walls up to HIP, then a hip running t back to the ridge
    a0, a1, o0, o1, HIP, t = 12.1, 32.6, 14.3, 24.9, 7.9, 2.2
    m, w = (o0 + o1) / 2, (o1 - o0) / 2 * 2.4 / 5.5

    def slope(pts, base, top, fall):
        q = part(r(pts), base, top, top - base, 'skillion')
        q[5] = fall
        return q

    p = [part(r(main), 0, 11.8, 4.6, 'gabled'),
         part(r(east), 0, 5.5), part(s.box(a0 + t, a1 - t, o0, o1), 5.5, 11.0, 5.5, 'gabled'),
         # the range on the road: walls on both sides of the gateway, the roof running over it
         part(r([(-8.1, -18.3), (20.2, -18.2), (20.2, -10.9), (-8.3, -11.1)]), 0, 3.0),
         part(r([(23.8, -18.2), (24.4, -18.2), (24.4, -10.9), (23.8, -10.9)]), 0, 3.0),
         part(r(road), 3.0, 8.0, 4.2, 'gabled'),
         part(r(corner), 0, 7.2, 4.2, 'hipped'),
         # the steps to the door in the court
         part(s.box(22.9, 24.4, 1.4, 3.4), 0, 0.5), part(s.box(23.4, 24.4, 1.6, 3.2), 0, 1.0)]
    for x, y, fall in ((a0, a0 + t, 180), (a1, a1 - t, 0)):
        p += [part(r([(x, o0 + w), (y, o0 + w), (y, o1 - w), (x, o1 - w)]), 5.5, HIP),
              slope([(x, o0), (y, o0), (y, o0 + w), (x, o0 + w)], 5.5, HIP, 270),
              slope([(x, o1), (y, o1), (y, o1 - w), (x, o1 - w)], 5.5, HIP, 90),
              slope([(x, o0 + w), (y, o0 + w), (y, m)], HIP, 11.0, 270),
              slope([(x, o1 - w), (y, o1 - w), (y, m)], HIP, 11.0, 90),
              slope([(x, o0 + w), (x, o1 - w), (y, m)], HIP, 11.0, fall)]
    o = [r([(-8.1, -18.3), (33.3, -18.0), (32.5, 25.0), (12.0, 24.7), (12.2, 14.2), (24.1, 14.2), (24.4, -10.9), (-0.6, -11.1), (-0.7, 3.7),
            (-8.5, 3.6)])]
    # Its mark: the half-hipped gable of the east range, with the lower roofs of the court beside it.
    mark = ['.......#...',
            '......###..',
            '.#...#####.',
            '######...##',
            '#####.#.#.#',
            '#.#.#.....#',
            '#####.#.#.#',
            '#...#.....#',
            '#...#.###.#',
            '#...#.###.#',
            '###########']
    # Into the open side of the court, from the south-east.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
