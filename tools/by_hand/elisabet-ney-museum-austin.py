"""Elisabet Ney Museum, 304 East 44th Street, Austin: Formosa, the limestone studio (1892) and house of the sculptor
Elisabet Ney, a small castle with one square tower.

The studio with a temple porch stands in the middle, a low room on its west side, the two-storey house with the tower on
its east side; a balcony hangs beside the tower over an open porch.

Measured, from the USGS laser scan of 2017 (USGS_LPC_TX_Central_B1), in metres above the ground at the porch: every wall
line (within about 0.5 m) and every height: low room 4.7, studio 5.7, house 7.9, tower parapet 11.2 with corner blocks to
12.4, porch eaves 4.7 and ridge 5.35, balcony floor 4, canopy over it 6.8. The outline of OpenStreetMap (way 381779152)
leaves out the front of the tower and the balcony. The tower against the house was checked on a straight-on photograph
(it gives 7.7 and 12.3). Estimated from photographs: the porch columns, the porch beam and the piers of the balcony.
Left out: machines and skylight on the studio, small battlements, railings, the flag.
The date is OpenStreetMap's. Seen: front and west side in photographs, all of it from the air; not the back.

`along` runs east-south-east with the front (bearing 120), `out` runs to East 44th Street.
"""


def draw(h):
    s = h.site(120, 30.30664, -97.72627)
    part, box = h.part, s.box
    p = [
        part(box(-12.5, -7.5, -5.1, .3), 0, 4.7),          # the low west room
        part(box(-7.5, .5, -6.8, 4.8), 0, 5.7),            # the studio
        part(box(.5, 9.8, -6.8, 3), 0, 7.9),               # the house
        part(box(.6, 5, 1.3, 5.9), 0, 11.2),               # the tower
    ]
    for a in (.6, 4):
        for o in (1.3, 4.9):
            p.append(part(box(a, a + 1, o, o + 1), 11.2, 12.4))
    # The temple porch before the studio.
    for a in (-4.7, -1.3):
        for o in (5.2, 7.5):
            p.append(part(s.circle(a, o, .22, 12), 0, 3.7))
    p.append(part(box(-5.1, -.9, 4.8, 7.9), 3.7, 4.7))
    p.append([[box(-5.1, -.9, 4.8, 7.9)], 4.7, 5.35, .65, 'gabled', None, 1])
    # The balcony beside the tower, on two piers, and the canopy over it.
    p.append(part(box(5, 8.2, 3, 5.7), 3.2, 4))
    p.append(part(box(5, 5.5, 4.9, 5.6), 0, 3.2))
    p.append(part(box(7.4, 8.2, 4.7, 5.6), 0, 3.2))
    p.append(part(box(5, 7.7, 3, 4.2), 6.5, 6.8))
    outline = s.ring([(-12.5, -5.1), (-7.5, -5.1), (-7.5, -6.8), (9.8, -6.8), (9.8, 3), (8.2, 3), (8.2, 5.7), (5, 5.7), (5, 5.9),
                      (.6, 5.9), (.6, 4.8), (-.9, 4.8), (-.9, 7.9), (-5.1, 7.9), (-5.1, 4.8), (-7.5, 4.8), (-7.5, .3), (-12.5, .3)])
    # The front: porch gable, tower, house.
    mark = ['......#.#..',
            '......###..',
            '......#.#..',
            '......###..',
            '...#..#####',
            '..###.###.#',
            '#########.#',
            '###.#.#####',
            '###.#.#.#.#',
            '###.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 48, 'g': mark}
