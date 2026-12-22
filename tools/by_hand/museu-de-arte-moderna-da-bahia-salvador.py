"""Museu de Arte Moderna da Bahia, Solar do Unhão, Avenida Lafayete Coutinho, Salvador (the solar, a sugar estate's
manor house of the 17th and 18th centuries, its top storey added in the 19th; restored and fitted out as the museum by
Lina Bo Bardi in 1962 to 1963).

The record stands for the museum, whose main building is the solar (casarão) of the Quinta do Unhão on the shore of
the Baía de Todos os Santos. Only the solar is drawn. The rest of the complex is not: the Capela de Nossa Senhora da
Conceição (south-east, by the entrance), the two long tiled-roof warehouses north-east of the solar along the shore
(the old trapiche, now galleries and workshops), the lower wing south-west of it, the old senzala (now a restaurant),
the aqueduct, fountain and chafariz, the private quay and pier, and the sculpture yard on the paved point to the south.

Sources: Esri World Imagery (the hipped roof, the sea wall and where the pier lands); OpenStreetMap, which maps the
complex as the square "Solar do Unhão" (way 132629044, its sea side matching the sea wall on the aerial) with unnamed
building ways inside it, the solar being way 1314058402 (29 by 21 m, drawn about 2 to 3 m back from the sea wall,
where the photographs show the facade standing on it). Photographs seen on Wikimedia Commons: "Museu de Arte Moderna
da Bahia--Solar do Unhão 2021-7160" and "Panorama 2021-7150" (the sea front from the pier: nine bays, three storeys),
"Museu de Arte Moderna da Bahia - MAM" (the hipped roof and two upper storeys from the land side), and two drone views
of the nearby church. Published: nothing in metres. Estimated: the plan, 32 by 23 m, from the aerial; the heights,
scaled from the nine-bay front (about 31 m wide): 11.6 m to the tile pent above the second storey, 15.5 m to the eaves,
a low hipped roof of about 22 degrees, 20.3 m to the ridge. The top storey stands a little back behind the pent.

Frame: h.site(37) at the solar's south-west corner on the sea wall: `along` runs north-east along the sea front,
`out` runs south-east, inland, in metres.
"""

LAT, LON = -12.982496, -38.520824


def draw(h):
    s = h.site(37, LAT, LON)
    P = h.part
    parts = [
        P(s.box(1.0, 33.0, 1.0, 24.0), 0, 11.6),                   # the two lower storeys, on the sea wall
        P(s.box(0.4, 33.6, 0.4, 24.6), 11.0, 11.7),                # the tile pent above the second storey
        P(s.box(1.3, 32.7, 1.3, 23.7), 11.6, 15.5),                # the top storey, added in the 19th century
        P(s.box(0.2, 33.8, 0.2, 24.8), 15.5, 20.3, 4.8, 'hipped'),  # the low hipped roof with deep eaves
    ]
    return {
        'o': [s.box(1.0, 33.0, 1.0, 24.0)],
        'p': parts,
        'v': 127,   # looking south-east, from the bay at the sea front
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '###########',
        ],
    }
