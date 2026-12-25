"""Chinati Foundation, Marfa, Texas: the two artillery sheds of former Fort D.A. Russell (built 1939 as gun sheds for
the fort; converted by Donald Judd 1982 to 1986 to hold his 100 untitled works in mill aluminum).

The record is the foundation, which holds some 340 acres of the old fort and many buildings. Its pin falls inside the
north artillery shed (OpenStreetMap way 398099173, building=warehouse, roof:shape=round, metal), and the two sheds
are the building the foundation is known for, so both are drawn: the north shed and the south shed (way 398099172),
which stand parallel about 40 m apart, south-west of the visitor center.

Judd replaced the garage doors on both long sides with quartered windows of anodized aluminum and glass, and laid a
galvanized corrugated iron barrel vault over the leaking flat roofs; Chinati's text on the sheds says the vault's
curve is as high as the building, so each became twice as high. The vault ends are clad in corrugated iron.

Sources: OpenStreetMap ways 398099173 and 398099172 (outlines; north shed 86.7 m by 18.8 m, south shed 81.0 m by
18.8 m); chinati.org, "Donald Judd: Artillery Sheds" and the collection page (the conversion, the vault doubling the
height); Rice University news, 2026 (built 1939; restoration planned for about two years, repair and new glazing, no
change of form). Checked against chinati.org photographs: the finished end wall seen square on ("Artilleryshedext1"),
a long side (Florian Holzherr), the south shed under construction in 1983 from two sides, and the Esri aerial.
They show brick end walls under a concrete beam, no projecting eave, and a vault that springs just inside the walls,
a flat arc rather than a half circle, closed at the ends with corrugated iron.

Published: the conversion, the vault as high as the walls. Measured from the square-on end photograph against the
mapped width of 18.8 m: walls 5.5 m, vault rise 5.8 m (ridge 11.3 m), vault span 17.7 m; good to about 0.3 m.
Estimated: the vault stops 0.5 m short of each end wall. The page's barrel roof is a half ellipse, up to 0.7 m fuller at
the shoulders than the real arc. The window bays are not drawn.

Frames: each shed has its own h.site at its south-west corner, with `along` running north-east down the shed's
length (bearing 42.5 for the north shed, 36 for the south shed) and `out` running south-east across it, 0..18.8 m.
"""

NORTH = (30.2988596, -104.026611)    # west corner of way 398099173
SOUTH = (30.2978935, -104.0274449)   # west corner of way 398099172
WALL, VAULT = 5.5, 5.8


def draw(h):
    n = h.site(42.5, *NORTH)
    s = h.site(36.0, *SOUTH)
    parts, outline = [], []
    for site, length in ((n, 86.7), (s, 81.0)):
        W = 18.8
        outline.append(site.box(0, length, 0, W))
        parts += [
            h.part(site.box(0, length, 0, W), 0, WALL),                                          # brick and concrete walls
            h.part(site.box(0.5, length - 0.5, 0.55, W - 0.55), WALL, WALL + VAULT, VAULT, 'round'),   # Judd's vault
        ]
    return {
        'o': outline,
        'p': parts,
        'v': 20,
        'g': [
            "...#####...",
            ".##.....##.",
            "#.........#",
            "###########",
            "#.#.##.#.##",
            "###########",
            "#.#.##.#.##",
            "###########",
        ],
    }
