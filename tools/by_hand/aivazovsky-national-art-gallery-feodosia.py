"""Aivazovsky National Art Gallery, Galereynaya 2, Feodosia: the painter's own house on the seafront, where he first showed
his pictures in 1845, and the skylit exhibition hall he added behind it in 1880.

Measured: the plan, from OpenStreetMap (ways 108928196 and 594243014 for the seafront house, 1285333572 and 108928128 for
the hall), which the aerial view (Esri World Imagery) confirms. Seen: the long sea front from both ends (the gallery's own
site and putevka.com) and the roofs from above. No height is published; they are scaled from people and doors at the
front: upper floor 3.4 m, eave 8.2 m, balustrade 9.2 m, busts 10.4 m. The hall was seen only from above and inside, so its
8 m eave and 10.5 m ridge are estimates. The low sheds in the yard and the sister's house over the street are left out.

`along` runs north up the sea front from its south corner (bearing 348), `out` runs east, to the sea.
"""


def draw(h):
    s = h.site(348, 45.0320644, 35.3829799)
    b, part, ring = s.box, h.part, s.ring
    eave, rail = 8.2, 9.2
    p = [
        # The house: the south wing down Galereynaya, the range along the sea, the north wing.
        part(ring([(0, 0), (6, -35.2), (13.1, -35.4), (13.2, -22), (13.2, -2), (6.3, -2), (6.3, 0)]), 0, eave),
        part(b(6.3, 27.6, -22.2, -1.9), 0, eave),
        part(b(20.9, 27.6, -4, -1), 0, eave),
        part(b(27.6, 41, -22.3, -3.9), 0, eave),
        part(b(41, 51.7, -21.4, -1.2), 0, eave),
        part(b(50.7, 58.1, -14, -4.7), 0, eave),
        part(b(39.8, 52.4, -42.7, -21.4), 0, eave),
        # Its low tiled roofs.
        part(ring([(1.3, -8), (5.9, -34.8), (12.8, -35), (12.8, -8)]), eave, 10, 1.8, 'hipped'),
        part(b(1.5, 41, -22, -4.5), eave, 10, 1.8, 'hipped'),
        part(b(41, 51.4, -42.4, -3), eave, 10.2, 2, 'hipped'),
        part(b(50, 57.8, -13.7, -5.2), eave, 9.8, 1.6, 'hipped'),
    ]
    # The balustrade along the sea front, in and out with the wall.
    for a0, a1, o in ((0, 6.3, 0), (6.3, 20.9, -1.9), (20.9, 27.6, -1), (27.6, 41, -3.9), (41, 51.7, -1.2), (51.7, 58.1, -4.7)):
        p.append(part(b(a0, a1, o - .5, o), eave, rail))
    p.append(part(b(11.5, 15.5, -2.5, -1.9), rail, 9.7))
    p.append(part(b(32, 36.5, -4.5, -3.9), rail, 9.7))
    # Pedestals and busts at the corners of the three standing-forward blocks.
    for a, o in ((.6, -.5), (5.7, -.5), (21.5, -1.5), (27, -1.5), (41.6, -1.7), (51.1, -1.7)):
        p.append(part(b(a - .6, a + .6, o - .5, o + .6), eave, 9.7))
        if a < 30:
            p.append(part(s.circle(a, o, .35, 8), 9.7, 10.5))
    # The south balcony on its iron posts, over the entrance.
    p.append(part(b(5.4, 20.9, -1.9, 1), 3.2, 3.5))
    p.append(part(b(5.4, 20.9, .8, 1), 3.5, 4.4))
    for a in (5.6, 8.6, 11.6, 14.6, 17.6, 20.6):
        p.append(part(b(a - .15, a + .15, .7, 1), 0, 3.2))
    # The north balcony, over a closed ground storey, and the porch with a terrace at the north end.
    p.append(part(b(27.6, 41, -3.9, -1.5), 0, 3.5))
    p.append(part(b(27.6, 41, -1.7, -1.5), 3.5, 4.4))
    p.append(part(b(50, 58.6, -4.7, 1.4), 0, 3.6))
    for q in ((50, 58.6, 1.2, 1.4), (50, 50.2, -1.2, 1.4), (58.4, 58.6, -4.7, 1.4)):
        p.append(part(b(*q), 3.6, 4.5))
    # The exhibition hall, and the link to it.
    hall = [(20.3, -37), (6.7, -39.2), (12.4, -75.1), (26.1, -72.9)]
    p.append(part(ring([(6, -35.2), (6.7, -39.2), (13.3, -38.2), (13.1, -35.4)]), 0, 6))
    p.append(part(ring(hall), 0, 10.5, 2.5, 'hipped'))

    outline = [ring([(0, 0), (6, -35.2), (6.7, -39.2), (12.4, -75.1), (26.1, -72.9), (20.3, -37), (13.3, -38.2), (13.1, -35.4),
                     (13.2, -22.2), (39.8, -22.3), (39.8, -42.7), (52.4, -42.7), (52.4, -21.4), (50.7, -21.4), (50.7, -14), (58.1, -14),
                     (58.6, -4.7), (58.6, 1.4), (50, 1.4), (50, -1.2), (41, -1.2), (41, -1.5), (27.6, -1.5), (27.6, -1), (20.9, -1),
                     (20.9, 1), (5.4, 1), (5.4, 0)])]
    # The sea front: busts on the balustrade, tall upper windows, the balcony across.
    mark = ['#.#..#.#...',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 258, 'g': mark}
