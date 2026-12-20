"""Ein Haus WOBA, Im Surinam 126, Basel (Paul Artaria and Hans Schmidt, 1930, for the WOBA housing exhibition, Eglisee).

The house is one cell of a back-to-back terrace: a single row block, two storeys under a flat roof, its houses facing
west and east from a shared spine wall (the "Muehlhauser" plan of the association's 2018 catalogue, BSA). Sources: the
house as OpenStreetMap maps it (way 539774910, the entrance node tagged Im Surinam 126 on its west face) and the
fifteen terrace cells that share its walls; the association's photographs (the west facade of no. 126, two windows over
a door and a window, a chimney stub on the roof; the 1930 view down the street of a long flat-roofed row; the 1930
aerial of the estate). Published: 45 m2 of living space; the catalogue's plan, about 5.1 by 5.7 m inside. Estimated
from the photographs: the height to the roof edge, 6.4 m (about three door heights), and the chimneys, 0.7 m above it.
The OpenStreetMap cells are kept as mapped: about 5.4 m wide and 5.6 m deep, eight houses facing west and seven (the
south end one double) facing east, 43 m long and 11.5 m deep in all.

`along` runs up the row, north-north-east (bearing 14.5); `out` runs east, square to it, from the west facade (out = 0)
across the spine (out = 5.6) to the east facade (out = 11.2). The origin is the door of no. 126.
"""

# Each terrace cell as OpenStreetMap maps it, in metres (along, out) from the door of no. 126.
CELLS = [
    [(9.0, 5.4), (3.4, 5.5), (3.4, 0.0), (5.3, -0.1), (9.0, -0.1)],                   # no. 124
    [(9.0, 11.1), (5.2, 11.1), (3.5, 11.1), (3.4, 5.5), (9.0, 5.4)],                  # no. 122
    [(-23.4, 5.8), (-23.3, 11.4), (-32.4, 11.5), (-34.2, 11.5), (-34.3, 6.0), (-28.7, 5.9)],
    [(-28.7, 5.9), (-34.3, 6.0), (-34.3, 0.4), (-32.5, 0.4), (-28.7, 0.3)],
    [(-23.4, 5.8), (-28.7, 5.9), (-28.7, 0.3), (-26.9, 0.3), (-23.4, 0.3)],
    [(-18.0, 5.8), (-23.4, 5.8), (-23.4, 0.3), (-21.2, 0.2), (-18.0, 0.2)],
    [(-18.0, 5.8), (-18.0, 0.2), (-15.9, 0.2), (-12.7, 0.1), (-12.6, 5.7)],
    [(-1.9, 5.6), (-1.9, 0.0), (0.0, 0.0), (3.4, 0.0), (3.4, 5.5)],                   # no. 126, the museum house
    [(-7.3, 5.6), (-7.3, 0.1), (-5.3, 0.1), (-1.9, 0.0), (-1.9, 5.6)],                # no. 128
    [(-1.9, 11.2), (-1.9, 5.6), (3.4, 5.5), (3.5, 11.1), (-0.1, 11.2)],               # no. 120
    [(-7.3, 5.6), (-1.9, 5.6), (-1.9, 11.2), (-5.4, 11.2), (-7.3, 11.2)],
    [(-12.6, 5.7), (-12.7, 0.1), (-10.5, 0.1), (-7.3, 0.1), (-7.3, 5.6)],
    [(-12.6, 5.7), (-7.3, 5.6), (-7.3, 11.2), (-10.7, 11.3), (-12.6, 11.3)],
    [(-17.9, 11.3), (-18.0, 5.8), (-12.6, 5.7), (-12.6, 11.3), (-16.1, 11.3)],
    [(-23.3, 11.4), (-23.4, 5.8), (-18.0, 5.8), (-17.9, 11.3), (-21.7, 11.4)],
]
TOP = 6.4


def draw(h):
    s = h.site(14.5, 47.5721877, 7.6066482)
    part = h.part
    p = [part(s.ring(c), 0, TOP) for c in CELLS]
    # A chimney stub over the spine wall in the middle of each pair of houses.
    for a in (6.2, 0.75, -4.6, -9.95, -15.3, -20.7, -26.0, -31.5):
        p.append(part(s.box(a - 0.35, a + 0.35, 5.2, 6.0), TOP, TOP + 0.7))
    o = s.box(-34.3, 9.0, -0.1, 11.5)
    # Its mark: the row's flat-roofed two-storey face, windows in pairs, a chimney stub on the roof.
    mark = ['.....#.....',
            '###########',
            '#.#.##.#.##',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    # The west facade of no. 126, as in the association's photograph: the camera looks east-south-east.
    return {'o': [o], 'p': p, 'v': 104.5, 'g': mark}
