"""Musée Rath on the Place de Neuve, Geneva: a one-storey temple front with six columns before a plain rectangular block.

Measured: plan and all roof heights from swisstopo's lidar surface and terrain models (2025 and 2021), read against the
swisstopo aerial photograph; the footprint as OpenStreetMap maps it, under a cornice that stands about half a metre out.
The low metal roof is three parallel ridges joined by a cross ridge behind the front. Heights are above the pavement at the
steps; the street along the west side lies about a metre lower. Seen in photographs (Flickr): the front and the west side.
Estimated from the front photograph: the top of the steps, the height of the columns and the entablature.

`along` runs from the front to the back, north-north-west; `out` is to the right of that, toward the old town.
"""


def draw(h):
    s = h.site(344.3, 46.201753, 6.143505)
    part, box = h.part, s.box
    body = [(-18, -11.6), (17.8, -11.6), (17.8, 11.6), (-18, 11.6)]
    p = [part(s.ring(body), 0, 9.4), part(box(-18.5, 18.3, -12.1, 12.1), 9.4, 10.3)]
    # The roof: a cross ridge behind the front, and three ridges running to the back, hipped there.
    p.append(part(box(-18, -10, -11.6, 11.6), 10.3, 11.7, 1.4, 'hipped'))
    for o0, o1 in ((-11.6, -3.9), (-3.9, 3.5), (3.5, 11.6)):
        p.append(part(box(-14, 17.8, o0, o1), 10.3, 11.7, 1.2, 'hipped'))
    # The portico: steps between two blocks, the floor, six columns, the entablature and the pediment.
    for i in range(4):
        p.append(part(box(-24.4 + i * .8, -21.2, -4, 4), i * .5, (i + 1) * .5))
    for o0, o1 in ((-5.6, -4), (4, 5.6)):
        p.append(part(box(-24.4, -21.2, o0, o1), 0, 1.8))
    p.append(part(box(-21.2, -18, -5.6, 5.6), 0, 2.2))
    for i in range(6):
        p.append(part(s.circle(-20.4, -4.75 + 1.9 * i, .48, 12), 2.2, 8.8))
    p.append(part(box(-21, -18, -5.4, 5.4), 8.8, 10.3))
    pediment = part(box(-21.2, -13.8, -5.8, 5.8), 10.3, 12.2, 1.9, 'gabled')
    pediment[5] = 74.3
    p.append(pediment)

    # Its mark: the pediment on its columns, with a plain wall on each side.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '..#######..']
    # From the Place de Neuve, a little west of square, with the long side in view.
    outline = body[:3] + [(-18, 11.6), (-18, 5.6), (-24.4, 5.6), (-24.4, -5.6), (-18, -5.6)]
    return {'o': [s.ring(outline)], 'p': p, 'v': 12, 'g': mark}
