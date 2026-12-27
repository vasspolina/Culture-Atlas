"""Museo Sugbo, Cebu City: the former provincial jail, Carcel de Cebu, a walled compound of coral-stone buildings.

Plan: OpenStreetMap's buildings and the line of the compound wall, set against Esri's aerial. Shapes: Flickr photographs
of the front on M.J. Cuenco Avenue, of the small court behind it, and of each side of the big square behind that. In
front stands the two-storey main building under a hipped roof; two flat-topped wings run back from it either side of a
small court, up to the old inner wall and its gate; on the square stand the National Museum's one-storey hall (south),
a narrow two-storey building with a railed roof (east) and a long low hall (north). No height is published: eaves of the
main building about 8.2 m, its ridge 10.8 m, the walls 4.2 m, the east building 7.4 m, all estimated from doors and
storeys. The north hall and the low ranges north and south of the main building were seen only from above.
Sheds against the wall are left out.
`along` runs south with the street front (bearing 171.5), `out` runs west to the street, both from the pin.
"""


def draw(h):
    s = h.site(171.5, 10.3038468, 123.906731)
    part = h.part
    p = []
    # The main building: stone below, plaster above, wide eaves, hipped roof; the gate bay comes forward a little.
    p.append(part(s.box(-11.7, 10.0, 21.5, 31.0), 0, 4.2))
    p.append(part(s.box(-11.9, 10.2, 21.4, 31.2), 4.2, 4.6))
    p.append(part(s.box(-11.7, 10.0, 21.5, 31.0), 4.6, 8.2))
    p.append(part(s.box(-13.0, 11.3, 20.3, 32.3), 8.2, 10.8, 2.6, 'hipped'))
    p.append(part(s.box(-3.4, 1.7, 31.0, 31.5), 0, 5.2))
    # The two wings behind it and the bridge between them over the way to the square.
    p.append(part(s.box(-11.7, -2.6, 11.4, 21.5), 0, 4.2))
    p.append(part(s.box(2.2, 9.3, 11.4, 21.5), 0, 4.2))
    p.append(part(s.box(-2.6, 2.2, 11.4, 13.0), 3.6, 4.3))
    p.append(part(s.box(-2.6, 2.2, 20.2, 21.5), 3.6, 4.2))
    # Low ranges either side.
    p.append(part(s.box(-27.2, -16.0, 12.0, 20.5), 0, 3.8))
    p.append(part(s.box(-31.0, -13.0, 20.5, 27.5), 0, 5.2, 1.6, 'gabled'))
    p.append(part(s.box(11.3, 26.2, 11.8, 22.9), 0, 5.0, 1.4, 'gabled'))
    # The compound wall and the old wall between the front buildings and the square.
    wall = ((-33.8, -33.2, -33.5, 35.0), (33.6, 34.2, -34.5, 37.5), (-30.5, 31.0, -38.4, -37.8),
            (-33.5, -11.7, 10.8, 11.4), (9.3, 33.8, 10.8, 11.4))
    for b in wall:
        p.append(part(s.box(*b), 0, 4.2))
    # South side of the square: the National Museum's hall, a low roof with a flat front edge.
    p.append(part(s.box(16.7, 29.4, -22.2, 6.2), 0, 5.2))
    p.append(part(s.box(16.0, 30.0, -22.8, 6.8), 5.2, 6.8, 1.2, 'gabled'))
    # East side: the ground storey with its awning, the storey above, the rail round the roof, the pergola at the north end.
    p.append(part(s.box(-13.5, 12.0, -25.7, -21.5), 0, 3.5))
    p.append(part(s.box(-13.5, 12.0, -21.5, -19.9), 2.5, 2.8))
    p.append(part(s.box(-8.5, 10.8, -25.7, -21.5), 3.5, 7.2))
    p.append(part(s.box(-8.7, 11.0, -25.9, -21.3), 7.2, 7.4))
    for b in ((-8.5, 10.8, -21.6, -21.4), (-8.5, 10.8, -25.8, -25.6), (-8.5, -8.3, -25.8, -21.4), (10.6, 10.8, -25.8, -21.4)):
        p.append(part(s.box(*b), 7.9, 8.1))
    p.append(part(s.box(-13.5, -8.5, -25.7, -21.5), 6.2, 6.5))
    for a in (-13.3, -11.0):
        for o in (-25.5, -21.8):
            p.append(part(s.box(a, a + 0.4, o, o + 0.4), 3.5, 6.2))
    # North side: the long low hall.
    p.append(part(s.box(-27.7, -16.0, -17.7, 5.9), 0, 6.0, 1.6, 'gabled'))
    ground = [(-30.3, -38.1), (28.7, -39.0), (32.0, -38.6), (34.0, -36.8), (34.7, -34.1), (33.7, 37.9), (-28.6, 38.3), (-30.8, 37.4),
              (-32.5, 34.9), (-34.1, -33.2)]
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#..###..#.',
            '.#.##.##.#.',
            '.####.####.']
    return {'o': [s.ring(ground)], 'p': p, 'v': 70, 'g': mark}
