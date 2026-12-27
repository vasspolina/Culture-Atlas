"""Udmurt Republican Museum of Fine Arts (the Kholmogorov museum), ulitsa Kirova 128, Izhevsk.

A detached two-storey building with ten engaged columns across the street front, a carved attic with a low pointed top
over the middle, and a hipped metal roof. The museum's own site gives two storeys and 770.6 square metres.

Measured: the front and the width (34.6 m), from OpenStreetMap (way 59195140). Its depth there, 20 m, takes in the
shadow behind the building; the satellite picture shows about 17 m, which is used here. The mapped notch in the front is
the steps at the door, not a porch. Estimated: the heights, scaled against the width from the museum's own line drawing
of the front: cornice 10.2 m, ridge 11.7 m, attic 12.4 m; the columns' places are from the same drawing.
Seen: the street front, in a photograph and in that drawing, and from above. The sides and the back are plain here
because no photograph shows them.

`along` runs east with the front (bearing 83.3), `out` runs south, to ulitsa Kirova.
"""

B = 83.3


def draw(h):
    s = h.site(B, 56.860937, 53.205841)
    part, box = h.part, s.box
    c = -15.2                       # the middle of the front, where the door is
    p = [
        part(box(-32.4, 2, -34.2, -17.2), 0, 8.7),
        # The base, the entablature and cornice, the roof.
        part(box(-32.6, 2.2, -34.4, -16.4), 0, 1),
        part(box(-32.6, 2.2, -34.4, -16.5), 8.7, 9.7),
        part(box(-33.1, 2.7, -34.9, -16), 9.7, 11.7, 1.5, 'hipped'),
        # The attic over the middle.
        part(box(c - 4.8, c + 4.8, -20.6, -16.7), 9.7, 11.8),
    ]
    g = part(box(c - 5, c + 5, -20.6, -16.5), 11.8, 12.4, .5, 'gabled')
    g[5] = B
    p.append(g)
    for k in (1.5, 4.45, 7.4, 10.3, 13.25):
        for a in (c - k, c + k):
            p.append(part(s.circle(a, -16.95, .45, 12), 1, 8.7))
    # The two small round-topped dormers.
    for a in (c - 8.5, c + 8.5):
        p.append(part(box(a - .7, a + .7, -20, -17.4), 10.2, 11.5, .5, 'round'))
    # The steps and the walls beside them.
    p.append(part(box(c - 2.4, c + 2.4, -16.4, -14.9), 0, .9))
    p.append(part(box(c - 2.4, c + 2.4, -14.9, -13.6), 0, .5))
    for a in (c - 2.7, c + 2.7):
        p.append(part(box(a - .3, a + .3, -16.4, -13.6), 0, 1.3))
    outline = s.ring([(-32.4, -17.2), (c - 3, -17.2), (c - 3, -13.6), (c + 3, -13.6), (c + 3, -17.2), (2, -17.2),
                      (2, -34.2), (-32.4, -34.2)])
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 353, 'g': mark}
