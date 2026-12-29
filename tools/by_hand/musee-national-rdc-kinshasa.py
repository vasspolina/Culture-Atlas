"""Musee national de la Republique democratique du Congo, Kinshasa: brick boxes on a glazed ground floor behind a walled forecourt.

Junglim Architecture, designed 2015, completed 2019 (junglim.com, whose photographs show the front, the covered walk, the
lanterns and the pool court). Plan traced from the Esri satellite view at 0.2 m to the pixel; OpenStreetMap's outline agrees
within 3 m but has no parts. Estimated: the heights. The front box's 12 m is scaled from its 25 m width in the straight-on
photograph, which also gives the 3.8 m ground floor and the low lantern; the two tall lanterns at the back (18.5 m), the pool
court's north range and the west hall are judged by eye. Corners are given
as pixels of the satellite picture and squared to the building's own axis: `along` runs east-north-east with the front, `out`
runs towards the boulevard.
"""


def draw(h):
    east = h.site(90, -4.3352778, 15.2994366)
    s = h.site(74.3, -4.3352778, 15.2994366)
    of = lambda x, y: s.of(east.at((x - 500) * 0.2, (y - 500) * 0.2))

    def px(*q):
        """A ring from pixels; four corners are squared to the axis."""
        r = [of(x, y) for x, y in q]
        if len(r) != 4:
            return s.ring(r)
        a, o = sorted(c[0] for c in r), sorted(c[1] for c in r)
        return s.box((a[0] + a[1]) / 2, (a[2] + a[3]) / 2, (o[0] + o[1]) / 2, (o[2] + o[3]) / 2)

    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    def mix(q, m):
        """A quadrilateral drawn in towards its middle by m pixels."""
        cx, cy = sum(a for a, _ in q) / 4, sum(b for _, b in q) / 4
        r = []
        for x, y in q:
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            r.append((x + (cx - x) * m / d, y + (cy - y) * m / d))
        return r

    # The two brick boxes on the forecourt, each on a set-back glazed floor, with a low lantern on top.
    for q in ([(560, 448), (678, 404), (695, 466), (573, 503)], [(332, 514), (448, 480), (466, 536), (346, 566)]):
        add(px(*mix(q, 12)), 0, 3.8)
        add(px(*q), 3.8, 12.0)
        add(px(*mix(q, 26)), 12.0, 13.2)
        add(px(*mix(q, 20)), 13.2, 13.8)
    # The grey galleries across the middle, and the narrow range between the pool court and the front.
    add(px((430, 432), (656, 360), (672, 412), (446, 478)), 0, 11.6)
    add(px((292, 503), (440, 466), (446, 482), (296, 518)), 0, 11.6)
    # The back: the box under the two tall flared lanterns, the lower link west of it.
    add(px((490, 350), (680, 286), (697, 352), (505, 402)), 0, 12.0)
    for q in ([(534, 338), (602, 316), (613, 366), (546, 388)], [(606, 314), (672, 294), (685, 348), (617, 364)]):
        add(px(*mix(q, 6)), 12.0, 14.0)
        add(px(*mix(q, 11)), 14.0, 16.0)
        add(px(*mix(q, 16)), 16.0, 17.8)
        add(px(*mix(q, 6)), 17.8, 18.5)
    # The box east of the pool court, and the range along its north side.
    add(px((408, 352), (456, 338), (470, 394), (428, 430)), 0, 12.0)
    add(px((262, 386), (398, 350), (408, 392), (276, 424)), 0, 10.5)
    add(px((266, 420), (278, 418), (300, 505), (290, 508)), 0, 10.5)
    # The hall to the west, two long slopes.
    add(px((184, 452), (274, 428), (314, 578), (226, 598)), 0, 8.5, 2.0, 'gabled')
    # The covered walk round the forecourt: a brick screen outside, a flat roof on it.
    walk = [((318, 570), (341, 563), (380, 683), (357, 690)), ((357, 690), (351, 666), (528, 620), (534, 644)),
            ((572, 606), (578, 630), (760, 577), (754, 553)), ((676, 360), (697, 352), (760, 577), (730, 565))]
    for q in walk:
        add(px(*q), 4.2, 4.8)
    for q in (((318, 570), (321, 569), (360, 688), (357, 690)), ((357, 690), (356, 687), (533, 641), (534, 644)),
              ((577, 627), (578, 630), (760, 577), (759, 574)), ((694, 353), (697, 352), (760, 577), (757, 578))):
        add(px(*q), 0, 4.2)
    # The walk up the middle to the door, a ridged roof on two rows of columns.
    add(px((490, 472), (532, 462), (584, 668), (548, 678)), 4.6, 6.8, 1.8, 'gabled')
    for i in range(7):
        f = 0.06 + 0.88 * i / 6
        for x0, y0, x1, y1 in ((499, 472, 554, 672), (526, 465, 577, 666)):
            x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
            add(px((x - 2, y - 2), (x + 2, y - 2), (x + 2, y + 2), (x - 2, y + 2)), 0, 4.6)
    outline = [px((184, 452), (262, 386), (408, 350), (456, 338), (490, 350), (680, 286), (697, 352), (760, 577), (578, 630), (584, 668),
                  (548, 678), (534, 644), (357, 690), (318, 578), (226, 598))]
    # Its mark: the brick box on its columns under the low lantern.
    mark = ['...#####...',
            '...........',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.###.##.##.',
            '.#########.',
            '..#..#..#..',
            '###..#..###',
            '#.#..#..#.#']
    # From the boulevard, over the forecourt.
    return {'o': outline, 'p': p, 'v': 344, 'g': mark}
