"""Hong Kong Museum of Art, 10 Salisbury Road, Tsim Sha Tsui (Architectural Services Department, 1991; expansion and
renovation by ArchSD, architect in charge Vivien Fung, 2015 to 2019).

OpenStreetMap maps the building as a relation ('Hong Kong Art Museum', way 37664699 and four parts) with good plans but
heights from storey counts (2, 5 and 7 levels, so 6.4 to 22.4 m), far too low for gallery floors. The plans agree with
ArchSD's published ground and fifth floor plans and exploded axonometric (ArchDaily, 2020), so the rings are kept: the
whole site at the podium, the main block, and the fifth floor gallery added in the renovation, which spans the middle
and the angled east wing. The heights are estimates measured off ArchSD's south elevation, scaled by the mapped length
(141 m from the annex to the east prow): podium 8.6 m, main block 27.4 m, the fifth floor to 34.7 m, the annex gallery
at the west end 12.4 m with a roof block to 15 m and a lower part at 10.8 m. Photographs seen: the harbour view from the
promenade to the east, the view from the Salisbury Garden to the west, and the east wing's prow (ArchDaily). The glass
bay on the harbour front, in its white frame, stands 2 m proud of the rippled facade (estimated). The prow of the east
wing overhangs a recessed ground floor; that undercut is not drawn. `along` runs east along the harbour front;
`out` runs south toward the harbour; the harbour face of the main block is at out = 23.3 to 24.2.
"""

OUTLINE = [[114.1722776, 22.2933279], [114.1717903, 22.2932963], [114.1717914, 22.2932825], [114.1714107, 22.2932592],
           [114.1713139, 22.2934649], [114.1713582, 22.2936362], [114.1716762, 22.2936568], [114.1716728, 22.2937015],
           [114.1720712, 22.2937273], [114.1720756, 22.2936691], [114.1721052, 22.2936859], [114.1721459, 22.2937089],
           [114.1723318, 22.2938142], [114.1726864, 22.2935594], [114.1726152, 22.2935191], [114.172321, 22.2933524],
           [114.1722776, 22.2933279]]
MAIN = [[114.1722776, 22.2933279], [114.1719259, 22.2933051], [114.1719238, 22.2933337], [114.1718802, 22.2933309],
        [114.1718817, 22.2933107], [114.1715636, 22.2932902], [114.1716492, 22.2936213], [114.1718572, 22.2936347],
        [114.1718607, 22.2935883], [114.1719012, 22.2935909], [114.1718992, 22.2936174], [114.1721094, 22.293631],
        [114.1721267, 22.2936049], [114.1721398, 22.293585], [114.1721632, 22.2935983], [114.1721408, 22.2936322],
        [114.1721339, 22.2936426], [114.1721052, 22.2936859], [114.1721459, 22.2937089], [114.1723318, 22.2938142],
        [114.1726864, 22.2935594], [114.1726152, 22.2935191], [114.172321, 22.2933524], [114.1722989, 22.2933869],
        [114.1722749, 22.2933733], [114.1722844, 22.2933583], [114.1722971, 22.2933386], [114.1722776, 22.2933279]]
TOP = [[114.1724846, 22.2935627], [114.1725176, 22.2935108], [114.1722989, 22.2933869], [114.1722749, 22.2933733],
       [114.1722844, 22.2933583], [114.1719238, 22.2933337], [114.1718802, 22.2933309], [114.1718607, 22.2935883],
       [114.1719012, 22.2935909], [114.1721267, 22.2936049], [114.1721398, 22.293585], [114.1721632, 22.2935983],
       [114.1721408, 22.2936322], [114.1721339, 22.2936426], [114.1723558, 22.2937683], [114.1725326, 22.2936407],
       [114.1725339, 22.2936122], [114.1725069, 22.2936119], [114.1724977, 22.2936091], [114.1724897, 22.2936039],
       [114.1724836, 22.2935969], [114.1724798, 22.2935886], [114.1724787, 22.2935796], [114.1724803, 22.2935708],
       [114.1724846, 22.2935627]]
# The raised entrance canopy that reaches out to Salisbury Road at the north-east corner (mapped from level 1).
CANOPY = [[114.1720946, 22.2937021], [114.1724084, 22.2938798], [114.1724547, 22.2938099], [114.1721408, 22.2936322],
          [114.1721339, 22.2936426], [114.1721052, 22.2936859], [114.1720946, 22.2937021]]


def draw(h):
    s = h.site(86)
    part = h.part

    def en(pts):
        """A ring from metres east and north of the pin."""
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = [[[OUTLINE], 0, 8.6, 0, '', None, 0],      # the podium and terraces under the whole site
         [[MAIN], 0, 27.4, 0, '', None, 0],        # the main block, clad in rippled panels since 2019
         [[TOP], 27.4, 34.7, 0, '', None, 0],      # the fifth floor gallery added on the roof
         [[CANOPY], 4.5, 8.6, 0, '', None, 0]]
    # The glass bay on the harbour front, in its frame.
    p.append(part(s.box(-12.4, 23.9, 23.0, 26.2), 8.6, 27.4))
    # The annex gallery at the west end: a taller box at the tip, a lower part against the main block, a roof block.
    p.append(part(en([(-63.8, -30.1), (-73.8, -7.2), (-69.2, 11.8), (-57.7, 12.6), (-57.7, -29.7)]), 0, 12.4))
    p.append(part(en([(-57.7, -29.7), (-57.7, 12.6), (-38.9, 13.9), (-39.2, 10.2), (-48.0, -26.7), (-47.5, -29.0)]), 0, 10.8))
    p.append(part(en([(-69.0, -18.0), (-69.0, 2.0), (-55.5, 2.0), (-55.5, -18.0)]), 12.4, 15.0))
    # Its mark: the harbour front, the fifth floor on top, the framed glass bay, the low annex to the west.
    mark = ['....######.',
            '..#########',
            '..###...###',
            '..###...###',
            '###.#...###',
            '###########',
            '###########']
    # Seen from the harbour promenade: the camera looks north at the south face.
    return {'o': [OUTLINE], 'p': p, 'v': 356, 'g': mark}
