"""KaviarFactory, Henningsværveien 13, Henningsvær (a 1950s concrete caviar cannery; converted to a kunsthall for
Venke and Rolf Hoff, opened 2013; Nordnorsk arkitekturpris 2020).

From the photographs in the renovation report "Kaviarfabrikken i Henningsvær" (Venke Hoff and Leif Vere, SINTEF,
8_kaviarfabrikken.pdf): before the works, a plain two-storey white block on the rocks at the water's edge with a
low-pitched roof and a small shop annex on the quay side; during the works the annex was demolished, the old roof
lifted off by crane and the walls raised into a parapet over a near-flat steel roof; after them, a smooth white cube
of two storeys with a few square windows and one open loggia cut into the upper corner at the sea and road end.
The footprint is OpenStreetMap's way 767326307 ("Kaviar Factory"), 17.3 m by 11.1 m, which the photographs fit; the
coastline runs along its north-north-west side. Heights are estimates from the photographs (no published figure):
ground floor 4.4 m, upper floor to 8.0 m, parapet to 8.8 m; the loggia about 3 m square.
`along` runs east-north-east along the long sides from the building's south corner, toward Henningsværveien;
`out` runs south-south-east, so the sea side is out = -11.1 and the quay and parking side out = 0.
"""


def draw(h):
    s = h.site(66.4, 68.155203, 14.201157)
    part = h.part
    L, W = 17.3, -11.1
    p = [
        part(s.box(0, L, W, 0), 0, 4.4),                       # ground floor
        part(s.box(0, L - 3.0, W, 0), 4.4, 8.0),               # upper floor, less the loggia
        part(s.box(L - 3.0, L, W + 3.0, 0), 4.4, 8.0),
        part(s.box(0, L, W, 0), 8.0, 8.8),                     # parapet band, carried over the loggia
        part(s.box(0.4, L - 0.4, W + 0.4, -0.4), 8.8, 9.1),    # the near-flat roof showing just over the parapet
    ]
    return {
        'o': [s.box(0, L, W, 0)],
        'p': p,
        'v': 290,
        'g': [
            '...........',
            '.#########.',
            '.#######...',
            '.#.#.###...',
            '.#########.',
            '.#########.',
            '.##.###.##.',
            '.#########.',
            '.#####..##.',
            '.#####..##.',
            '...........',
        ],
    }
