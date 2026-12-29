"""Museo Catedral Vieja (Iglesia del Sagrario), Cuenca, on the east side of Parque Calderon.

Measured: the plan, from OpenStreetMap's outline (29.6 m of front, 52 m deep, with the side chapels behind); Esri World
Imagery shows how it divides into roofs, leaning a few metres east. From photographs (Flickr, the south front, the west
side, the bell tower straight on, and the whole west side from the towers across the square): the high nave with a row of
windows under its tiled roof, the lower aisles behind a balustrade, the gabled front, and the bell tower of three
stages and a small dome in the middle of the long west side, over the side door.
Estimated: all heights, from the doors and people; the east side, seen only from above.
`along` runs north from the south-west corner (bearing 13), `out` runs east.
"""


def draw(h):
    lat, lon = -2.897757, -79.00387
    k = h.site(0, lat, lon).k
    s = h.site(13.1, lat - 22.0 / 111320, lon - 21.8 / k)
    part = h.part
    p = []
    # The nave, its gabled front with shoulders, and the lower bay behind the altar.
    p.append(part(s.box(1.6, 46.0, 8.2, 17.6), 0, 13.2, 2.4, 'gabled'))
    p.append(part(s.box(46.0, 51.8, 8.2, 17.6), 0, 11.8, 2.2, 'gabled'))
    p.append(part(s.box(.4, 1.8, 7.8, 18.0), 0, 11.0))
    for i in range(6):
        d = i * .8
        p.append(part(s.box(.4, 1.6, 8.3 + d, 17.5 - d), 11.0 + i * .5, 11.5 + i * .5))
    p.append(part(s.box(.5, 1.5, 12.2, 13.6), 14.0, 14.8))
    for b in (7.8, 16.8):
        p.append(part(s.box(.4, 1.8, b, b + 1.2), 11.0, 12.6, .6, 'round'))
    p.append(part(s.box(-.1, .8, 9.6, 16.2), 0, 6.8))
    # The west aisle: terrace, balustrade, a strip of tiled roof under the nave windows.
    p.append(part(s.box(.8, 30.9, 0, 8.2), 0, 7.0))
    p.append(part(s.box(.8, 30.9, 4.6, 8.2), 7.0, 8.3))
    p.append(part(s.box(.8, 30.9, 0, .5), 7.0, 8.2))
    p.append(part(s.box(.8, 1.3, 0, 7.8), 7.0, 8.2))
    p.append(part(s.box(.6, 1.6, -.2, .8), 7.0, 9.2))
    # The east aisle and its balustrade on the front.
    p.append(part(s.box(1.3, 17.6, 17.6, 28.8), 0, 7.6))
    p.append(part(s.box(17.6, 51.8, 17.6, 24.0), 0, 8.0))
    p.append(part(s.box(1.8, 51.8, 17.6, 21.0), 7.6, 9.6))
    p.append(part(s.box(.8, 1.4, 18.0, 29.4), 0, 8.2))
    # The chapels at the back: two hipped roofs side by side.
    p.append(part(s.box(17.6, 27.0, 24.0, 34.8), 0, 8.6, 2.0, 'hipped'))
    p.append(part(s.box(27.4, 37.8, 24.0, 35.4), 0, 8.6, 2.0, 'hipped'))
    # The house at the north-west corner.
    p.append(part(s.box(30.9, 51.5, -5.0, 7.0), 0, 8.6, 1.8, 'hipped'))
    p.append(part(s.box(30.9, 31.4, -5.0, 7.0), 0, 7.4))
    # The bell tower: the portal, two open stages with their cornices, the dome and its cross.
    t, b = 22.6, 1.8
    p.append(part(s.box(t - 3.8, t + 3.8, b - 2.8, b + 2.8), 0, 7.0))
    p.append(part(s.box(t - 4.0, t + 4.0, b - 3.0, b + 2.8), 7.0, 7.4))
    p.append(part(s.box(t - 3.6, t + 3.6, b - 2.7, b - 2.4), 7.4, 8.3))
    for z0, z1, r, w in ((7.4, 11.6, 2.4, 1.1), (12.0, 15.0, 1.9, .9)):
        for i in (-1, 1):
            for j in (-1, 1):
                a0, a1 = sorted((i * r, i * (r - w)))
                b0, b1 = sorted((j * r, j * (r - w)))
                p.append(part(s.box(t + a0, t + a1, b + b0, b + b1), z0, z1 - .8))
        p.append(part(s.box(t - r, t + r, b - r, b + r), z1 - .8, z1))
        p.append(part(s.box(t - r - .4, t + r + .4, b - r - .4, b + r + .4), z1, z1 + .4))
    p.append(part(s.circle(t, b, 1.7, 16), 15.4, 17.2, 1.6, 'dome'))
    p.append(part(s.box(t - .12, t + .12, b - .12, b + .12), 17.0, 18.6))
    o = s.ring([(0, 0), (1.75, 29.6), (17.6, 26.8), (17.3, 34.9), (38.0, 35.8), (38.0, 24.1), (52.0, 24.0), (51.5, -4.9),
                (30.8, -5.1), (30.9, 0), (26.4, 0), (26.4, -1.0), (18.8, -1.0), (18.8, 0)])
    mark = ['.#.........',
            '###........',
            '#.#.....#..',
            '###....###.',
            '#.#######.#',
            '###.#.#.###',
            '###########',
            '###########',
            '#.#.#.##.##',
            '#.#####...#']
    return {'o': [o], 'p': p, 'v': 48, 'g': mark}
