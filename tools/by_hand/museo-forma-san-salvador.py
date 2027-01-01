"""Museo Forma, Pasaje Senda Florida Sur, San Salvador: a neo-colonial house of the 1920s, the museum's since 1983.

From photographs of the entrance front published with articles on the museum (La Prensa Gráfica, Diario El
Salvador, the SkyscraperCity thread on the museum with camaro27's pictures): a round entrance tower under a tiled
cone stands where two wings meet, a low wing with a gabled end to its left, a two-storey wing with a ground-floor
arcade to its right. The plan is OpenStreetMap's footprint, which carries the tower's curve. Heights are read from
the photographs against the entrance door and the storeys: tower eaves about 8 m, the two-storey wing's eaves
6 m, the low wing's 4.5 m; the rear block's two storeys are seen from the court (balcony photograph).
`along` runs north-east along the entrance front, `out` runs south-east towards the garden.
"""


def draw(h):
    s = h.site(40, 13.7007941, -89.2257011)
    part = h.part
    p = []
    # The low wing left of the tower, its gabled arm coming forward, and the rooms behind it.
    p.append(part(s.box(-20.6, 1.5, -8.4, 0), 0, 6.0, 1.5, 'hipped'))
    p.append(part(s.box(-17.7, -2.4, -0.6, 6.1), 0, 6.0, 1.5, 'hipped'))
    p.append(part(s.box(-17.6, -9.9, -0.6, 9.9), 0, 6.3, 1.8, 'gabled'))
    # The two-storey wing right of the tower, with its end room, and the two-storey block behind.
    p.append(part(s.box(1.5, 19.1, -2.0, 8.4), 0, 7.4, 1.4, 'hipped'))
    p.append(part(s.box(13.6, 20.1, 4.6, 10.5), 0, 7.2, 1.2, 'hipped'))
    p.append(part(s.box(1.5, 8.8, -16.3, -2.0), 0, 7.8, 1.4, 'hipped'))
    # The entrance tower and its cone.
    p.append(part(s.circle(-0.5, 7.8, 2.8, 24), 0, 8.2))
    p.append(part(s.circle(-0.5, 7.8, 3.4, 24), 8.2, 10.2, 2.0, 'cone'))
    o = [(-20.6, -8.4), (1.5, -8.4), (1.6, -16.2), (8.8, -16.3), (8.9, -7.8), (9.5, -7.9), (9.5, -1.9), (13.8, -2.0),
         (13.8, -0.6), (14.7, -0.6), (14.7, 0.7), (19.1, 0.6), (19.2, 4.7), (20.0, 4.6), (20.1, 10.5), (13.6, 10.6),
         (13.6, 8.3), (2.3, 8.4), (1.9, 9.2), (1.4, 9.9), (0.6, 10.4), (-0.3, 10.6), (-1.2, 10.4), (-2.0, 10.0),
         (-2.6, 9.4), (-3.0, 8.6), (-3.1, 7.7), (-2.9, 6.8), (-2.4, 6.1), (-9.9, 6.1), (-9.9, 9.9), (-17.6, 9.9),
         (-17.7, -0.7), (-20.5, -0.6)]
    mark = ['....###....',
            '...#####...',
            '...#####...',
            '....###.###',
            '....#.#####',
            '###.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the garden: the camera looks north-west at the tower door.
    return {'o': [s.ring(o)], 'p': p, 'v': 310, 'g': mark}
