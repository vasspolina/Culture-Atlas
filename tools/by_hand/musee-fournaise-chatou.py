"""Musee Fournaise, Chatou: the Maison Fournaise, the 19th-century riverside restaurant on the island in the Seine where Renoir
painted his boating party on the balcony. The town bought it in 1979 and the museum fills the floors above the restaurant
(pariszigzag.fr, chatou.fr); the record is of the whole house, so all of it is drawn.

A three-storey house of brick and stone faces north-east under a hipped slate roof, with an iron balcony on posts round
its river corner. Lower ranges run back behind it: a wing on the river side, a tiled block on the land side and a long
low wing to the south-west.

Sources: photographs of the front, the river corner and the balcony (sortiraparis.com, maisonfournaise.com, en-vols.com,
delec-tables.com, jmsattoblogazettedesulis.blogspot.com, through image search); OpenStreetMap's outline; IGN's aerial
photograph and LiDAR HD heights. Measured: the outline and the roofs (house 7.9 m at the eaves, 9.5 m at the ridge; river
wing 7 m; tiled block 9.8 m; low wing 6 m). Estimated: the balcony's height, depth and posts. The rear ranges were seen from
the air only. The awning, painted decoration and dormers are left out.

Frame: h.site(28, 48.8896, 2.1633): `along` runs north-north-east, upstream along the bank towards the front, `out` runs to the
river (east-south-east), in metres.
"""


def draw(h):
    s = h.site(28, 48.8896, 2.1633)
    P = h.part

    def slope(q, d):
        q[5] = d     # the way the roof falls
        return q
    p = [
        # the house: front range across the building, and its short range behind
        slope(P(s.box(11.0, 19.7, -5.4, 4.4), 0, 9.5, 1.6, 'hipped'), 28),
        slope(P(s.box(4.7, 13.5, -5.4, -0.6), 0, 9.3, 1.4, 'gabled'), 118),
        # river wing
        slope(P(s.box(-1.5, 11.1, 0.5, 7.9), 0, 7.0, 0.9, 'gabled'), 118),
        # tiled block on the land side, its lower end, and the metal roof beside it
        slope(P(s.box(-4.8, 6.7, -11.5, -5.4), 0, 9.8, 2.8, 'gabled'), 118),
        slope(P(s.box(-8.7, -4.8, -11.5, -5.0), 0, 7.5, 1.4, 'skillion'), 208),
        slope(P(s.box(-6.0, 4.7, -5.4, -1.5), 0, 8.1, 1.1, 'skillion'), 118),
        # long low wing
        slope(P(s.ring([(-23.4, -8.0), (-6.0, -8.9), (-6.0, -1.6), (-23.0, -0.8)]), 0, 6.0, 1.3, 'gabled'), 118),
        # balcony round the river corner: floor, railing, posts
        P(s.ring([(19.7, -1.8), (21.0, -1.8), (21.0, 5.6), (19.8, 6.8), (11.1, 6.8), (11.1, 4.4), (19.7, 4.4)]), 2.9, 3.2),
        P(s.ring([(19.7, -1.8), (21.0, -1.8), (21.0, 5.6), (19.8, 6.8), (11.1, 6.8), (11.1, 6.7), (19.75, 6.7), (20.9, 5.55),
                  (20.9, -1.7), (19.7, -1.7)]), 3.2, 4.2),
    ]
    for a in (12.2, 14.7, 17.2, 19.7):
        p.append(P(s.box(a - 0.1, a + 0.1, 6.5, 6.7), 0, 2.9))
    return {
        'o': [s.ring([(19.7, -5.4), (6.7, -5.4), (6.7, -11.5), (-8.7, -11.5), (-8.7, -8.8), (-23.4, -8.0), (-23.0, -0.8), (-8.7, -1.6),
                      (9.1, -1.5), (9.1, 0.5), (-1.5, 0.5), (-1.5, 7.9), (11.1, 7.9), (11.1, 4.4), (19.7, 4.4)])],
        'p': p,
        'v': 230,
        'g': [
            '...#####...',
            '..#######..',
            '.#########.',
            '..#.#.#.#..',
            '..#.###.#..',
            '..#######..',
            '..#.#.#.#..',
            '#########..',
            '#########..',
            '#.#.#.#.#..',
            '#.#.#.#.#..',
        ],
    }
