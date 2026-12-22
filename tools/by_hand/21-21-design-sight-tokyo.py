"""21_21 DESIGN SIGHT, Tokyo Midtown garden, Akasaka. Tadao Ando with Nikken Sekkei, opened 30 March 2007; the smaller
west wing became Gallery 3 in March 2017.

Two low wings, triangular in plan, each under one folded steel plate (the main wing's is the published 54 m long plate,
after Issey Miyake's "A Piece of Cloth"). Seen from the garden to the south, each wing's roof keeps a straight top edge
at full height, and its glazed south front is cut into a V: the plate folds down along a line from its north-west
corner to one point of the south edge, where it nearly meets the ground, and rises again to both ends. About 80% of
the floor space (Galleries 1 and 2, the sunken court) is underground and is not drawn.

Sources: the OpenStreetMap outline (way 109503139, one ring for both wings, 645 m2; the museum's published building
area is 597.3 m2, so it is right); the museum's architecture pages (areas, the 54 m plate, Gallery 3 ceiling 4.26 m at
its highest) and their south elevation drawing and garden photograph; Japanese Wikipedia (greatest height above
ground 4.8 m). Published: 4.8 m, the 54 m plate, the areas. Estimated from the elevation drawing: both wings rise to
the same 4.8 m, the fold's low point stands 0.4 m up, at 56% of the main wing's length and 62% of Gallery 3's span
(the elevation puts the low points where the mapped south edges kink, which confirms the corners used).

Frame: along runs east with the main wing's straight north edge (bearing 93) from its north-west corner; out runs
south. Every corner is the mapped one, converted with Site.of.
"""

BEARING = 93
TOP = 4.8      # greatest height above ground (published)
LOW = 0.4      # the fold's low point on the south front (estimated)

# Main wing (shop above, Galleries 1 and 2 below): north edge NW-E, south edge SW-S straight, then S-E.
NW, E, S, SW = (0.0, 0.0), (53.5, -0.1), (29.9, 10.4), (4.7, 10.5)
# Gallery 3 wing: west edge GNW-GSW straight, south-east edge GSW-K-GE, joined to the main wing near its NW corner.
GNW, GSW, GK, GE = (-2.5, 1.6), (-20.8, 31.8), (-6.0, 25.2), (1.1, 11.3)


def draw(h):
    s = h.site(BEARING, 35.6675784, 139.7302329)

    def plate(pts, falls):
        """One half of a folded plate: a triangle at full height along one edge, falling to the fold's low point."""
        return [[s.ring(pts)], 0, TOP, round(TOP - LOW, 2), 'skillion', falls % 360, 0]

    p = [
        # Main wing: east half falls south from the straight north edge to the low point S; west half falls east
        # (bearing 69) from the high west end to S.
        plate([NW, E, S], BEARING + 90),
        plate([NW, S, SW], BEARING - 24),
        # Gallery 3: south-west half falls from the straight west edge (bearing 124) to the low point K; north-east
        # half falls from the high edge GNW-GE (bearing 253) to K.
        plate([GNW, GK, GSW], BEARING + 31),
        plate([GNW, GE, GK], BEARING + 160),
    ]

    outline = s.ring([NW, E, S, SW, (2.4, 4.9), (1.0, 5.6), (-0.4, 6.3), GE, GK, GSW, GNW, (-1.9, 2.9),
                      (-0.6, 2.2), (0.7, 1.6)])

    # Its mark: the south elevation, Gallery 3 on the left, the main wing on the right, each plate folding down to a
    # point over its glazed front.
    g = ["####.######",
         ".##...####.",
         "..#....##..",
         "..#.....#..",
         "###########"]
    return {'o': [outline], 'p': p, 'v': 10, 'g': g}
