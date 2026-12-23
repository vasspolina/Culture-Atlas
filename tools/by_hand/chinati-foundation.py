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
height); Rice University news, 2026 (built 1939; restoration planned for about two years, not yet begun, repair and
new glazing, no change of form). No measured photograph was available here (Wikimedia's API refused the requests), so
the heights rest on the published ratio. Published: the conversion, the vault as high as the walls. Estimated: the
brick walls 4.8 m, the vault rise 4.8 m (ridge 9.6 m).

Frames: each shed has its own h.site at its south-west corner, with `along` running north-east down the shed's
length (bearing 42.5 for the north shed, 36 for the south shed) and `out` running south-east across it, 0..18.8 m.
"""

import math

NORTH = (30.2988596, -104.026611)    # west corner of way 398099173
SOUTH = (30.2978935, -104.0274449)   # west corner of way 398099172
WALL, VAULT = 4.8, 4.8


def draw(h):
    n = h.site(42.5, *NORTH)
    s = h.site(36.0, *SOUTH)
    parts, outline = [], []
    for site, length in ((n, 86.7), (s, 81.0)):
        W = 18.8
        outline.append(site.box(0, length, 0, W))
        parts += [
            h.part(site.box(0, length, 0, W), 0, WALL),                               # brick walls, glazed long sides
        ]
        # Judd's barrel vault, a segment of a circle (rise 4.8 m over the 18.8 m span), as slabs the full length
        c = W / 2
        R = (c * c + VAULT * VAULT) / (2 * VAULT)
        k = 8
        for i in range(k):
            z0 = VAULT * i / k
            half = math.sqrt(R * R - (R - VAULT + z0 + VAULT / k / 2) ** 2) if i else c
            parts.append(h.part(site.box(0, length, c - half, c + half), WALL + z0, WALL + z0 + VAULT / k))
        parts += [
            h.part(site.box(-0.3, length + 0.3, -0.3, W + 0.3), WALL - 0.3, WALL),    # eave line of the old flat roof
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
