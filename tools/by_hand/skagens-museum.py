"""Skagens Museum, Skagen: the red-tiled brick house by Ulrik Plesner (1928) and the slate-clad wing by Friis & Moltke (2016).

The old house has a long low front on the street with a steep roof, a tall half-hipped cross gable and a small gabled dormer;
top-lit halls run back from it. A glass link joins it to the new wing, a bent dark block whose upper floor leans inward.

Plan: OpenStreetMap's outline; the old roofs were read off a satellite picture taken before the new wing was built, the new
roof off a drone photograph (Flickr). Photographs seen: both street fronts (Wikimedia Commons, LYTT). The south and east
sides of the old halls were seen only from above. Heights are estimated from doors and people in the photographs: the new
wing 8.8 m, the old ridge 8.3 m.

`along` runs a little north of east with the old street front, `out` to the south, away from the street.
"""


def draw(h):
    b = 78.5
    s = h.site(b, 57.7246, 10.5973)
    part, box = h.part, s.box
    outer = s.ring([(-47.6, -16.2), (-49.6, -19.7), (-43.9, -22.9), (-46, -26.6), (-41, -29.4), (-29, -7.9), (-21.6, -7.8), (-21.6, -8.5), (-16.2, -8.5),
                    (-16.2, -9.4), (-1.6, -9.4), (-1.5, -11.4), (7.1, -11.4), (7.1, -8.7), (21.1, -8.7), (21.1, -5.1), (22.8, -5), (22.8, -7), (28.8, -6.9),
                    (28.7, 1.7), (22.4, 1.7), (22.5, -2.6), (21.1, -2.6), (21.1, -1.2), (-1.9, -1.2), (-1.9, 19.5), (0, 19.5), (0, 32.2), (-3.6, 32.2),
                    (-3.6, 35.5), (-14.2, 35.5), (-14.2, 32), (-17.1, 32), (-17, 19.5), (-15.7, 19.5), (-15.7, 5.3), (-21.2, 5.3), (-21.1, 7.8), (-39.9, 7.9),
                    (-52, -13.7)])
    p = []

    def roofed(a0, a1, o0, o1, top, roof, shape, down=None):
        q = part(box(a0, a1, o0, o1), 0, top, roof, shape)
        q[5] = down
        p.append(q)

    # The new wing: a straight ground floor, and an upper floor stepped inward on the two sides that lean.
    tail = [(-39.9, 7.9), (-52, -13.7), (-47.6, -16.2), (-49.6, -19.7), (-43.9, -22.9)]
    p.append(part(s.ring([(-46, -26.6), (-41, -29.4), (-29, -7.9), (-21.6, -7.8), (-21.1, 7.8)] + tail), 0, 4.4))
    for d, z0, z1 in ((0, 4.4, 5.8), (.45, 5.8, 7.3), (.9, 7.3, 8.8)):
        p.append(part(s.ring([(-46, -26.6), (-41 - .87 * d, -29.4 + .49 * d), (-29 - .55 * d, -7.9 + d), (-21.6, -7.8 + d), (-21.1, 7.8)] + tail), z0, z1))
    # Its long rooflight and the plant on the roof.
    p.append(part(s.ring([(-43.8, -17.8), (-42.9, -18.3), (-32.6, .2), (-33.5, .7)]), 8.8, 9.5))
    p.append(part(box(-30, -23, 1.5, 3), 8.8, 9.6))
    # The glass link with the entrance.
    p.append(part(box(-21.6, -15.7, -8.5, 5.3), 0, 4.2))
    # The old street front: the main range, the half-hipped cross gable, the lower east range, the dormer, a chimney.
    roofed(-16.2, 0, -9.4, -.8, 8.3, 4.8, 'hipped')
    roofed(-1.6, 7.1, -11.4, -1.2, 8.6, 4.9, 'half-hipped', b)
    roofed(5, 21.1, -8.7, -1.2, 7.3, 4.0, 'gabled', b + 90)
    roofed(-7.6, -5, -9.6, -5.5, 6.9, 1.8, 'gabled', b)
    p.append(part(box(-3.4, -2.6, -5.5, -4.7), 7.5, 9.2))
    # The small hipped house joined at the east end.
    p.append(part(box(21.1, 22.8, -5, -2.6), 0, 2.8))
    roofed(22.6, 28.8, -7, 1.7, 6.0, 3.0, 'hipped')
    # The top-lit halls behind: a flat glazed middle with cross rooflights, a tiled lean-to on its west side.
    p.append(part(box(-10.2, -2, -2, 19.8), 0, 7.2))
    for i in range(7):
        p.append(part(box(-9.4, -2.8, 1.4 + 2.6 * i, 2.7 + 2.6 * i), 7.2, 7.9))
    for o0, o1 in ((-1, 4.6), (8, 19.5)):
        q = part(box(-15.7, -10.2, o0, o1), 0, 6.6, 3.4, 'skillion')
        q[5] = b + 180
        p.append(q)
    p.append(part(box(-15.7, -10.2, 4.6, 8), 0, 3.6))
    # The south hall under two crossing tiled roofs.
    roofed(-17, 0, 19.5, 32, 8.3, 4.6, 'hipped')
    roofed(-14.2, -3.6, 25, 35.5, 7.8, 4.2, 'gabled', b)

    # Its mark: the old house at the left with its gable, the dark leaning block at the right.
    mark = ['...........',
            '..#...#####',
            '.###..#####',
            '#######.#.#',
            '###########',
            '###########',
            '#.#.#######',
            '#.#.#.#.#.#']
    # From the street corner, looking south-west onto the entrance.
    return {'o': [outer], 'p': p, 'v': 200, 'g': mark}
