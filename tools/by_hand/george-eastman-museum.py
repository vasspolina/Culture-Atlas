"""George Eastman Museum, 900 East Avenue, Rochester (house by J. Foster Warner, 1905; Dryden Theatre, 1951; archive
building, 1989; entrance beside the theatre, 2020).

The plan is OpenStreetMap's outline with the roofs measured inside it from an aerial photograph (Esri World Imagery, 0.22
m to the pixel). The house front comes from "George-Eastman-House=Exterior.JPG" on Wikimedia Commons, and its heights are
estimates from the storeys there. The buildings behind it were seen only from above, so their heights are guesses.
`q` takes pixels of the aerial turned square to the house: `along` runs with the front, west to east (bearing 108),
`out` runs from the garden behind it towards East Avenue.
"""


def draw(h):
    s = h.site(108, 43.1526, -77.5801)
    m = 200 / 900

    def q(a0, a1, o0, o1):
        return s.box(a0 * m, a1 * m, o0 * m, o1 * m)

    part = h.part
    p = [
        # The house: two storeys and a steep roof with a railed deck on top.
        part(q(-55, 105, 226, 281), 0, 13.2, 4.4, 'mansard'),
        part(q(-20, 72, 246, 262), 13.2, 14.1),
    ]
    # Its brick end walls, stepping up with the roof to a pair of chimneys each.
    for a in (-56, 102):
        p += [part(q(a, a + 4, 226, 281), 0, 9.2), part(q(a, a + 4, 232, 275), 9.2, 11.6),
              part(q(a, a + 4, 237, 270), 11.6, 13.8),
              part(q(a, a + 5, 238, 244), 13.8, 16.4), part(q(a, a + 5, 263, 269), 13.8, 16.4)]
    # The portico: steps, four columns, and a pediment whose roof runs back into the main one.
    p.append(part(q(3, 47, 281, 297), 0, 0.9))
    for a in (7, 18.5, 31.5, 43):
        p.append(part(s.circle(a * m, 292.5 * m, 0.45, 12), 0.9, 7.9))
    p.append(part(q(4, 46, 247, 295), 7.9, 12.2, 3.0, 'gabled'))
    p += [
        # The wing behind it, the flat-roofed conservatory side, and the porch to the garden.
        part(q(-45, 14, 66, 226), 0, 12.0, 3.6, 'gabled'),
        part(q(14, 39, 150, 226), 0, 8.6),
        part(q(14, 27, 133, 150), 0, 8.6),
        part(q(-82, -45, 187, 222), 0, 4.6),
        # The long tiled block across the end of the wing.
        part(q(-132, 17, -4, 66), 0, 11.6, 5.0, 'gabled'),
        part(q(-144, -132, 0, 50), 0, 4.2),
        # The entrance of 2020 and the flat roofs between it and the block, with the glass bay on the garden.
        part(q(-148, -92, -97, -60), 0, 5.0),
        part(q(-130, -92, -85, -4), 0, 6.4),
        part(q(-92, 13, -90, -4), 0, 6.4),
        part(q(-60, -22, -72, -18), 6.4, 7.6),
        part(q(8, 38, -66, -7), 0, 6.6, 1.6, 'hipped'),
        # The theatre.
        part(q(-97, 13, -232, -150), 0, 8.0),
        part(q(-97, 13, -150, -90), 0, 8.0),
        part(q(-97, -60, -150, -88), 8.0, 11.0, 2.4, 'gabled'),
        part(q(-52, -16, -124, -103), 8.0, 9.6),
        # The archive building: flat roofs either side of one long pitched roof.
        part(q(-69, 13, -402, -232), 0, 7.4),
        part(q(13, 163, -364, -211), 0, 7.4),
        part(q(13, 115, -407, -364), 0, 7.4),
        part(q(-20, 25, -424, -214), 0, 11.8, 3.6, 'gabled'),
        part(q(-50, -10, -330, -312), 7.4, 10.0, 1.6, 'gabled'),
        part(q(15, 72, -330, -312), 7.4, 10.0, 1.6, 'gabled'),
        part(q(41, 100, -211, -192), 0, 5.0),
    ]
    outline = s.ring([(a * m, o * m) for a, o in (
        (3, 297), (47, 297), (47, 281), (106, 281), (106, 226), (39, 226), (39, 150), (27, 150), (27, 133), (14, 133), (14, 66),
        (17, 66), (17, -7), (38, -7), (38, -66), (13, -66), (13, -211), (41, -211), (41, -192), (100, -192), (100, -211),
        (163, -211), (163, -364), (115, -364), (115, -407), (25, -407), (25, -424), (-20, -424), (-20, -402), (-69, -402),
        (-69, -232), (-97, -232), (-97, -97), (-148, -97), (-148, -60), (-130, -60), (-130, 0), (-144, 0), (-144, 50),
        (-132, 50), (-132, 66), (-45, 66), (-45, 187), (-82, 187), (-82, 222), (-56, 222), (-56, 281), (3, 281))])
    # The house front: chimneys, the roof, and the columned portico under its pediment.
    mark = ['#.........#',
            '###########',
            '#....#....#',
            '#...###...#',
            '#..#####..#',
            '###########',
            '#..#.#.#..#',
            '##.#.#.#.##',
            '#..#.#.#..#',
            '##.#.#.#.##',
            '###########']
    return {'o': [outline], 'p': p, 'v': 18, 'g': mark}
