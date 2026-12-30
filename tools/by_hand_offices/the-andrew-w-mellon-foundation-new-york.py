"""The Mellon Foundation, New York: 140 to 146 East 62nd Street and, across their gardens, 151, 153 and 155 East 61st Street.
The street numbers are the foundation's own (Form 990-PF for 2022).

62nd Street: OpenStreetMap's four houses with its heights, 16.7 to 18.5 m, and five storeys, counted in a photograph of the
garden side (aro.net). No photograph of their street front was found, so that front has no detail.
61st Street, one building behind the walls of three houses (PBDW, 2006): the plan is OpenStreetMap's, 19.3 m wide, and so is
the height, 23.2 m. From photographs (Jonathan Wallen, pbdw.com; yorkeconstruction.com): nine windows across and five
storeys to the parapet, an addition set back above, three storeys of glass at the top of the garden side, a two-storey wing
into the garden with a terrace on it.
Estimated: the heights of the floors within the 23.2 m, how far the addition is set back, the machinery on the roof.
`along` runs southeast with 61st Street from the west corner, `out` runs towards the street, so the garden is at negative `out`.
"""


def draw(h):
    s = h.site(118.8, 40.763322, -73.966641)
    part, box = h.part, s.box
    W, D = 19.3, 17.3
    p = []
    for house in h.load('mellon-east-62nd-street.json'):
        for i in range(5):
            p.append(part(house['ring'], round(house['height'] * i / 5, 1), round(house['height'] * (i + 1) / 5, 1)))
    floors = [0, 3.9, 7.9, 11.2, 14.5, 17.8]
    for a, b in zip(floors, floors[1:]):
        p.append(part(box(0, W, -D, 0), a, b))
    p.append(part(box(0, W, -0.4, 0), 17.8, 18.8))                           # the parapet, and the mouldings under it
    p.append(part(box(0, W, 0, 0.2), 17.0, 17.3))
    p.append(part(box(0, W, 0, 0.15), 3.5, 3.9))
    p.append(part(box(0, W, -D, -4.0), 17.8, 20.5))                          # the addition
    p.append(part(box(0, W, -D, -4.0), 20.5, 23.2))
    for a, b, c in ((2.5, 6.5, 1.5), (9.5, 11.5, 2.2), (12.5, 18.0, 1.2)):
        p.append(part(box(a, b, -11, -7), 23.2, 23.2 + c))
    cols = [W / 3 * i + x for i in range(3) for x in (1.25, 3.2, 5.15)]
    # The street front: the windows, the arched ones of the ground floor lower, the door in the middle.
    for n, x in enumerate(cols):
        if n == 4:
            p.append(part(box(x - 0.9, x + 0.9, 0, 0.3), 0, 3.1))
        else:
            p.append(part(box(x - 0.5, x + 0.5, 0, 0.12), 0.9, 2.8))
        for base, tall in ((4.7, 2.5), (8.7, 1.9), (12.0, 1.9), (15.0, 1.7)):
            p.append(part(box(x - 0.45, x + 0.45, 0, 0.12), base, base + tall))
    # The garden side: two rows of windows, then glass between posts.
    for x in cols:
        for base in (8.7, 12.0):
            p.append(part(box(x - 0.45, x + 0.45, -D - 0.12, -D), base, base + 1.8))
    for i in range(7):
        x = (W - 0.3) * i / 6
        p.append(part(box(x, x + 0.3, -D - 0.3, -D), 14.5, 23.2))
    for z in (17.8, 20.5):
        p.append(part(box(0, W, -D - 0.2, -D), z - 0.8, z))
    # The wing into the garden, its terrace and the low room beside it.
    p.append(part(box(6.7, 13.8, -25.8, -D), 0, 4.2))
    p.append(part(box(6.7, 13.8, -25.8, -D), 4.2, 8.2))
    for a, b, c, d in ((6.7, 7.0, -25.8, -D), (13.5, 13.8, -25.8, -D), (7.0, 13.5, -25.8, -25.5)):
        p.append(part(box(a, b, c, d), 8.2, 9.0))
    for a, b in ((6.7, 8.0), (12.5, 13.8)):
        p.append(part(box(a, b, -26.1, -25.8), 0, 9.0))
    p.append(part(box(0, 6.7, -21.4, -D), 0, 3.6))
    mark = ['.#########.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#']
    return {'o': h.mapped['o'], 'p': p, 'v': 5, 'g': mark}
