"""Udmurt Republican Museum of Fine Arts (the Kholmogorov museum), ulitsa Kirova 128, Izhevsk.

A detached two-storey building with a carved attic, low and pointed, over the middle of the street front and a low hipped
metal roof. The museum's own site gives two storeys and 770.6 square metres. The ten columns of the front are
half-columns on the wall, decoration, and are left out.

Measured: the front and the width (34.6 m), from OpenStreetMap (way 59195140). Its depth there, 20 m, takes in the
shadow behind the building; the satellite picture shows about 17 m, which is used here. The mapped notch in the front is
the steps at the door, not a porch.
Photographs: Wikimedia Commons (both street corners), Israpaint (the front head on), Arthive, Tripadvisor. Scaled from
the head-on one against the width: base 1 m, wall to 7.9 m, cornice 9.5 m, attic 11.5 m at its point. The two box
dormers are in the photograph from the east; their size is estimated, and so is the rise of the roof, which barely shows
from the street. The back is plain here because no photograph shows it.

`along` runs east with the front (bearing 83.3), `out` runs south, to ulitsa Kirova.
"""

B = 83.3


def draw(h):
    s = h.site(B, 56.860937, 53.205841)
    part, box = h.part, s.box
    c = -15.2                       # the middle of the front, where the door is
    p = [
        part(box(-32.4, 2, -34.2, -17.2), 0, 7.9),
        # The base, the entablature and cornice, the roof.
        part(box(-32.6, 2.2, -34.4, -16.4), 0, 1),
        part(box(-32.6, 2.2, -34.4, -16.5), 7.9, 9),
        part(box(-33.1, 2.7, -34.9, -16), 9, 10.7, 1.2, 'hipped'),
        # The attic over the middle.
        part(box(c - 4.8, c + 4.8, -18.2, -16.7), 9.5, 11),
    ]
    g = part(box(c - 4.8, c + 4.8, -18.2, -16.7), 11, 11.5, .5, 'gabled')
    g[5] = B
    p.append(g)
    # The two box dormers.
    for a in (c - 8.5, c + 8.5):
        p.append(part(box(a - 1, a + 1, -20.5, -17.4), 9.5, 10.9))
    # The steps.
    p.append(part(box(c - 2.7, c + 2.7, -16.4, -14.9), 0, .9))
    p.append(part(box(c - 2.7, c + 2.7, -14.9, -13.6), 0, .5))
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
