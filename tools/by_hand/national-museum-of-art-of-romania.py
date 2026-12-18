"""National Museum of Art of Romania, Bucharest: the former Royal Palace on Calea Victoriei (Nicolae Nenciulescu,
central body and north wing 1927 to 1937; the south wing, with the Throne Hall, keeps the 1880s wing by Paul Gottereau,
remodelled with the rest).

OpenStreetMap outlines the palace well (way 232472401, Palatul Regal) and splits it into many parts, but stands the
whole of it at 15.7 to 18 m with flat tops, which is a few metres low. Here the mapped outline is kept, simplified to
within about half a metre, and the three bodies are stood on it from photographs: the court front of the central body
(Wikimedia Commons, ROM Bucuresti Palatul Regal 0001 to 0004), an aerial view from the south-west over the Throne Hall
wing (Commons, Palatul Regal.jpg) and Esri satellite imagery for the roofs. No heights are published; all are
estimated from the photographs, taking the scale from the entrance steps and doors: the ground storey with its
balustrade about 7 m, the giant Corinthian order above it to a cornice at about 18 m, the attic storey to 21.5 m, the
end pavilions of the court front a little higher, 23.5 m. The roofs behind the balustrades are low and metal-clad
(hipped ranges with skylights over the north wing and the Throne Hall, a raised hipped hall roof in the middle of the
north wing, small pyramidal roofs on the two end pavilions of the court front).

Three frames at the pin, each running with one body: the central body `c` (bearing 163: `along` runs south-south-east
down the court front, which faces east-north-east at out = -2; `out` runs back, west-south-west, to the rear at
out = 30); the north wing `n` (bearing 145: `along` runs down its north-east front on Calea Victoriei, `out` runs
south-west); the south, Throne Hall, wing `s` (bearing 180: `along` runs south, `out` runs west; its east front on
Calea Victoriei is at out = -87). The cour d'honneur between the wings is open to Calea Victoriei.
"""

# The mapped outline (way 232472401) in the central body's frame.
OUTLINE = [(-44.8, 44.6), (-48.9, 7.5), (-50.0, 7.7), (-50.3, 5.6), (-51.3, 5.7), (-52.4, -3.2), (-50.8, -3.6),
           (-51.3, -5.4), (-49.0, -6.0), (-50.2, -9.8), (-38.7, -15.0), (-38.2, -13.9), (-36.6, -14.7), (-36.1, -13.4),
           (7.7, -31.9), (7.3, -32.7), (9.4, -33.8), (9.1, -34.6), (16.0, -37.9), (16.4, -37.2), (21.0, -38.6),
           (21.8, -37.0), (22.5, -37.4), (30.4, -22.4), (29.4, -21.9), (30.1, -20.5), (27.4, -18.9), (29.3, -15.2),
           (30.3, -15.6), (34.9, -6.3), (33.8, -5.7), (37.2, 1.3), (41.8, 1.5), (44.8, 3.9), (45.7, 6.0), (59.4, 4.8),
           (58.9, -0.8), (70.2, -1.9), (70.4, 0.4), (98.5, -2.0), (98.3, -4.4), (109.2, -5.4), (109.7, 0.4),
           (123.1, -0.8), (125.4, -4.9), (130.8, -5.9), (132.4, -11.7), (131.3, -12.0), (134.1, -22.1), (135.2, -21.8),
           (137.0, -28.3), (134.3, -29.0), (134.9, -31.1), (133.9, -31.4), (138.3, -47.1), (139.5, -46.8),
           (139.8, -47.8), (151.8, -44.3), (151.4, -43.0), (181.0, -34.6), (181.2, -35.2), (182.7, -34.7),
           (182.9, -35.6), (193.6, -32.4), (192.7, -29.5), (193.9, -29.1), (190.6, -17.9), (193.8, -17.0),
           (192.6, -12.9), (189.4, -13.8), (186.6, -4.1), (185.5, -4.4), (184.8, -1.9), (182.8, -2.5), (182.5, -1.6),
           (171.8, -4.8), (172.0, -5.7), (170.5, -6.1), (171.5, -9.4), (162.3, -12.0), (164.8, -20.5), (152.8, -24.0),
           (150.8, -17.2), (153.1, -16.5), (150.1, -6.2), (147.3, -7.0), (145.3, -0.5), (148.2, 0.3), (145.5, 9.1),
           (144.0, 8.7), (141.9, 16.0), (138.4, 15.0), (138.9, 19.9), (132.9, 20.9), (133.7, 27.5), (112.1, 29.6),
           (112.0, 28.0), (58.5, 32.1), (57.7, 25.4), (49.0, 26.5), (49.0, 27.6), (6.1, 32.2), (5.9, 31.1),
           (-19.7, 33.5), (-19.3, 38.1), (-25.8, 38.7), (-25.4, 42.5), (-24.5, 42.4), (-24.2, 44.7), (-23.1, 44.6),
           (-22.1, 53.2), (-23.3, 53.4), (-23.1, 54.7), (-25.1, 54.9), (-25.0, 56.1), (-42.9, 58.0), (-43.1, 56.3),
           (-44.6, 56.5), (-44.8, 54.9), (-46.0, 55.0), (-46.9, 46.1)]

# The north wing as mapped (way 1492880806), in its own frame.
NORTH = [(40.1, 19.5), (39.3, 16.1), (34.2, 13.6), (32.9, -4.5), (31.7, -4.3), (30.7, -10.1), (33.9, -10.9),
         (34.9, -12.5), (31.2, -29.4), (20.1, -29.3), (18.1, -27.0), (-30.8, -23.0), (-32.9, -25.2), (-44.1, -24.0),
         (-46.6, -18.3), (-48.0, -18.4), (-49.3, -11.2), (-47.6, -8.8), (-55.6, 29.5), (-58.1, 30.3), (-59.6, 37.4),
         (-57.7, 41.1), (-41.8, 44.4), (-38.1, 43.0), (-36.6, 35.9), (-37.3, 27.7), (-30.7, 29.3), (-29.8, 24.7),
         (-3.3, 32.0), (29.9, 38.8), (31.6, 30.6), (26.2, 29.5), (29.0, 16.9)]

# The central body as mapped (way 1492310387), in its frame.
CENTRAL = [(98.4, -2.6), (109.4, -3.5), (109.8, 0.7), (137.0, -1.9), (138.9, 19.9), (132.9, 20.9), (133.7, 27.5),
           (112.1, 29.6), (112.0, 28.0), (58.5, 32.1), (57.7, 25.4), (40.5, 28.5), (39.5, 19.4), (34.0, 19.9),
           (32.8, 7.1), (59.4, 5.2), (59.1, 1.3), (70.4, 0.4), (70.6, 3.3), (98.7, 0.7)]

# The south wing's ground floor as mapped (way 1476782273), in its frame.
SOUTH = [(133.7, -67.5), (161.1, -67.9), (161.3, -55.7), (176.2, -55.9), (177.2, -58.5), (177.0, -84.6),
         (175.7, -87.6), (164.5, -87.6), (162.9, -86.0), (119.7, -86.6), (118.5, -85.5), (118.8, -69.2),
         (122.8, -67.1), (123.0, -60.4), (123.4, -43.9), (118.5, -41.4), (117.5, -36.7), (130.5, -41.9),
         (134.2, -32.7)]


def draw(h):
    c, n, s = h.site(163), h.site(145), h.site(180)
    part = h.part
    p = []
    # The central body: the court front with its giant order, the attic storey, a low roof behind the balustrade.
    p.append(part(c.ring(CENTRAL), 0, 18.0))
    p.append(part(c.box(36, 135, 1.5, 27), 18.0, 21.5))
    p.append(part(c.box(42, 130, 5, 24), 21.5, 23.0, 1.5, 'hipped'))
    # The two end pavilions of the court front, standing a little above the attic under low pyramidal roofs.
    p.append(part(c.box(59, 70.4, 0.4, 13), 0, 23.5))
    p.append(part(c.box(98.4, 109.6, -3.3, 13), 0, 23.5))
    p.append(part(c.box(60, 69.4, 1.4, 12), 23.5, 25.5, 2.0, 'pyramidal'))
    p.append(part(c.box(99.4, 108.6, -2.3, 12), 23.5, 25.5, 2.0, 'pyramidal'))
    # The north end of the central body, where it turns into the north wing (lower, its front set back).
    p.append(part(c.box(33, 40, 7, 28), 18.0, 21.5))
    # The north wing: the body, its attic, hipped ranges round a glazed court, the raised hall in the middle.
    p.append(part(n.ring(NORTH), 0, 18.0))
    p.append(part(n.box(-46, 30, -22, 28), 18.0, 21.5))
    p.append(part(n.box(-57, -40, 31, 41), 18.0, 21.5))
    p.append(part(n.box(-44, 28, -20, 26), 21.5, 25.0, 3.5, 'hipped'))
    p.append(part(n.box(-22, -1, -13, 7), 21.5, 27.0, 5.5, 'hipped'))
    # The south wing: a low ground floor over the whole, the Throne Hall range on Calea Victoriei, the lower ranges to
    # its north (joining the central body) and south.
    p.append(part(s.ring(SOUTH), 0, 5.0))
    p.append(part(s.box(119.5, 177, -87, -68), 0, 18.5))
    p.append(part(s.box(121, 175.5, -85, -70), 18.5, 22.5, 4.0, 'hipped'))
    p.append(part(s.box(119.5, 134, -68, -40), 0, 15.0))
    p.append(part(s.box(120.5, 133, -68, -42), 15.0, 17.5, 2.5, 'hipped'))
    p.append(part(s.box(161.5, 176.5, -68, -56), 0, 15.0))
    p.append(part(s.box(162.5, 175.5, -68, -57), 15.0, 17.5, 2.5, 'hipped'))
    # Its mark: the court front, the two end pavilions above the attic and the giant order between them.
    mark = ['##.......##',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '#.#######.#']
    # The court front faces east-north-east (bearing 73): the camera looks along 253, from Calea Victoriei.
    return {'o': [c.ring(OUTLINE)], 'p': p, 'v': 253, 'g': mark}
