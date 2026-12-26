"""MOA Museum of Art, Atami (1982): the main building on its hill above the bay.

Plain sandstone boxes with flat roofs, stepped along the hillside: the hall with four great windows and a row of small slits
over the sea, the gallery block beside it with a pale-roofed range in front, a covered way between them, and a block behind.
Sources: OpenStreetMap does not map this building, so the plan is read off the GSI aerial (about 0.5 m a pixel; every corner
is within 1 or 2 m); photographs from the lawn and the stair (Wikimedia Commons, "231007 MOA Museum of Art Atami Japan07s3.jpg"
and "09s3", "MOA Museum of Art-P1010906.JPG"). No height was found published: 15 m is worked out from the perspective of the
sea front, whose 47 m length is measured; the other heights are judged from it. The north block and the glazed way beside it
are seen only from the air and their heights are guesses. The ground falls steeply to the
south-east; here it is drawn level, so the outdoor stair is left out, as are the entrance downhill and its underground
escalators, the tea houses and the Kyusei Hall.
`along` runs north-east with the sea front, `out` south-east toward the sea, from the pin, which is on the building.
"""


def draw(h):
    s = h.site(37, 35.109313, 139.075204)
    part = h.part
    p = []
    # The hall over the sea: the body, then its front wall with the four windows left open between piers.
    p.append(part(s.ring([(8.5, -12.6), (38, -12.6), (38, 9.8), (45.4, 9.8), (45.4, 27.7), (-2.6, 27.7), (-2.6, 10), (8.5, 10)]), 0, 14.4))
    f0, f1 = 27.7, 29.0
    p.append(part(s.box(-2.6, 45.4, f0, f1), 0, 1.2))
    p.append(part(s.box(-2.6, 45.4, f0, f1), 9.6, 15.0))
    for a0, a1 in ((-2.6, 0.2), (7.6, 8.9), (16.3, 17.6), (25.0, 26.3), (33.7, 45.4)):
        p.append(part(s.box(a0, a1, f0, f1), 1.2, 9.6))
    # Its parapet on the other sides.
    for b in ((-2.6, -1.8, 10, f0), (44.6, 45.4, 9.8, f0), (8.5, 38, -12.6, -11.8), (37.2, 38, -11.8, 9.8)):
        p.append(part(s.box(*b), 14.4, 15.0))
    p.append(part(s.box(38.5, 43.5, 13, 18), 14.4, 16.2))
    # The gallery block to the south-west, the range in front of it, and the plant yard at its far end.
    p.append(part(s.ring([(-1.9, -11.8), (-1.9, -0.6), (-12.6, -0.6), (-12.6, 14), (-52.8, 14), (-52.8, 4), (-59, 4), (-59, -11.8)]), 0, 15.0))
    p.append(part(s.box(-53, -13, 14, 29.6), 0, 14.0))
    p.append(part(s.box(-72.2, -59, -11.8, 4), 0, 12.0))
    for b in ((-72.2, -71.4, -11.8, 4), (-71.4, -59, 3.2, 4), (-71.4, -59, -11.8, -11)):
        p.append(part(s.box(*b), 12.0, 15.0))
    # The covered way that bridges the gap between the two, with the open passage under it.
    p.append(part(s.box(-13, -2.6, 17.5, 22.3), 5.0, 10.0))
    p.append(part(s.box(-6, -1.9, -0.6, 10), 0, 5.0))
    # The long pale-roofed way along the back, the joint, and the north block with its roof plant.
    p.append(part(s.box(-15.4, 28, -21.2, -14), 0, 8.0))
    p.append(part(s.box(-1.9, 8.5, -14, -11.8), 0, 8.0))
    p.append(part(s.box(28, 38.8, -22.5, -12.6), 0, 11.0))
    p.append(part(s.box(24, 58.3, -50.6, -22.7), 0, 13.0))
    p.append(part(s.box(29, 37.5, -49, -39.5), 13.0, 15.0))
    # The low building on the terrace below, with its barrel of glass.
    p.append(part(s.ring([(15.6, 57), (15.6, 67.8), (-17.4, 68.8), (-17.4, 57.6)]), 0, 4.5))
    p.append(part(s.box(-3.5, 15.6, 53, 57), 0, 4.5, 2.0, 'round'))
    outline = s.ring([(-72.2, -11.8), (-15.4, -11.8), (-15.4, -21.2), (24, -21.2), (24, -50.6), (58.3, -50.6), (58.3, -22.7), (38.8, -22.7), (38.8, 9.8), (45.4, 9.8),
                      (45.4, 29), (-2.6, 29), (-2.6, 22.3), (-13, 22.3), (-13, 29.6), (-53, 29.6), (-53, 4), (-72.2, 4)])
    # From the lawn: the gallery block, the bridge, and the hall with its slits and four windows.
    mark = ['....#######',
            '###.#.#.#.#',
            '###.#######',
            '#####.#.#.#',
            '#####.#.#.#',
            '###.#.#.#.#',
            '###.#######']
    return {'o': [outline], 'p': p, 'v': 307, 'g': mark}
