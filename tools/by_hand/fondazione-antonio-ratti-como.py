"""Villa Sucota, Via per Cernobbio 19, Como: seat of the Fondazione Antonio Ratti since 2010.

Built by the Volpi family early in the 18th century; enlarged in the 19th by Giovan Battista Brambilla, who added new
wings beside the neoclassical body, and rebuilt again from 1906; offices of the Seterie Ratti from the mid-20th century
(Lombardia Beni Culturali, record CO180-00166). No architect is recorded.

Sources: OpenStreetMap way 288034361 ("Villa Sucota", description "Sede della Fondazione Antonio Ratti"), whose outline
is coarse and does not fit the roofs; Esri World Imagery at zoom 19, from which every footprint here is traced; and the
photograph of the lake front in the regional record (Marco Leoni, 2007, "prospetto principale dal lago"). That photograph
shows, left to right: a tall narrow block with a low hipped roof, a lower stepped middle with terraces, a wider block of
three bays with a balustraded flat roof, and behind it, higher up the slope, a long cream house with a tiled hipped roof.
No heights or dimensions are published: plan sizes are measured on the imagery (to about a metre), and every height is
an estimate from storeys counted in the photograph (about 3.5 to 4 m each). The cream house stands on ground some metres
above the road; its heights are given above the lake terrace, as the photograph sees it.

The record's pin (45.823157, 9.067788) sits on Villa del Grumello, about 285 m south; the villa is drawn where it stands.
`along` runs north-east, with the long side of the cream house (bearing 41.6); `out` runs south-east, towards the lake.
"""


def draw(h):
    s = h.site(41.6, 45.82572, 9.067864)
    part = h.part
    p = []
    # The cream house up the slope: the main block along the hill, and its wing to the north-east.
    a1 = s.box(-20.5, 1.5, -22.2, -9.0)
    a2 = s.ring([(5.5, -20.1), (16.3, -7.5), (7.8, -0.4), (-0.5, -10.2)])
    p.append(part(a1, 0, 20.5, 3.5, 'hipped'))
    p.append(part(a2, 0, 20.0, 3.5, 'hipped'))
    # The narrow tiled range that runs down from the house towards the lake front.
    b = s.ring([(-9.3, -9.7), (-3.6, 7.6), (-8.6, 9.2), (-14.3, -8.1)])
    p.append(part(b, 0, 14.0, 3.0, 'gabled'))
    # The lake front: the wide block with the balustraded roof terrace (balustrade included in its height).
    c = s.ring([(-13.9, 0.8), (3.4, 23.5), (-10.6, 27.5), (-21.3, 6.5)])
    p.append(part(c, 0, 14.0))
    # The tall narrow block to the south, with its low hipped roof.
    d = s.ring([(-24.5, -3.0), (-19.5, 4.8), (-25.5, 10.0), (-31.0, 2.5)])
    p.append(part(d, 0, 18.0, 2.0, 'hipped'))
    # The lower stepped middle between the two front blocks: a terrace storey.
    p.append(part(s.ring([(-21.3, 6.5), (-17.0, 15.0), (-22.0, 16.5), (-25.5, 10.0)]), 0, 4.5))
    mark = ['.......####',
            '.###..#####',
            '#####.#####',
            '#.#.#######',
            '#####.#.#.#',
            '#.#.#######',
            '#####.#.#.#',
            '#.#.#######',
            '###########',
            '#.#.##.#.##',
            '###########']
    # Seen from the lake, as in the photograph: the camera looks west-north-west at the front.
    return {'o': [a1, a2, b, c, d], 'p': p, 'v': 295, 'g': mark}
