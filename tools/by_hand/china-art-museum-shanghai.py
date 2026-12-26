"""China Art Museum, Shanghai (the China Pavilion of Expo 2010, "the Oriental Crown": He Jingtang and team, 2007 to
2010; the museum since 1 October 2012), Shangnan Road, Pudong: a red upturned pyramid of stacked square beams on four
great piers, over a grey block one storey high (the Expo's regional pavilion) with a garden on its roof and a broad
stair up its south side.

Sources: OpenStreetMap way 206382288 (the crown as one flat square, and the garden beside it); Esri aerial pictures;
Wikimedia Commons photographs of the south front ("China Art Museum (9540048707).jpg", "@ 2014-12-21.JPG") and of the
west side ("China Art Museum 2.jpg", "Aug 10 2023.jpg"). Published: crown 69 m high (Xinhua), its top 139.8 m square
and twice as wide as its foot (English Wikipedia, Shanghai Daily), the block 13 m high (Xinhua), exhibition floors at
33, 41 and 49 m.

Measured: the turn of the square and its size; the width of each tier of beams, worked out from the photograph of the
west side. Estimated: the levels of the tiers between the published 33 and 69 m, the piers' width (18.6 m), the stair's
landing (9.5 m). The aerial leans, so the crown is set by the stair in front of it, which stands on the ground and on
its middle line: about 12 m east of the mapped square. The outline of the low block is read from the aerial, good to
some 5 m; its hidden west side is taken parallel to the crown.

`along` runs with the south front, a little north of east (bearing 80), `out` to the south, both from the crown's
middle.
"""

# Tiers of the crown from the top: half the width, top of the beam.
TIERS = [(69.9, 69.0), (59.8, 62.4), (54.4, 57.2), (49.9, 52.2), (45.8, 47.2), (42.1, 42.4), (38.2, 37.6)]
BLOCK = [(-91, 96.5), (31, 184), (43, 183), (54, 173.5), (173, 77.5), (199, 46.5), (208, 26), (204, 8), (190, -8),
         (113, -73), (80, -78)]                                     # metres east and north of the pin


def draw(h):
    s0 = h.site(90)
    lon, lat = s0.at(4.8, -12.7)
    s = h.site(80, lat, lon)
    part, box = h.part, s.box
    sq = lambda r: box(-r, r, -r, r)
    p = []
    ring = [s.of(s0.at(e, -n)) for e, n in BLOCK]
    p.append(part(s.ring([(-80, ring[0][1])] + ring[1:] + [(ring[-1][0], 90), (38, 90), (38, 48), (-38, 48), (-38, 90),
                          (-80, 90)]), 0, 13))
    # The great stair on the south side.
    p.append(part(box(-38, 38, 48, 66), 0, 9.5))
    p.append([[box(-38, 38, 66, 106)], 0, 9.5, 9.5, 'skillion', 170, 0])
    # The four piers.
    for a in (-35, 16.4):
        for o in (-35, 16.4):
            p.append(part(box(a, a + 18.6, o, o + 18.6), 9.5, 35))
    # The crown: beams, and between them the walls standing in.
    for i, (r, top) in enumerate(TIERS):
        p.append(part(sq(r), round(top - (3.0 if i == 0 else 2.6), 1), top if i else 67.6))
        if i + 1 < len(TIERS):
            below, t2 = TIERS[i + 1]
            p.append(part(sq(below - 1.2), t2, round(top - (3.0 if i == 0 else 2.6), 1)))
    # On the roof: the outer frame, and the frame of nine squares over the middle.
    p.append([[sq(69.9), sq(66.4)], 66.0, 69.0, 0, '', None, 0])
    p.append(part(sq(46), 67.6, 68.2))
    p.append([[sq(35.5), sq(32.8)], 68.2, 69.0, 0, '', None, 0])
    for a in (-16.4, 16.4):
        p.append(part(box(a - 1.3, a + 1.3, -32.8, 32.8), 68.2, 69.0))
        p.append(part(box(-32.8, 32.8, a - 1.3, a + 1.3), 68.2, 69.0))
    # Small white pavilions in the roof garden.
    for e0, e1, n0, n1 in ((-27, 1, 114, 121), (-16, 2, 106, 113), (-6, 2, 90, 106), (130, 137, 30, 55), (138, 144, 20, 55),
                           (128, 154, 32, 38), (79, 100, -18, -10), (92, 100, -10, -5), (90, 105, -32, -16), (92, 108, -44, -39)):
        p.append(part(s0.box(e0, e1, -n1, -n0), 13, 16.5))
    return {
        'o': [p[0][0][0], box(-38, 38, 48, 106)],
        'p': p,
        'v': 330,   # looking north-north-west: the south front and the stair, with the overhang of the corner
        'g': [
            '###########',
            '...........',
            '.#########.',
            '...........',
            '..#######..',
            '...........',
            '...#####...',
            '...##.##...',
            '...##.##...',
            '###########',
        ],
    }
