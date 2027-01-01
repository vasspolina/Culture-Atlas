"""Turks and Caicos National Museum, Grace Bay campus, The Village at Grace Bay, Providenciales.

From photographs of the two buildings of the campus (tcmuseum.org's page on the campus signs, Dreamstime and
Tripadvisor pictures captioned as the museum in Providenciales): the Museum Development Centre, a one-storey
cottage with a vented gable to the front, a metal-roofed porch on white posts across the front and a slatted
pergola down one side, its sign naming the museum foundation; and beside it the Caicos Heritage House, a
small whitewashed hut under a thatched ridge roof. The plans are the two outlines OpenStreetMap maps at the
pin, 11 by 13 m and 9 by 5 m; the Esri aerial view (zoom 18 only, blurred) shows both roofs. Heights are read
from the photographs against the doors: the cottage's eaves about 3.2 m and ridge about 5.6 m, the hut's
eaves about 2.4 m and ridge about 4 m. That the cottage fronts north-north-west, towards the hut and the
road, with the pergola on its east side, is read from the pale strip beside its roof in the aerial view.
`along` runs east-north-east, `out` runs south-south-east.
"""


def draw(h):
    s = h.site(64, 21.789514, -72.184215)
    part = h.part
    p = []
    # The Museum Development Centre: the cottage, its ridge running back from the gabled front.
    p.append(part(s.box(-5.7, 2.8, 10.0, 20.2), 0, 5.6, 2.4, 'gabled'))
    # Its porch across the front, on posts.
    p.append(part(s.box(-5.7, 2.8, 7.5, 10.0), 2.8, 3.2))
    for a in (-5.7, -2.9, -0.1, 2.55):
        p.append(part(s.box(a, a + 0.25, 7.5, 7.75), 0, 2.8))
    # The pergola down the east side.
    p.append(part(s.box(2.8, 5.6, 7.5, 16.0), 2.7, 2.9))
    for o in (7.5, 11.6, 15.75):
        p.append(part(s.box(5.35, 5.6, o, o + 0.25), 0, 2.7))
    # The Caicos Heritage House, thatched.
    p.append(part(s.box(-5.9, 3.5, -0.9, 4.4), 0, 4.0, 1.6, 'gabled'))
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the road side: the camera looks south-south-east.
    return {'o': [s.box(-5.7, 5.6, 7.5, 20.2), s.box(-5.9, 3.5, -0.9, 4.4)], 'p': p, 'v': 154, 'g': mark}
