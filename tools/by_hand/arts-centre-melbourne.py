"""Arts Centre Melbourne, the Theatres Building and its spire, 100 St Kilda Road (Roy Grounds, masterplan 1960, built
1973-84; the spire rebuilt full height in 1996 to Grounds' design).

The record's pin stands on the Theatres Building, the oval drum under the spire (OpenStreetMap way 22664482, one of the
outer ways of the "Arts Centre Melbourne" relation; Hamer Hall, the concert hall by the river 140 m north, is a
separate building and is not drawn here). Sources: the Wikipedia article (spire 162 m, the original 115 m; the lattice
skirt modelled on a ballerina's tutu; theatres largely underground), two Wikimedia Commons photographs ("Arts Centre,
Melbourne, north view 20230219 1.jpg" and "Arts Centre Spire Pano, Melbourne, jjron, 29.09.2010.jpg"), a night view
under the spire ("The-arts-centre-spire-melbourne.JPG"), and Esri satellite imagery, which shows the lattice roof as an
oval with eight white ridges running down from the mast to its edge.

Published: the spire's 162 m. Estimated by scaling the photographs against it: the concrete base to about 8 m, the grey
drum to about 17 m, the skirt's edge at 17 to 20 m rising as a concave tent to the mast's foot at about 40 m, and the
mast's width (about 15 m at its flared foot, 6 m at 68 m, 3 m at 118 m, a thin aerial over the last 12 m). The oval
outline is OpenStreetMap's, which fits the roof seen from above; its middle is taken as the spire's place (OSM's own
spire square sits a few metres south of it). `along` runs north, `out` runs east, from the spire's foot.
"""


def draw(h):
    s = h.site(0, -37.821465, 144.968432)     # the spire's foot, the middle of the oval
    part = h.part
    # OpenStreetMap's outline of the drum and its roof, in metres (along = north, out = east) from the spire.
    oval = [(-38.0, 14.0), (-42.7, 11.0), (-45.5, 8.3), (-48.0, 4.7), (-50.3, 0.1), (-51.3, -4.7), (-51.5, -9.4),
            (-51.1, -13.9), (-49.6, -17.7), (-47.4, -20.7), (-44.4, -23.9), (-40.2, -26.7), (-36.1, -28.4), (-32.4, -29.4),
            (-27.3, -28.8), (35.5, -14.2), (41.6, -11.6), (46.0, -8.1), (48.9, -3.6), (51.1, 1.3), (51.7, 6.3), (51.2, 10.9),
            (49.4, 16.9), (45.9, 21.3), (41.7, 25.1), (36.4, 27.6), (31.1, 28.6), (5.2, 24.6), (-33.0, 15.7)]

    def scaled(f):
        return s.ring([(a * f, o * f) for a, o in oval])

    p = []
    # The wrap-around concrete base, and the grey drum set a little back from its edge.
    p.append(part(scaled(1.0), 0, 8.0))
    p.append(part(scaled(0.93), 8.0, 17.0))
    # The skirt: its lattice edge hangs just past the drum, then rises as a concave tent to the mast's foot.
    tiers = [(1.0, 17.0, 20.0), (0.78, 20.0, 23.0), (0.58, 23.0, 26.5), (0.42, 26.5, 30.0), (0.29, 30.0, 33.5),
             (0.19, 33.5, 37.0), (0.12, 37.0, 40.0)]
    for f, lo, hi in tiers:
        p.append(part(scaled(f), lo, hi))
    # The mast: a square lattice tower, flared at its foot and tapering to the aerial at 162 m.
    for w, lo, hi in ((12.0, 40.0, 46.0), (8.5, 46.0, 54.0), (6.5, 54.0, 68.0), (5.2, 68.0, 85.0), (4.2, 85.0, 102.0),
                      (3.4, 102.0, 118.0), (2.6, 118.0, 134.0), (1.8, 134.0, 150.0)):
        p.append(part(s.box(-w / 2, w / 2, -w / 2, w / 2), lo, hi))
    p.append(part(s.box(-0.4, 0.4, -0.4, 0.4), 150.0, 162.0))
    o = scaled(1.0)
    # Its mark: the needle rising out of the tutu-shaped skirt on the drum.
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '.#########.',
            '.#########.']
    # Seen from St Kilda Road, square to the oval's long side as in the photographs: the camera looks west.
    return {'o': [o], 'p': p, 'v': 280, 'g': mark}
