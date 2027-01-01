"""Phimai National Museum, Phimai, Nakhon Ratchasima (Fine Arts Department; the present building opened in 1993).

From photographs that carry the museum's name over the entrance (the museum's own Facebook page, thailandee.com,
a view across the pond on the south side): white two-storey wings under red tiled roofs, a gabled entrance
pavilion with broad steps between a shorter west wing and the large hipped hall on the east, and a gabled
pavilion closing the east end. The plan is the outline OpenStreetMap maps as "Building 1" (80 by 37 m), which
the Esri aerial view (zoom 18) confirms. Heights are read from the photographs by the two storeys and the
people on the steps: eaves about 7 m, the entrance gable about 12 m, the hall's ridge about 13.5 m; none is
published. The open store for lintels to the south-east ("Building 2") is not drawn.
`along` runs east-north-east with the pond front, `out` runs south-south-east towards the pond.
"""


def draw(h):
    s = h.site(70.5, 15.224961944, 102.49462)
    part = h.part
    p = []
    # West wing, two storeys under a hipped roof.
    p.append(part(s.box(-33.6, -15.1, -12.4, 4.1), 0, 10.5, 3.5, 'hipped'))
    # Entrance pavilion, its gable to the pond, and the steps before it.
    p.append(part(s.box(-15.1, 1.5, -15.9, 7.4), 0, 12.0, 4.5, 'gabled'))
    p.append(part(s.box(-12.5, -1.1, 7.4, 11.0), 0, 1.5))
    p.append(part(s.box(-12.5, -1.1, 11.0, 14.0), 0, 0.7))
    # The large hall on the east under one hipped roof.
    p.append(part(s.box(1.5, 33.0, -23.0, 14.3), 0, 13.5, 6.0, 'hipped'))
    # The pavilion across the east end, gables north and south.
    p.append(part(s.box(33.0, 46.4, -23.0, 14.3), 0, 12.0, 4.5, 'gabled'))
    mark = ['....#......',
            '...###.....',
            '..#####.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#####']
    o = s.ring([(46.4, -23.0), (46.4, 14.3), (1.5, 14.4), (1.5, 7.4), (-1.1, 7.4), (-1.1, 14.0), (-12.5, 14.0),
                (-12.5, 7.4), (-15.1, 7.4), (-15.1, 4.0), (-33.6, 4.1), (-33.6, -12.4), (-15.1, -12.5),
                (-15.1, -15.8), (1.5, -15.9), (1.5, -22.9)])
    # Seen from the pond: the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
