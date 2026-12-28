"""Penlee House Gallery and Museum, Morrab Road, Penzance: a stuccoed Italianate villa of 1865 in its park, built for the miller John
Richards Branwell, probably by John Matthews (the museum's own history page).

The house stands at the south corner, two tall storeys under a hipped slate roof with two canted bays on its front. Behind it are
galleries round a raised flat-topped roof, a small tower with a pyramid roof, and at the west a low cafe wing with the entrance.

Sources: photographs of the entrance side and the bay front (town council, tourism, stock), aerials of six dates, Environment Agency
1 m lidar, OpenStreetMap's outline. Measured: heights (eaves 8.5 m, ridge 10.3, gallery roof 10, tower 9.1, cafe 5.3, east wing 4.8) and the
plan of each roof, which the lidar shows better than the map; its position is fitted to the map's outline, within about 2 m.
Estimated: eaves of the tower and cafe, the entrance porch, the terrace steps. Left out: chimney pots, the stone cross, handrails.

Frame: h.site(62.7) at 50.116452, -5.540033: `along` runs north-east, `out` south-east to the bay front, in metres.
"""


def draw(h):
    s = h.site(62.7, 50.116452, -5.540033)
    P, b, r = h.part, s.box, s.ring
    main = b(-1, 15.6, 1.5, 12)
    p = [P(main, 0, 10.3, 1.8, 'hipped')]
    for a in (3, 12.6):                                  # canted bays
        p.append(P(r([(a - 2.4, 11), (a - 2.4, 12), (a - 1.3, 13.8), (a + 1.3, 13.8), (a + 2.4, 12), (a + 2.4, 11)]), 0, 8.9, .4, 'skillion'))
        p[-1][5] = 152.7
    p += [
        P(b(3, 15.2, -7, 1.5), 0, 7.7), P(b(4.2, 13.2, -5, 1.5), 7.7, 10),
        P(b(2, 17, -11.8, -7), 0, 8, 1.2, 'hipped'),
        P(b(-2.2, 2, -11.8, -7.5), 0, 9.1, 1.2, 'pyramidal'),
        P(b(-7.2, 3, -11.5, 3), 0, 5.3, 1.7, 'hipped'),
        P(b(-4.8, -1, 3, 5), 0, 4.6, 1, 'pyramidal'),
        P(b(17, 22, -12.8, -3.5), 0, 4.8, 1, 'gabled'),
        P(b(-9, -1, 5, 7.6), 0, .7), P(b(-7, -1, 7.6, 8.2), 0, .45), P(b(-7, -1, 8.2, 8.8), 0, .22)]
    o = [(-7.2, -11.8), (17, -11.8), (17, -12.8), (22, -12.8), (22, -3.5), (17, -3.5), (17, -7), (15.4, -7), (15.6, 12), (13.9, 13.8), (11.3, 13.8), (10.2, 12), (5.4, 12),
         (4.3, 13.8), (1.7, 13.8), (.6, 12), (-1, 12), (-1, 5), (-4.8, 5), (-4.8, 3), (-7.2, 3)]
    return {'o': [r(o)], 'p': p, 'v': 28, 'g': [
        '.....####..',
        '...#######.',
        '#..########',
        '##.#.....##',
        '##.#.#.#.##',
        '####.....##',
        '####.#.#.##',
        '#.##.#.#.##',
        '#.##.....##',
        '###########']}
