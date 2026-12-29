"""Ernst Barlach Haus in the Jenischpark, Hamburg: Werner Kallmorgen, opened October 1962 (barlach-haus.de).
A low flat-roofed block of whitened brick, closed to the west but for one door, open to the south through seven tall
bays of glass; its court has a glass roof. A closed wing stands forward at the south-east, a lower one runs east.

Sources: Hamburg's open 1 m surface model of 2022 and the open LoD2 building model (basemap.de) for walls and levels;
Esri satellite picture; photographs of the west and south sides (barlach-haus.de, alamy.com, hamburg-alive.de) and one
old view from the east (the museum's). OpenStreetMap's outline lies about 2 m too far east and south.

Measured: block 26.2 x 36.7 m; roof edge 4.3 m above the lawn at the entrance, roof behind it 3.75 m, glass roof
5.4 m; wings 4.2 m and 1.4 m. The ground falls some 2 m to the east, so the east side stands taller than drawn and
the low east wing is really about 3.4 m high on its own side.
Estimated from photographs: the door, the bays, how far the glass stands back.

along runs from the entrance front to the east (bearing 83); out runs south. Heights from the lawn at the west front.
"""


def draw(h):
    s = h.site(83, 53.553611, 9.8675)
    P = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        P.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    d = .7                                                     # the glass stands back this far
    # The block: door cut in the west wall, south wall open between its two ends.
    P.append(h.part(s.ring([(-4.2, -18.8), (22, -18.8), (22, 17.9), (12.9, 17.9), (12.9, 17.9 - d), (-3.6, 17.9 - d), (-3.6, 17.9), (-4.2, 17.9),
                            (-4.2, 4.9), (-3.2, 4.9), (-3.2, 2.4), (-4.2, 2.4)]), 0, 2.7))
    P.append(h.part(s.ring([(-4.2, -18.8), (22, -18.8), (22, 17.9), (12.9, 17.9), (12.9, 17.9 - d), (-3.6, 17.9 - d), (-3.6, 17.9), (-4.2, 17.9)]),
                    2.7, 3.75))
    box(-3.6, 12.9, 17.9 - d, 17.9, 0, .25)
    for i in range(1, 7):
        a = -3.6 + 16.5 * i / 7
        box(a - .15, a + .15, 17.9 - d, 17.9, .25, 3.75)
    box(-3.6, 12.9, 17.9 - d, 17.9, 3.75, 4.3)                 # roof edge on the four sides
    box(12.9, 22, 17.5, 17.9, 3.75, 4.3)
    box(-4.2, -3.6, -18.8, 17.9, 3.75, 4.3)
    box(21.6, 22, -18.4, 17.5, 3.75, 4.3)
    box(-3.6, 22, -18.8, -18.4, 3.75, 4.3)
    box(3, 19.6, -10.3, 0, 3.75, 5.4, 1.45, 'gabled')          # glass roof of the court
    box(22, 23.6, -.9, 5.7, 0, 4.2)
    box(12.9, 27.1, 17.9, 28.2, 0, 4.2)                        # south-east wing
    box(23.6, 39.3, -17.9, -9.9, 0, 1.4)                       # low east wing
    box(22, 23.6, -17.9, -9.9, 0, 1.4)
    o = s.ring([(-4.2, -18.8), (22, -18.8), (22, -17.9), (39.3, -17.9), (39.3, -9.9), (22, -9.9), (22, -.9), (23.6, -.9), (23.6, 5.7),
                (22, 5.7), (22, 17.9), (27.1, 17.9), (27.1, 28.2), (12.9, 28.2), (12.9, 17.9), (-4.2, 17.9)])
    return {
        'o': [o],
        'p': P,
        'v': 45,            # from the park to the south-west: the closed front and the glass side
        'g': ['...##......',
              '.#######...',
              '###########',
              '#####.#.#.#',
              '#.###.#.#.#',
              '#.###.#.#.#',
              '..###.#.#.#'],
    }
