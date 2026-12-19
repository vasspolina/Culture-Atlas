"""Bunkier Sztuki Gallery of Contemporary Art, plac Szczepanski 3a, Krakow: the municipal exhibition pavilion
(Krystyna Tolloczko-Rozyska, opened 1965; the cast-concrete facades by the sculptors Stefan Borzecki and Antoni
Hajdecki; renovated 2021 to 2024, when the old vaulted cafe in front was replaced by a flat glass one).

A brutalist box of two tall storeys on the edge of the Planty, at the south-west corner of plac Szczepanski: closed
walls of concrete cast in board formwork as a relief of stepped slabs, a continuous ribbon of clerestory glazing under
a plain fascia at the top, and on the Planty front a deep, low entrance porch reached by steps. The pavilion wraps an
older house on three sides: the house, three storeys under a tiled hipped roof, stands in the middle of the Planty
front between the pavilion's north-east block (the main halls, its short end on the square) and its south-west wing.
The Palace of Art across the street to the north is a separate building and is not drawn here. OpenStreetMap maps
the whole site as one outline (way 39357527, plac Szczepanski 3a, three levels, no height) and it matches the aerial
view, so it is kept as the outline; the cafe pavilion is not mapped.

Sources: the Polish Wikipedia article and press on the 2024 reopening (architect, sculptors, dates, a two-storey
pavilion); Wikimedia Commons photographs of the Planty front before and after the renovation ("Bunkier Sztuki w
kwietniu 2026 r." 01 to 04, "Bunkier Sztuki spring 2014", the 2006 and 1965-design views, and a frontal view across
the Planty showing the house between the two wings); Esri World Imagery for the house's roof and the flat roofs.

Published: nothing in metres. Plan from the mapped outline; the house's place and size (about 11 by 11 m) from the
aerial view. Estimated from the photographs, scaled from the entrance door: the relief wall to 9.2 m, the glazed
ribbon 9.2 to 11.3 m, the fascia to 12.5 m, the ribbon band standing about 0.3 m proud of the wall below; the porch
about 10 m wide, 3 m deep and 3.8 m high; the house's eaves at 14 m and its roof at 18.5 m; the cafe 4.2 m high,
about 6.5 m deep, running from the porch past the house.

`along` runs north-north-east (bearing 33.6) along the Planty front, from the outline's west corner (along 0) to its
north corner on the square (along 52.7); `out` runs east-south-east, into the building, away from the Planty, so the
Planty front is at out = 0 and the north-east block is 13.2 m deep. The pin stands on the north-east block.
"""

WALL = 9.2      # top of the relief wall
TOP = 12.5      # top of the fascia
PORCH = 3.8     # the entrance porch's soffit


def draw(h):
    s = h.site(33.6, 50.0633188, 19.9340562)
    part = h.part
    outline = s.ring([
        (52.7, -0.3), (47.7, -0.4), (43.4, -0.4), (42.5, -0.4), (15.5, -0.4), (15.4, -0.8), (13.8, -0.8),
        (13.8, -0.1), (8.6, -0.1), (7.3, -0.1), (3.4, 0.0), (0.0, 0.0), (0.0, 7.3), (0.0, 11.3), (0.8, 11.3),
        (1.2, 22.6), (1.2, 23.3), (5.0, 23.0), (5.0, 23.4), (15.4, 22.8), (22.4, 22.6), (22.3, 18.8), (22.2, 15.7),
        (25.7, 15.5), (30.3, 15.1), (30.3, 13.2), (53.1, 13.2)])
    p = []
    # The north-east block, the main halls: the relief wall, cut at the porch.
    p.append(part(s.box(25.2, 33.0, 0.0, 13.2), 0, WALL))
    p.append(part(s.box(43.0, 52.9, -0.3, 13.2), 0, WALL))
    p.append(part(s.box(33.0, 43.0, 3.0, 13.2), 0, PORCH))
    p.append(part(s.box(33.0, 43.0, 0.0, 13.2), PORCH, WALL))
    # Its ribbon of glazing and fascia, a little proud of the wall on the Planty front and the square end.
    p.append(part(s.box(25.2, 53.2, -0.3, 13.2), WALL, TOP))
    # The strip behind the house that joins the two wings.
    p.append(part(s.ring([(22.2, 11.0), (30.3, 11.0), (30.3, 15.1), (25.7, 15.5), (22.2, 15.7)]), 0, TOP))
    # The south-west wing, around the back of the house.
    sw = s.ring([(0.0, 0.0), (14.2, 0.0), (14.2, 11.0), (22.2, 11.0), (22.3, 18.8), (22.4, 22.6), (15.4, 22.8),
                 (5.0, 23.4), (1.2, 23.3), (1.2, 22.6), (0.8, 11.3), (0.0, 11.3)])
    p.append(part(sw, 0, WALL))
    p.append(part(s.ring([(-0.3, -0.3), (14.2, -0.3), (14.2, 11.0), (22.2, 11.0), (22.3, 18.8), (22.4, 22.6),
                          (15.4, 22.8), (5.0, 23.4), (1.2, 23.3), (1.2, 22.6), (0.8, 11.3), (-0.3, 11.3)]),
                  WALL, TOP))
    # The older house in the middle of the Planty front: three storeys and a tiled hipped roof.
    p.append(part(s.box(14.2, 25.2, -0.4, 11.0), 0, 18.5, 4.5, 'hipped'))
    # The glass cafe in front, from the porch past the house.
    p.append(part(s.box(9.0, 32.5, -6.8, -0.3), 0, 4.2))
    return {
        'o': [outline],
        'p': p,
        'v': 123.6,
        'g': [
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.###.##.##',
            '###.###.###',
            '#.##.##.#.#',
            '###.....###',
            '###.....###',
            '##.......##',
        ],
    }
