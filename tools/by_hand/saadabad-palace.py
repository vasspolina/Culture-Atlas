"""Sa'dabad Palace, Tehran: the White Palace (Mellat), the largest of the complex and the one it is known by.

The complex is a wooded park of some twenty small museums over most of a kilometre, and the record's pin lies in the
middle of it, among trees. Drawn together they would open as specks, so only the White Palace stands here; the Green
Palace, 480 m to the north, is the other well-known one. The outline is OpenStreetMap's, checked against Esri's aerial
picture; the rest is from two photographs (Flickr) of the front and of the south side. The heights are estimates, scaled
from the mapped width of the front: wings about 15 m to the eaves, the middle 16.3 m, the low hipped roof to 18 m. The
depth of the porches, the stairs and the terraces is judged by eye. `along` runs up the long front (bearing 20), `out`
toward the garden it faces.
"""


def draw(h):
    p, part = [], h.part
    s = h.site(20, 35.81358, 51.42412)
    p.append(part(s.ring([(21.4, 19.5), (9.6, 19.5), (9.6, 16.5), (-9, 16.5), (-9, 19.5), (-20.8, 19.5), (-20.8, -20.5), (-8.1, -20.5),
                          (-8.1, -18.3), (6.3, -18.3), (6.3, -20.6), (21.4, -20.6)]), 0, 15.0))
    p.append(part(s.box(-22.0, 22.4, -21.6, 20.6), 15.0, 18.0, 2.7, 'hipped'))
    # its middle: three arches over an open porch, at the head of the stairs
    p.append(part(s.box(-9, 9.6, 16.5, 23.2), 0, 3.6))
    p.append(part(s.box(-9, 9.6, 16.5, 23.2), 8.6, 16.3))
    p.append(part(s.box(-9.8, 10.4, 5, 24.0), 16.3, 17.4, 0.7, 'hipped'))
    for a in (-8.6, -2.9, 3.5, 9.2):
        p.append(part(s.box(a - 0.6, a + 0.6, 21.9, 23.1), 3.6, 8.6))
    for i in range(3):
        p.append(part(s.box(-12 - i, 12.6 + i, 23.2 + 2.4 * i, 25.6 + 2.4 * i), 0, 2.7 - 0.9 * i))
    # the tall porch on its south end
    p.append(part(s.box(-25.6, -20.8, -13.3, 10.8), 0, 3.6))
    p.append(part(s.box(-26.4, -20.8, -14.0, 11.5), 13.6, 15.4))
    for i in range(6):
        o = -12.8 + i * 4.6
        p.append(part(s.box(-25.5, -24.7, o - 0.4, o + 0.4), 3.6, 13.6))
    p.append(part(s.box(-10, 14, -33, -20.6), 0, 2.4))        # the terrace behind
    p.append(part(s.box(-37, -25.6, -12, 8), 0, 2.0))         # the terrace below the porch
    white = s.ring([(21.4, 19.5), (12.6, 19.5), (12.6, 25.6), (14.6, 30.4), (-14, 30.4), (-12, 25.6), (-12, 19.5), (-20.8, 19.5), (-20.8, 10.8),
                    (-25.6, 8), (-37, 8), (-37, -12), (-25.6, -12), (-20.8, -13.3), (-20.8, -20.6), (-10, -20.6), (-10, -33), (14, -33), (14, -20.6), (21.4, -20.6)])
    # The White Palace's front: the raised middle with its arches and porch, the wings of windows, the stairs.
    mark = ['...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '####.#.####',
            '...#####...',
            '..#######..']
    return {'o': [white], 'p': p, 'v': 290, 'g': mark}
