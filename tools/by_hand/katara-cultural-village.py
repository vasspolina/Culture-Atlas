"""Katara Amphitheatre, Katara Cultural Village, Doha (Terrell et Qatar Design Consortium; opened 11 December 2011).

The record stands for the whole cultural village, a district of streets, theatres, mosques and galleries on the coast
between West Bay and the Pearl; its pin (Nominatim's point for the village) lies on Katara Square, an open plaza. The
building drawn is the village's signature venue, the marble open-air amphitheatre, which the record names first among
its venues: a Greek-style cavea of more than a half circle, opening east to a stage with the Gulf behind it, ringed by
a high wall of pointed-arch niches with balconies and pilasters, with an open stone frame (posts and a lintel) along
the top of the wall and a blocky building with slit windows at the top of the seats.

Where it stands: OpenStreetMap maps it as relation 10668598 ("Katara Amphitheatre", ways 154195810, 769499796,
769499797), a ring about 112 m across centred near 25.36017, 51.52646, about 190 m east-south-east of the pin. The
mapped ring matches the Bing aerial well and is kept as the outline.

Sources: Esri and Bing aerial tiles at zoom 19 (the circular plan, the orchestra disc about 13 m in radius, the inner
tier wall at about 23 m, the seats out to about 48 m, the outer wall ring to about 56 m, the vomitoria at bearings 40,
138, 184, 261 and 335, the flat stage sectors to the east); photographs on Wikimedia Commons:
"KataraVillageAmphitheater.jpg" (the cavea from the seats, with the frame along the rim and the windowed block),
"Outside the Amphitheatre, Katara (10995278063).jpg" (the outer wall: arch niches, balconies, columns, frame on top),
"Avial at Amphitheatre (Qatar).jpg" (the upper seats and the windowed block). Published: 5,000 seats, 3,275 square
metres (Wikipedia). Estimated: every height. The outer wall about 12.5 m (scaled from benches and plant pots in the
outside photograph), the frame to 16 m, the seats rising from 0.4 m at the orchestra to 12.4 m at the rim in two
tiers, the windowed block to 20 m (from its height over the frame in the photographs). The block's place on the
cavea's axis (bearing 269, the west rim) and its width are estimates: the aerials show a lighter roof there but are too
coarse to be sure. The stage sectors (bearings 40 to 138) are drawn as a low platform (1.2 m) and a raised one
(3.5 m, north-east), from the shadow along their dividing edge.

`along` runs east (bearing 90) from the centre of the ring, toward the stage and the sea; `out` runs south. Arc angles
are counted from `along` toward `out`, so a compass bearing B is arc angle B - 90.
"""


def draw(h):
    clat, clon = 25.360165, 51.526462
    s = h.site(90, clat, clon)
    part = h.part
    p = []
    # The cavea runs from bearing 138 clockwise through south, west and north to bearing 40 (arc 48 to 310).
    c0, c1 = 48, 310
    # Orchestra disc.
    p.append(part(s.circle(0, 0, 13, 36), 0, 0.4))
    # Lower tier, 13 to 23 m, three steps.
    lower = [(13, 16.5, 1.4), (16.5, 20, 2.4), (20, 23, 3.4)]
    for r0, r1, top in lower:
        p.append(part(s.arc(0, 0, r0, r1, c0, c1, 32), 0, top))
    # Upper tier, behind a low aisle wall, 23 to 48 m, six steps to the rim.
    upper = [(23, 27, 4.6), (27, 31, 6.2), (31, 35, 7.8), (35, 39.5, 9.4), (39.5, 44, 11.0), (44, 48, 12.4)]
    for r0, r1, top in upper:
        p.append(part(s.arc(0, 0, r0, r1, c0, c1, 32), 0, top))
    # The outer wall ring with its galleries and arch niches.
    p.append(part(s.arc(0, 0, 48, 56, c0, c1, 36), 0, 12.5))
    # The open frame on top of the wall: posts and a lintel along the outer edge.
    for i in range(14):
        a = c0 + 1 + (c1 - c0 - 2) * i / 13
        p.append(part(s.arc(0, 0, 54.6, 56, a - 1.0, a + 1.0, 2), 12.5, 16.0))
    p.append(part(s.arc(0, 0, 54.6, 56, c0, c1, 36), 15.0, 16.2))
    # Taller structures at the two ends of the cavea, by the stage.
    p.append(part(s.arc(0, 0, 44, 56, c0, c0 + 8, 4), 0, 16.0))
    p.append(part(s.arc(0, 0, 44, 56, c1 - 8, c1, 4), 0, 16.0))
    # The windowed block at the top of the seats, on the cavea's axis (west).
    p.append(part(s.box(-56.5, -44.5, -9.5, 9.5), 0, 20.0))
    # Stage: a low platform to the east and south-east, a raised one to the north-east.
    p.append(part(s.arc(0, 0, 13, 48, -3, c0, 16), 0, 1.2))
    p.append(part(s.arc(0, 0, 13, 50, c1 - 360, -3, 16), 0, 3.5))

    ring = [[51.5263967, 25.3596526], [51.5264020, 25.3596874], [51.5265603, 25.3596907], [51.5266535, 25.3597137],
            [51.5268061, 25.3598071], [51.5267758, 25.3598401], [51.5268540, 25.3599218], [51.5268855, 25.3599592],
            [51.5269062, 25.3600007], [51.5269240, 25.3600390], [51.5269409, 25.3601098], [51.5269406, 25.3601729],
            [51.5270204, 25.3601767], [51.5270016, 25.3603006], [51.5269388, 25.3604403], [51.5268315, 25.3605560],
            [51.5267030, 25.3606311], [51.5265563, 25.3606706], [51.5264005, 25.3606771], [51.5262585, 25.3606481],
            [51.5261096, 25.3605793], [51.5260008, 25.3604740], [51.5259306, 25.3603445], [51.5258998, 25.3602736],
            [51.5258978, 25.3601690], [51.5259090, 25.3600756], [51.5259309, 25.3599934], [51.5259699, 25.3599152],
            [51.5260354, 25.3598239], [51.5261048, 25.3597580], [51.5261897, 25.3597117], [51.5262831, 25.3596726]]
    ring = ring + [ring[0]]
    g = [
        "....###....",
        "#.#.###.#.#",
        "###########",
        "###########",
        ".#########.",
        "..#######..",
        "...#####...",
    ]
    # Seen from the stage, looking west into the bowl.
    return {'o': [ring], 'p': p, 'v': 270, 'g': g}
