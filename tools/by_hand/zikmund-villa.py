"""Zikmund Villa (Zikmundova vila), Zlin-Nivy, Zlebova 2894: a functionalist Bata house built 1934 to 1935 for the
district governor Josef Janustik, rebuilt from 1953 for the traveller Miroslav Zikmund by the architect Zdenek Plesnik,
who widened the corner bay on the garden side and added a glazed dining nook opening to a terrace.

Sources: the photograph of the west side, "Zikmundova vila.jpg" (2021), and the north side, "Zlin, Zikmundova
vila.JPG", both on Wikimedia Commons; Esri World Imagery of the roof; the footprint OpenStreetMap maps from the Czech
cadastre (way 56263061, "Zikmundova vila", wikidata Q31145495), an 11.4 by 10.9 m square that the aerial view shows
is the main two-storey block. The photographs show a rendered cube with a flat roof on a garden slope that falls to
the south and west: a slightly taller block at the north-west corner that runs a little west of the square, a glazed
ground floor (Plesnik's bay) projecting west of the upper storey on a stone basement, carrying a railed roof terrace,
the dining nook continuing it south of the square, and a small flat-roofed entrance porch on the north side.
No heights or dimensions are published: the storeys (basement and plinth 2.4 m, the glazed floor to 5.7 m, the main
roof 8.6 m, the north-west block 9.3 m, measured from the lowest, south-west grade, so the uphill side reads taller
than it is) and the porch (3 m) are estimated from the photographs, scaled by the windows; the plan of the bay, the
nook, the north-west block and the porch is taken from the aerial view.

`along` runs east (bearing 89) along the north wall of the cadastral square, from its north-west corner (along = 0)
to its east wall (along = 11.4); `out` runs south from the north wall (out = 0) to the south wall (out = 10.9), the
dining nook to 13.8; the west additions reach along = -2.6.
"""


def draw(h):
    s = h.site(89, 49.2342678, 17.6768344)
    part = h.part
    p = []
    square = [[17.6768344, 49.2342678], [17.6769901, 49.2342694], [17.676995, 49.2341717],
              [17.6768379, 49.2341702], [17.6768344, 49.2342678]]
    plinth, floor1, roof = 2.4, 5.7, 8.6
    # The main block: basement on the downhill side, two storeys, flat roof (the cadastral square).
    p.append(part(square, 0, roof))
    # The slightly taller block at the north-west corner, running west of the square.
    p.append(part(s.box(-2.6, 1.0, 0.3, 5.4), 0, 9.3))
    # Plesnik's glazed bay west of the upper storey and the dining nook south of the square, on a stone basement.
    p.append(part(s.box(-2.1, 0.2, 5.8, 10.9), 0, plinth))
    p.append(part(s.box(-1.9, 2.8, 10.9, 13.4), 0, plinth))
    p.append(part(s.box(-2.5, 0.2, 5.4, 10.9), plinth, floor1))
    p.append(part(s.box(-2.3, 3.2, 10.9, 13.8), plinth, floor1))
    # The railing round the roof terrace on top of them, drawn as a low rim.
    p.append(part(s.ring([(-2.5, 5.4), (-2.5, 13.8), (3.2, 13.8), (3.2, 10.9), (2.9, 10.9), (2.9, 13.5),
                          (-2.2, 13.5), (-2.2, 5.4)]), floor1, floor1 + 0.9))
    # The entrance porch on the north side, and a chimney on the roof.
    p.append(part(s.box(5.6, 8.4, -2.2, 0.0), 0, 3.0))
    p.append(part(s.box(5.4, 6.2, 4.6, 5.3), roof, roof + 1.0))
    o = s.ring([(0.0, 0.0), (5.6, 0.0), (5.6, -2.2), (8.4, -2.2), (8.4, 0.0), s.of(square[1]), s.of(square[2]),
                (3.2, 10.9), (3.2, 13.8), (-2.3, 13.8), (-2.3, 10.9), (-2.5, 10.9), (-2.5, 5.4), (-2.6, 5.4),
                (-2.6, 0.3), (0.0, 0.3)])
    mark = [
        '###........',
        '#########..',
        '##.#.#.##..',
        '#########..',
        '###########',
        '##..#..#..#',
        '##..#..#..#',
        '###########',
        '##.##...##.',
        '##.##...##.',
    ]
    return {'o': [o], 'p': p, 'v': 90, 'g': mark}
