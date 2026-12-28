"""Bridport Arts Centre, South Street: a Wesleyan Methodist chapel of 1838 (James Wilson of Bath), set back from the
street behind a paved forecourt between two houses.

One tall stuccoed hall under a single slate roof, with a temple front: four flat pilasters, a full entablature and a
pediment as wide as the hall, and two fluted Ionic columns at the middle bay over a flight of steps; the back end
narrows, and a low range runs along the south side.

Measured: plan from OpenStreetMap (way 176386258); roofs from the Environment Agency's 1 m lidar surface, above the
forecourt (14.3 m above sea): ridge 13.1 m, eaves 10.2 m, side range 4.4 m. The two sources turn the building a few
degrees apart; the drawing takes the middle (bearing 101).
Estimated, scaled from straight-on photographs of the front (14.2 m wide): the pilasters, columns, entablature and steps.
Architect and date are from the listing (britishlistedbuildings.co.uk/101227853).
Seen: the front, straight on and from both sides; the back and sides only from the air.

`along` runs from the front to the back, east-south-east (bearing 101); `out` runs south; the front is at along = -7.6.
"""


def draw(h):
    s = h.site(101, 50.73305556, -2.75777778)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, across=0):
        p.append([[ring], base, top, rise, shape, None, across])

    # The hall, and its narrower back end with a hip.
    roof(box(-7.1, 12.6, -7.1, 7.1), 0, 13.1, 2.9, 'gabled')
    roof(box(9, 16.6, -3.8, 3.4), 0, 12.8, 1.9, 'hipped')
    # The temple front: pilasters, entablature, pediment.
    for o in (-6.7, -3.2, 3.2, 6.7):
        p.append(part(box(-7.5, -7, o - .45, o + .45), 0, 8.7))
    p.append(part(box(-7.6, -7, -7.2, 7.2), 8.7, 9.8))
    p.append(part(box(-7.9, -7, -7.5, 7.5), 9.8, 10.2))
    roof(box(-7.9, -6.6, -7.5, 7.5), 10.2, 13.3, 3.1, 'gabled', 1)
    # The two columns, on the head of the steps.
    p.append(part(box(-8.9, -7, -3, 3), 0, .4))
    p.append(part(box(-8.3, -7, -2.8, 2.8), .4, .9))
    for o in (-1.8, 1.8):
        p.append(part(s.circle(-7.4, o, .45, 14), .9, 8.7))
    # The low range along the south side.
    p.append(part(box(-1, 11.4, 7, 9.4), 0, 4.4))

    outline = s.ring([(-7.9, -7.3), (-7.9, 7.3), (-1, 7.3), (-1, 9.4), (11.4, 9.4), (11.4, 7.1), (12.6, 7.1), (12.6, 3.4),
                      (16.6, 3.4), (16.6, -3.8), (12.6, -3.8), (12.6, -7.3)])
    # The temple front: the wide pediment, the pilasters and the two columns about the door.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '...........',
            '###########',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 101, 'g': mark}
