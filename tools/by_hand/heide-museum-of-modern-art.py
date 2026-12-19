"""Heide II ("Heide Modern"), Heide Museum of Modern Art, 7 Templestowe Road, Bulleen (David McGlashan of McGlashan
Everist, commissioned 1963, built 1964-67 for John and Sunday Reed; made a gallery by the same architects in the early 1980s).

The record's pin stands in the trees some 70 m north-west of the house, on the museum's grounds; the nearest building,
and the one drawn, is Heide II, the limestone house. Heide III (the main galleries, 1993 and 2005) stands 40 m to the
south-west and Heide I (the 1870s farmhouse) further south-east; neither is drawn.

Sources: OpenStreetMap's outline of "Heide Modern" (way 231199981), which fits the house on Esri aerial imagery; two
photographs from the garden (Wikimedia Commons "Heide2.JPG", and an exterior on blog.adamdimech.au): plain
Mount Gambier limestone blocks with flat roofs, a low wall closing a courtyard, single-storey rooms behind timber roof
edges and a two-storey block where the ground falls away to the east, towards the Yarra; and the descriptions (Heide;
Victorian Heritage Database; Doncaster heritage notes: a two-storey house of blocks stepping down the slope,
split-level, with walls running out into the garden to form small courts). No heights are published: the 4.2 m rooms,
the 2.6 m court walls and the 7.2 m two-storey block are estimates from block courses in the photographs (about
0.3 m each). The 2 m-wide, 34 m-long arm that OpenStreetMap maps running south-south-west from the house towards Heide
III is kept as a low covered way, 2.6 m high (estimated).

`along` runs east-south-east (bearing 117) with the long side of the house, from its western corner; `out` runs
south-south-west, so the garden front faces out = -4.7 (north-north-east) and the arm runs to out = 43.
"""


def draw(h):
    s = h.site(117, -37.7577634, 145.0834939)   # the house's western corner (OpenStreetMap)
    part = h.part
    p = []
    # The western wing: single-storey rooms along its north side, a court closed by a low wall behind them.
    p.append(part(s.box(0.0, 11.3, 0.0, 5.0), 0, 4.2))
    p.append(part(s.box(0.0, 0.4, 5.0, 9.2), 0, 2.6))          # court walls: west, south, east
    p.append(part(s.box(0.0, 11.3, 8.8, 9.2), 0, 2.6))
    p.append(part(s.box(4.5, 4.9, 5.0, 8.8), 0, 2.6))
    p.append(part(s.box(4.9, 11.3, 5.0, 8.8), 0, 4.2))         # the rooms round the inner court
    # The timber roof edge that runs out over the glazing on the garden side.
    p.append(part(s.box(-0.6, 11.3, -0.9, 5.0), 3.6, 3.95))
    # The eastern part, larger, where the ground falls away: single-storey rooms and the two-storey block.
    p.append(part(s.box(11.2, 15.6, -4.7, 9.3), 0, 4.6))
    p.append(part(s.box(15.6, 23.3, -4.7, 9.3), 0, 7.2))
    p.append(part(s.box(11.2, 15.6, -5.5, 2.0), 3.9, 4.25))    # its roof edge, on the garden side
    # A wall of the two-storey block run up beyond its roof, as in the photographs.
    p.append(part(s.box(15.6, 16.2, -4.7, 9.3), 7.2, 7.8))
    # The arm towards Heide III: a low covered way between limestone walls.
    p.append(part(s.box(12.5, 14.7, 9.3, 43.2), 0, 2.6))
    # The ground the house covers, as OpenStreetMap outlines it.
    o = s.ring([(0.0, 0.0), (0.2, 9.2), (12.5, 9.3), (12.7, 43.2), (14.8, 43.1), (14.6, 9.3), (23.3, 9.3),
                (22.8, -4.6), (11.2, -4.7), (11.3, 0.1)])
    # Its mark: the low court wall, the roof edge over glazing, the two-storey block.
    mark = ['.......####',
            '.......####',
            '..#######.#',
            '...#...#..#',
            '####...####',
            '####...####',
            '###########']
    # Seen from the garden to the north-north-east: the camera looks south-south-west at the house.
    return {'o': [o], 'p': p, 'v': 207, 'g': mark}
