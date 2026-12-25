"""New Chersonesos (Novy Khersones), Sevastopol: the Museum of Crimea and Novorossiya, the building the record's pin
stands on (Drevnyaya street 24; built 2022 to 2024 inside the museum and temple complex next to the Tauric Chersonese
site, opened July 2024). The complex has some thirty buildings; this record's pin falls within 5 m of the middle of
this one, which OpenStreetMap names "Музей Крыма и Новороссии" (way 1309045400), so it alone is drawn.

A long neoclassical block in pale stone under red tiled hipped roofs, its main front with porticos and pediments
(the Crimean griffin on the pediment, cast metal reliefs in the porticos) facing west-north-west onto the complex's
central square and fountain; the ground falls away behind it to the east. There is no mapped file for this record:
the outline is OpenStreetMap's (fetched from the API), checked against Esri World Imagery at zoom 19, which it fits
to within a few metres. The roofs were read from that aerial view: five roof sections along the length, the middle
one wider than the rest under one large hipped roof with a cross gable towards the square, and a pale flat strip
along the east side. Kommersant's photographs of the complex (July 2024) show the style: pedimented pavilions, red
tiled roofs, about four storeys.

Published: four storeys and about 12,000 sq m of floor area (Ruinformer, 2024). Estimated: eaves at 19 to 20 m on the
wings and 22 m on the middle pavilion, roofs 4 to 6 m high, the east strip a flat terrace at 15 m, the pediment
gables over the middle and the two end porticos. No photograph seen was captioned as this building, so the end
porticos follow the aerial view and the complex's style rather than a named view.

`along` runs north-north-east (bearing 20.6) up the length of the building from its south-east corner; `out` runs
east-south-east, so the east side is at out = 0 and the front to the square at out = -35 (-38.5 at the middle
pavilion). The pin is on the building.
"""


def draw(h):
    s = h.site(20.6, 44.6062192, 33.4913936)
    P = h.part
    outline = s.ring([(0, 0), (43.6, -0.2), (43.6, 4.8), (66.4, 4.7), (66.4, 0.1), (109.3, -0.1), (109.1, -34.5),
                      (65.4, -34.3), (65.4, -38.6), (42.6, -38.5), (42.6, -35.1), (-0.2, -34.9)])
    p = [
        # the flat east strip, the length of the building
        P(s.box(0, 109.2, -7, 0), 0, 15),
        # wings, south and north, each two roof sections
        P(s.box(0, 22, -35, -6), 0, 23.5, 4, 'hipped'),
        P(s.box(21, 43.5, -35, -6), 0, 23, 4, 'hipped'),
        P(s.box(65.5, 88, -34.5, -6), 0, 23, 4, 'hipped'),
        P(s.box(87, 109.2, -34.5, -6), 0, 23.5, 4, 'hipped'),
        # the middle pavilion, the full width, under one large roof
        P(s.box(42.6, 66.4, -35, 4.8), 0, 28, 6, 'hipped'),
        # its portico to the square, gabled with the pediment towards the square
        P(s.box(42.6, 65.4, -38.6, -12), 0, 27, 5, 'gabled'),
        # end porticos to the square
        P(s.box(3, 17, -35.5, -20), 0, 24, 4, 'gabled'),
        P(s.box(92, 106, -35, -20), 0, 24, 4, 'gabled'),
    ]
    g = [
        '.....#.....',
        '....###....',
        '...#####...',
        '.#.#####.#.',
        '###########',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '###########',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 111, 'g': g}
