"""The Museum of Modern Art, Kamakura and Hayama: the Hayama building, 2208-1 Isshiki, Hayama, above the beach.

Plain stone-faced boxes stand round a court open to the sea. A box of milky glass, its upper floor carried forward over a recessed
entrance, faces the road; galleries lie behind it and along the east and south, with long skylights on the east roof. On the west
stand a small separate block and a low glazed restaurant that reaches out over the slope, joined by thin canopies.
Plan: OpenStreetMap (way 244789179) and the mapping agency's aerial picture, which agree. The city has no measured model.
No height is published. They come from fitting a camera to a photograph from the hill behind (within about 1 m of each other),
then set about 1 m higher after a close view of the entrance: glass box from 3.3 to 8.3 m, east wing 7.9 m, middle 10 m, south wing
9.8 m, west block 7.2 m. The restaurant and canopies (3.1 to 3.8 m) are judged by eye. Ground: the court, 14.3 m above the sea
by 1 m laser; the road side lies about 2.5 m lower and is not drawn. The museum's older buildings in Kamakura are not drawn.
`along` runs east (bearing 83), `out` runs south, away from the road.
"""


def draw(h):
    s = h.site(83, 35.26488, 139.57669)
    part, box = h.part, s.box
    p = []

    def add(a0, a1, o0, o1, base, top):
        p.append(part(box(a0, a1, o0, o1), base, top))

    # The glass box over the recessed entrance, and the window box standing forward of it.
    add(1.5, 18.5, -37.6, -30, 0, 3.3)
    add(0, 20.4, -40.2, -28, 3.3, 8.3)
    add(6, 14.7, -44.2, -40.2, 0, 7.2)
    # The middle, with the lower bay for machinery beside it.
    add(0, 14, -28, 4, 0, 10)
    add(14, 20.4, -28, -23, 0, 10)
    add(14, 20.4, -23, 2, 0, 7.6)
    add(14, 20.4, 2, 6, 0, 10)
    # The east wing and its skylights.
    add(20.4, 34.2, -28, 20.5, 0, 7.9)
    add(23.7, 30.5, -23, 2, 7.9, 9.5)
    for o0, o1 in ((5, 9), (10.4, 13), (15.3, 19)):
        add(20.8, 32.5, o0, o1, 7.9, 9.7)
    # The south wing and its lower front of glass towards the court.
    add(-23.3, 20.4, 4, 20.6, 0, 9.8)
    add(-19.6, 0, -2.5, 4, 0, 7.4)
    # The west block and the restaurant.
    add(-25, -17.5, -48.5, -13.8, 0, 7.2)
    add(-42.7, -25, -14.3, -10.5, 0, 3.4)
    add(-44, -19.5, -15, -9.8, 3.4, 3.8)
    # The canopies: from the drive to the entrance, along the open side of the court, and beside the west block.
    for a0, a1, o0, o1 in ((20.4, 44, -39.6, -37.2), (-16, 0, -39.6, -37.2), (-19.5, -16, -39.6, -2.5), (-16, 0, -29.8, -27.6)):
        add(a0, a1, o0, o1, 3.1, 3.3)
    for a, o in ((26, -38.4), (32, -38.4), (38, -38.4), (43.5, -38.4), (-8, -38.4), (-16.4, -38.4), (-16.4, -28.7), (-16.4, -19), (-16.4, -10), (-8, -28.7)):
        add(a - 0.2, a + 0.2, o - 0.2, o + 0.2, 0, 3.1)
    add(-15.3, 0, -40.5, -40.1, 0, 1)
    o = [s.ring([(-25, -48.5), (-17.5, -48.5), (-17.5, -40.5), (6, -40.5), (6, -44.2), (14.7, -44.2), (14.7, -40.2), (20.4, -40.2), (20.4, -28), (34.2, -28), (34.2, 20.5),
                 (-23.3, 20.6), (-23.3, -10), (-42.7, -10.4), (-42.7, -14.4), (-25, -14.4)])]
    # The glass box over its dark entrance, with a gallery box on either side.
    mark = ['...######..',
            '...######..',
            '#########..',
            '#########..',
            '#########.#',
            '###.#.#.#.#',
            '###.#.#.###',
            '###########']
    # From the hill across the road.
    return {'o': o, 'p': p, 'v': 190, 'g': mark}
