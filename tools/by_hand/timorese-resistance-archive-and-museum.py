"""Arquivo & Museu da Resistência Timorense, Rua Formosa, Dili: the old courthouse and the white block added to it.

From photographs of the corner entrance, the finned walls and the block's street end (Flickr; Wikimedia Commons, one
showing the ruin before the work; Victoria University), the project's model view (Flickr), and Esri World Imagery from above.
The courthouse is one storey under a tiled roof, in two wings that meet at a cut corner with the steps and the door. The
block to the east is of two storeys, with a tower at its street corner and boxes standing out along its east side.
The courthouse outline is OpenStreetMap's; the ridges, the hip and the block are measured on the aerial view, since
OpenStreetMap maps the block a little narrower. No height is published: the eaves (4.9 m) are scaled from the entrance front, the
ridge (7.8 m) from the roof's half width, the block (8.5 m), its lower street half (7.0 m), the boxes (6.8 m) and the
tower (11.0 m) from the model view and photographs against it. They are estimates.
`along` runs east and `out` south, in metres from the pin.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):                      # given as (east, north)
        return s.ring([(e, -n) for e, n in pts])

    EAVE, TOP = 4.9, 7.8
    walls = [(-9.4, -0.6), (-3.0, 6.3), (19.2, 7.0), (19.2, -3.9), (7.2, -4.4), (2.8, -9.1), (3.9, -23.5), (5.0, -35.9), (-6.6, -36.9), (-7.6, -24.8)]
    eaves = [(-10.4, -0.3), (-3.3, 7.3), (19.0, 8.1), (19.5, -4.8), (7.7, -5.3), (3.8, -9.5), (6.2, -36.8), (-7.5, -37.9)]
    p = [part(ring(walls), 0, EAVE), part(ring(eaves), EAVE - 0.4, EAVE)]
    a, b, c, d = (-2.9, -5.0), (1.2, 0.9), (19.2, 1.6), (-1.2, -30.9)       # the ridge: corner, corner, east end, south hip
    for pts, falls in (([eaves[7], eaves[0], a, d], 268), ([eaves[0], eaves[1], b, a], 317), ([eaves[1], eaves[2], c, b], 358),
                       ([eaves[4], b, c, eaves[3]], 178), ([eaves[5], a, b, eaves[4]], 137), ([eaves[6], d, a, eaves[5]], 85),
                       ([eaves[7], d, eaves[6]], 175)):
        p.append([[ring(pts)], EAVE, TOP, round(TOP - EAVE, 2), 'skillion', falls, 0])
    # The steps at the corner entrance.
    for k, hi in ((2.4, 0.25), (1.7, 0.5), (1.0, 0.75)):
        m = k * 0.7
        p.append(part(ring([(-8.6 - m, 0.2 + m), (-4.2 - m, 5.0 + m), (-3.0, 5.0), (-8.0, -0.4)]), 0, hi))
    # The block: its south half, the lower street half, the open end towards the street.
    p += [part(ring([(20.4, -4.2), (30.8, -3.7), (31.4, -19.1), (21.2, -19.9)]), 0, 8.5),
          part(ring([(19.7, 11.0), (30.0, 11.3), (30.8, -3.7), (20.4, -4.2)]), 0, 7.0),
          part(ring([(18.9, 15.2), (29.8, 15.4), (30.0, 11.3), (19.7, 11.0)]), 0, 4.0)]
    # The tower, and the boxes along the east side.
    p.append(part(ring([(26.6, 13.8), (34.9, 14.1), (35.4, 4.9), (27.1, 4.6)]), 0, 10.4))
    t = [(26.6, 13.8), (34.9, 14.1), (35.4, 4.9), (27.1, 4.6)]
    u = [(27.1, 13.3), (34.4, 13.6), (34.9, 5.4), (27.6, 5.1)]
    p += [part(ring([t[i], t[(i + 1) % 4], u[(i + 1) % 4], u[i]]), 10.4, 11.0) for i in range(4)]
    for n0, n1, x in ((3.6, -1.9, 35.8), (-3.6, -7.9, 36.0), (-9.4, -13.3, 36.6)):
        p.append(part(ring([(30.6, n0), (x, n0), (x + 0.2, n1), (30.8, n1)]), 0, 6.8))
    o = [ring(eaves), ring([(18.9, 15.2), (26.6, 15.3), (26.6, 13.8), (34.9, 14.1), (35.4, 4.9), (36.0, -13.3), (31.2, -13.3), (31.4, -19.1), (21.2, -19.9), (20.4, -4.2)])]
    # Its mark: the corner entrance, a door between piers under the wide eaves, over the steps.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.....#.#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '..#######..',
            '.#########.']
    # Seen from the corner entrance: the camera looks southeast.
    return {'o': o, 'p': p, 'v': 135, 'g': mark}
