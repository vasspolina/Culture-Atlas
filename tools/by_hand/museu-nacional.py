"""Museu Nacional, Rio de Janeiro: the Paço de São Cristóvão, Quinta da Boa Vista (the house of Elias Antônio Lopes,
enlarged into the imperial palace by John Johnston from 1816, neoclassical design by Pedro José Pézerat 1826 to 1831,
facades made uniform by Manuel de Araújo Porto-Alegre from 1847; burned 2 September 2018, under reconstruction).

OpenStreetMap maps the palace (relation 11926476, "Paço de São Cristóvão") with a good outline: the east front with its
two projecting corner towers, the wider middle section, the open courtyard, the west wing. It gives no heights beyond
3 levels. The outline here is OpenStreetMap's (its corners, read in the frame below), checked against satellite imagery
(Esri World Imagery: the tile roofs of the towers and wings, the tree-filled courtyard, the inner court now roofed with
panels, the west wing under a temporary shed) and against two Commons photographs of the east front (Halley Pacheco de
Oliveira: square on, from the statue of D. Pedro II; and an oblique view from the forecourt) and an aerial view of the
park. Published: three storeys, two towers at the ends of the main facade. Estimated from the square-on photograph,
scaled by the mapped width of the front (74 m): the ranges about 17.5 m to the top of the balustrade, the towers about
19 m, the central pediment's apex about 19.5 m; the low hipped tile roofs behind the balustrade (about 3 m) from the
imagery. The tile roofs are drawn as they were before the fire and as they are being rebuilt.

`along` runs east-north-east (bearing 78.5) from the west wing to the main facade, which stands at along = 84 to 94;
`out` runs south-south-east across it (the north tower at out = -23 to -9, the south tower at out = 36 to 51).
"""


def draw(h):
    s = h.site(78.5, -22.90568, -43.22689)
    part = h.part
    W = 17.5      # ranges, to the top of the balustrade
    # The mapped outline (OpenStreetMap way 629719588), corner by corner.
    outer = s.ring([(84.2, 36.5), (93.6, 36.3), (93.8, 50.5), (73.9, 50.9), (73.6, 36.7), (50.5, 37.2), (50.5, 45.3),
                    (19.4, 45.4), (19.3, 36.1), (-11.8, 36.2), (-11.9, -8.7), (19.9, -8.8), (19.9, -20.4),
                    (50.2, -20.5), (50.2, -13.0), (72.8, -13.1), (72.8, -23.4), (93.5, -23.5), (93.5, -8.7),
                    (84.1, -8.7), (84.1, 5.3), (86.5, 5.3), (86.5, 21.0), (84.2, 21.0)])
    court = s.box(26.1, 53.6, -2.7, 30.2)          # the open courtyard (way 42285275)
    p = [[[outer, court], 0, W, 0, '', None, 0]]

    def roof(a0, a1, o0, o1, top=20.5, shape='hipped'):
        p.append(part(s.box(a0, a1, o0, o1), W, top, top - W, shape))
    # Hipped tile roofs over the ranges.
    roof(-11.9, 19.6, -8.7, 36.2)                   # west wing
    roof(19.6, 50.4, -20.4, -2.7)                   # middle section, north
    roof(19.6, 50.4, 30.2, 45.3)                    # middle section, south
    roof(50.4, 63.6, -13.0, 37.0)                   # cross range east of the courtyard
    roof(63.6, 79.7, -13.0, 8.9)                    # north range of the inner court
    roof(63.6, 79.7, 22.2, 36.7)                    # south range of the inner court
    roof(79.7, 84.2, -8.7, 36.4, 19.5)              # behind the main facade
    roof(63.6, 79.7, 8.9, 22.2, 19.5, 'pyramidal')  # the inner court, now roofed
    # The two towers at the ends of the main facade, standing forward of it, under hipped roofs.
    p.append(part(s.box(72.8, 93.5, -23.5, -8.7), 0, 22.0, 3.0, 'hipped'))
    p.append(part(s.box(73.7, 93.8, 36.4, 50.8), 0, 22.0, 3.0, 'hipped'))
    # The centre of the facade, stepped forward, under its pediment.
    p.append(part(s.box(66.0, 86.5, 5.3, 21.0), W, 19.6, 2.1, 'gabled'))
    mark = ['.....#.....',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen from the garden and the statue of D. Pedro II, looking west-south-west at the main facade.
    return {'o': [outer, court], 'p': p, 'v': 258.5, 'g': mark}
