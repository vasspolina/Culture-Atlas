"""Vleeshal, Markt 1, Middelburg: the former meat hall on the ground floor of the Stadhuis (town hall), at the south-west
end of its Markt facade. The Vleeshal is an organisation housed in the town hall, so the drawing is of the Stadhuis
as a whole; no other drawing in tools/by_hand covers it.

Stadhuis: built 1452 to 1520 by the Keldermans family (Andries, Matthijs and Jan; the tower by Antoon I, 1512 to
1516, its present top 1560 to 1562; the Vleeshal frame and both gables by Rombout II). Burnt out on 17 May 1940, its
Gothic facades rebuilt and new rear work added in matching style by H. van Heeswijk and M.J.J. van Beveren, reopened
1950. Sources: the Dutch Wikipedia article (dates, architects, the Vleeshal under the Burgerzaal), OpenStreetMap way
288709610 (BAG outline, tagged Stadhuis, its description naming the Vleeshal beside the town hall on the Markt) and
the Vleeshal node at the south-west corner, the Wikimedia Commons photograph "20040103 Middelburg Stadhuis.jpg" (the
Markt facade from the south: the cross gable at the left end, nine bays under a steep roof with two rows of
dormers, an octagonal corner turret at the right, the tower rising behind the roof), and a published height of 55 m
(180 ft, skyscraperpage) to the top of the tower's spire.
Published: the 55 m tower top. From the BAG outline: the 30.4 m Markt front and the 55 m depth along Lange
Noordstraat. Estimated from the photograph: eaves at 14 m and ridge at 21 m, the cross gable to 24 m, the turret to
29 m, the tower's square shaft (7 m) to 38 m and its octagonal lantern to 47 m. Where the tower stands behind the
roof (about 15 to 22 m back, a little right of the middle) and the rear wings' heights (eaves 12 m, ridge 17 m) are
estimates; no aerial view was seen.
`along` runs north-east up the Markt facade from its south-west corner (Helm); `out` runs south-south-east into the
Markt, so the building lies at out = -56 to 0.
"""


def draw(h):
    corner = (3.6108831, 51.498717)            # south-west corner of the Markt front, on the Helm
    s = h.site(66.9, corner[1], corner[0])
    part = h.part
    o = [[3.6108012, 51.4992346], [3.6107993, 51.4992334], [3.6107965, 51.4992295], [3.6108036, 51.4992218],
         [3.6108094, 51.4992236], [3.6109124, 51.499095], [3.6108431, 51.4990723], [3.6108406, 51.4990689],
         [3.6108251, 51.499064], [3.6108203, 51.4990653], [3.6108196, 51.4990649], [3.6108064, 51.4990803],
         [3.6106685, 51.4990359], [3.6106955, 51.4989949], [3.6108831, 51.498717], [3.6112857, 51.4988244],
         [3.6112893, 51.4988208], [3.6113131, 51.4988161], [3.6113349, 51.4988226], [3.6113433, 51.4988379],
         [3.6113333, 51.4988517], [3.6113084, 51.4988568], [3.6113026, 51.4988551], [3.6111712, 51.4990024],
         [3.6110528, 51.4991364], [3.6109433, 51.499276], [3.6109359, 51.4992772], [3.6108079, 51.4992351],
         [3.6108052, 51.4992359], [3.6108012, 51.4992346]]
    p = []
    # The Gothic hall along the Markt (Vleeshal below, Burgerzaal above): steep roof running with the front.
    p.append(part(s.ring([(0, 0), (30.4, 0), (31.6, -14), (0, -14)]), 0, 21, 7, 'gabled'))
    # The Vleeshal's cross gable at the south-west end, its ridge running back from the Markt.
    p.append(part(s.box(0, 8, -14, 0.4), 0, 24, 10, 'gabled'))
    # The octagonal corner turret at Lange Noordstraat, with its spire.
    p.append(part(s.circle(33.0, -0.6, 2.4, 8), 0, 22))
    p.append(part(s.circle(33.0, -0.6, 2.0, 8), 22, 29, 7, 'cone'))
    # The rear wings (rebuilt after 1940): the middle block to the west side, the narrower back block.
    p.append(part(s.ring([(0, -14), (31.6, -14), (30.8, -21.4), (29.1, -38.3), (0.2, -38.5), (0.2, -33.6)]),
                  0, 17, 5, 'gabled'))
    p.append(part(s.ring([(11.0, -38.4), (29.1, -38.3), (28.3, -55.6), (17.4, -55.2), (18.4, -37.9), (11.0, -37.9)]),
                  0, 17, 5, 'gabled'))
    # The tower behind the roof: square shaft, octagonal lantern, onion and spire.
    p.append(part(s.box(16, 23, -22, -15), 0, 38))
    p.append(part(s.circle(19.5, -18.5, 3.3, 8), 38, 47))
    p.append(part(s.circle(19.5, -18.5, 2.6, 16), 47, 51.5, 4.5, 'onion'))
    p.append(part(s.circle(19.5, -18.5, 0.6, 8), 51.5, 55, 3.5, 'cone'))
    # Its mark: the tower over the long roof, the cross gable at the left, the turret at the right.
    mark = ['......#....',
            '......#....',
            '.....###...',
            '.....###...',
            '.#...###...',
            '###..###..#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The Markt facade faces south-south-east: the camera looks north-north-west at it.
    return {'o': [o], 'p': p, 'v': 337, 'g': mark}
