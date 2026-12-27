"""Museu de Arte da Pampulha, Avenida Otacílio Negrão de Lima 16585, Belo Horizonte: the casino by Oscar Niemeyer,
opened in 1943 on a point of land in the Pampulha lake, a museum after gambling was banned (Prefeitura de Belo Horizonte,
Itaú Cultural).

A flat glass-fronted block, its blind travertine end raised on round columns; a rounded hall with a band of windows,
joined to it by a neck; a low service wing; a free-form canopy on thin posts before the entrance.

Measured on an Esri satellite picture and set on OpenStreetMap's outline of the museum: the plan (front 31.5 m, depth
25 m, the rounded hall about 19 by 26 m), the canopy and the service wing. Estimated from Flickr photographs of the front, the
lake side and the hall, against the 31.5 m front: main roof 8 m, underside of the raised end 3.4 m, hall 8.4 m, canopy
4 m. The height of the service wing (4 m) is a guess. The ground falls towards the lake under the raised end
and the hall; the drawing stands on flat ground.

`along` runs south-east with the front, `out` runs back from it to the south-west, towards the hall.
"""


def draw(h):
    s = h.site(132.8, -19.851833, -43.973722)
    P, b = h.part, s.box

    def q(x, y):
        """A point of the satellite picture, moved on to the mapped outline."""
        e, n = (x - 800) * 0.0875 + 3.9, (800 - y) * 0.0875 - 3.0
        return (e * s.u[0] + n * s.u[1], e * s.v[0] + n * s.v[1])

    def ring(pts, k=1.0):
        t = [q(*c) for c in pts]
        a, o = sum(x[0] for x in t) / len(t), sum(x[1] for x in t) / len(t)
        return s.ring([(a + (x - a) * k, o + (y - o) * k) for x, y in t])

    hall = [(448, 975), (453, 1008), (470, 1038), (497, 1063), (530, 1079), (565, 1085), (597, 1080), (625, 1061), (643, 1032),
            (657, 1000), (678, 940), (691, 900), (686, 870), (668, 842), (640, 822), (605, 828), (565, 846), (525, 870),
            (490, 898), (465, 930)]
    canopy = [(930, 592), (945, 589), (960, 616), (985, 632), (1015, 645), (1066, 698), (1050, 712), (1040, 702), (1000, 745),
              (946, 692), (982, 652), (952, 636), (935, 614)]
    service = [(725, 560), (781, 610), (720, 662), (752, 692), (655, 790), (625, 768), (590, 797), (539, 745)]
    p = [
        # the block: glazed part to the ground, the ground floor set back under the raised end, the upper floor
        P(b(-3.2, 16.8, -14.2, 10.2), 0, 7.4),
        P(b(16.8, 21.5, -11, 10.2), 0, 3.4),
        P(b(16.8, 28.2, -15, 10.2), 3.4, 7.4),
        P(b(-3.2, 28.2, -15, 10.2), 7.4, 8.0),
        P(b(-3.6, -3.0, -15, 10.2), 0, 7.4),
        # its columns, on the front and along the lake side
        *[P(s.circle(a, -14.3, 0.3, 12), 0, 3.4) for a in (17.3, 22.3, 27.4)],
        *[P(s.circle(27.4, o, 0.3, 12), 0, 3.4) for o in (-9.0, -3.6, 1.8, 7.2)],
        # columns and mullions of the glass front, the rail between its two storeys
        *[P(s.circle(a, -14.4, 0.25, 12), 0, 7.4) for a in (1.8, 6.8, 11.8)],
        *[P(b(a - 0.06, a + 0.06, -14.4, -14.2), 0, 7.4) for a in (-1.4, 0.2, 3.4, 5.0, 8.4, 10.0, 13.4, 15.0)],
        P(b(-3.0, 16.8, -14.4, -14.2), 3.5, 3.8),
        # the neck and the rounded hall: glass base, the lip, the band of windows, the blind wall above
        P(s.ring([(-3.2, 10.2), (12.1, 10.2), (8.4, 21.7), (-1, 21.7)]), 0, 7.6),
        P(ring(hall, 0.88), 0, 3.0), P(ring(hall), 3.0, 4.0), P(ring(hall, 0.97), 4.0, 6.8), P(ring(hall), 6.8, 8.4),
        # the service wing
        P(ring(service), 0, 4.0),
        # the canopy and its posts
        P(ring(canopy), 3.6, 4.0),
        *[P(s.circle(*q(x, y), 0.14, 8), 0, 3.6) for x, y in ((940, 602), (972, 630), (1008, 652), (1050, 698), (1004, 728))],
    ]
    # Mark: the blind end on its columns beside the glass front, with the canopy.
    g = ['###########',
         '#####.#.#.#',
         '#####.#.#.#',
         '#####.#.#.#',
         '###########',
         '#.#.##.#.##',
         '#.#.##.#.##',
         '#.#.##.#.##']
    o = [s.ring([(-3.6, -15), (28.2, -15), (28.2, 10.2), (12.1, 10.2), (8.4, 21.7), (-1, 21.7), (-3.6, 10.2)]), ring(hall), ring(service)]
    return {'o': o, 'p': p, 'v': 215, 'g': g}
