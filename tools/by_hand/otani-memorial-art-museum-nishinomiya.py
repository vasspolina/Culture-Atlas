"""Otani Memorial Art Museum, Nishinomiya: long brick gallery blocks under low green hipped roofs, a wide low roof sweeping
over the entrance court on the north, and an eight-sided pavilion in the garden on the south.

Plan: the aerial pictures of Japan's mapping agency and of Esri, which lean opposite ways, and OpenStreetMap's outline between
them. No open height survey covers the city. Heights are solved from four photographs together against the plan: the gate
(nishinomiya-style.jp, nakahamahorikiri.com), the entrance court (odekake.hankyu.co.jp) and the pond side (artagenda.jp), with
the door taken as 2.5 m and the eye as 1.6 m. Gallery walls 9.2 m and ridges 10.9 m (good to about .7 m), entrance roof 2.9
to 6.3 m, glass lantern 11.4 m, pavilion 2.9 to 8 m (good to about 1.5 m); the upper gallery hangs 2.5 m over the pond terrace.
Estimated, seen only from above: the east block takes the height of the other galleries, since its roof leans as much in the
pictures; the flat roof round it (4.3 m), the west room and the small houses at the south-east corner (4.8 m).
`along` runs east (87.3 degrees), `out` runs south to the garden.
"""


def draw(h):
    s = h.site(87.3, 34.732111, 135.324583)
    EAVE, RIDGE = 9.2, 10.9
    p = []
    def hip(box, low, eave, top):
        """Walls and a low hipped roof on them."""
        p.append(h.part(s.box(*box), low, eave))
        p.append(h.part(s.box(*box), eave, top, round(top - eave, 2), 'hipped'))
    def lean(edge, line, low, high):
        """A roof plane .3 m thick."""
        q = s.slope(edge, line, low, high)
        q[1] = round(low - .3, 2)
        p.append(q)
    # The long gallery on the pond: its upper floor stands out over the terrace, on a round pier.
    p.append(h.part(s.ring([(-43, 3), (9.2, 3), (9.2, 13.6), (-14.4, 13.6), (-14.4, 16), (-43, 16)]), 0, 2.5))
    hip((-43, 9.2, 3, 16), 2.5, EAVE, RIDGE)
    p.append(h.part(s.circle(-13.8, 15.3, .6, 16), 0, 2.5))
    # The gallery block by the gate, and the east block.
    hip((-3.5, 8.9, -22, -.7), 0, EAVE, 10.8)
    hip((12, 29.8, -12, 15.8), 0, EAVE, RIDGE)
    # Flat roofs round them.
    p.append(h.part(s.ring([(8.9, -25.2), (17.7, -25.2), (17.7, -23), (34.6, -23), (34.6, 1.6), (29.8, 1.6), (29.8, -12), (12, -12), (12, 13.6), (9.2, 13.6), (9.2, 3), (-3.5, 3), (-3.5, -.7), (8.9, -.7)]), 0, 4.3))
    # The entrance: walls that curve back to the door, and the wide low roof in two slopes.
    p.append(h.part(s.ring([(-24.3, 3), (-24.3, -18), (-17, -18), (-12.5, -15.5), (-9.5, -11.5), (-8, -7), (-7.5, -3.5), (-3.5, -3.5), (-3.5, 3)]), 0, 2.7))
    lean([(-25, -21), (-3.5, -21)], [(-9.5, -1.5), (-3.5, -1.5)], 2.9, 6.3)
    lean([(-25, -1.5), (-25, -21)], [(-9.4, -1.5), (-9.5, -1.6)], 2.9, 6.3)
    p.append(h.part(s.box(-24.3, -3.5, -1.5, 3), 2.7, 5.9))
    # The glass lantern over the hall, highest at its north corner.
    p.append([[s.ring([(-6, -1.3), (-3.6, 1.1), (-6, 3.5), (-8.4, 1.1)])], 5.9, 11.4, 1.9, 'skillion', 177.3, 0])
    # The glazed passage along the pond, the west room, and the link to the pavilion.
    p.append(h.part(s.box(-43, -14.6, 16, 19.5), 0, 2.6))
    lean([(-43, 19.5), (-14.6, 19.5)], [(-43, 16), (-17, 16)], 2.9, 4.6)
    lean([(-14.6, 16), (-14.6, 19.5)], [(-17, 16), (-17.1, 16.1)], 2.9, 4.6)
    hip((-53, -43, 3.4, 19.5), 0, 2.9, 4.8)
    p.append(h.part(s.box(-42.4, -38.2, 19.5, 24), 0, 2.9))
    # The pavilion.
    eight = [(-47.6, 25.7), (-43.2, 21.8), (-37, 21.8), (-32.6, 25.7), (-32.6, 32.5), (-37.2, 36.4), (-43, 36.4), (-47.6, 32.5)]
    p += [h.part(s.ring(eight), 0, 2.9), h.part(s.ring(eight), 2.9, 8, 5.1, 'pyramidal')]
    # The small houses at the south-east corner.
    p += [h.part(s.box(11, 24, 15.8, 26.5), 0, 4.8, 1.6, 'gabled'), h.part(s.box(24, 34.8, 21.5, 32.8), 0, 4.8, 1.6, 'gabled')]
    outer = [(-53, 3.4), (-43, 3.4), (-43, 3), (-24.3, 3), (-25, -21), (-3.5, -21), (-3.5, -22), (8.9, -22), (8.9, -25.2), (17.7, -25.2), (17.7, -23), (34.6, -23), (34.6, 1.6), (29.8, 1.6),
             (29.8, 15.8), (24, 15.8), (24, 21.5), (34.8, 21.5), (34.8, 32.8), (24, 32.8), (24, 26.5), (11, 26.5), (11, 15.8), (9.2, 16), (-14.6, 16), (-14.6, 19.5), (-38.2, 19.5), (-38.2, 21.8),
             (-37, 21.8), (-32.6, 25.7), (-32.6, 32.5), (-37.2, 36.4), (-43, 36.4), (-47.6, 32.5), (-47.6, 25.7), (-43.2, 21.8), (-42.4, 21.8), (-42.4, 19.5), (-53, 19.5)]
    mark = ['....#......',
            '...##......',
            '...########',
            '####.......',
            '####...###.',
            '####.######',
            '####.......',
            '####..#.#.#',
            '####..#.#.#']
    return {'o': [s.ring(outer)], 'p': p, 'v': 155, 'g': mark}
