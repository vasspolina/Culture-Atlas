"""Bahrain National Museum, Manama (Krohn & Hartvig Rasmussen, opened 15 December 1988).

The museum building only: the National Theatre to the north and the long courtyard block to the south-west (mapped by
OpenStreetMap as the Ministry of Culture) are separate buildings and are left out, and so is the free-standing lattice
pergola of the forecourt.

Sources: OpenStreetMap's footprint (way 28582671, tagged with the museum's name and Wikidata Q869788, one flat 8 m), which
fits the building in Esri World Imagery at zoom 19; that imagery for the plan (a straight spine running south-south-east,
a lower north wing with rows of rooflights at its head, three windowless cubes in a row on the east side and a fourth on
the west, all four turned 45 degrees to the spine and the eastern three joined corner to corner by small links, low
stepped blocks between the spine and the cubes, a lower block at the south end); and Wikimedia Commons photographs
("Manama Bahrain National Museum Exterior 1/3/5", "Bahrainnationalmuseum.JPG", "National Museum Of Bahrain (247465977)",
"Dhow and the Bahrain National Museum.jpg") for the elevations: plain travertine cubes, the top of each vertical corner cut
back in a notch, the lower wings about half their height.

Published: only the floor area (about 20,000 m2 in two buildings) and the opening date. Estimated: every height, from the
photographs (the cubes about twice the long walls beside them) and from shadow lengths in the aerial view: cubes 20 m with
the corner notches over their top 5 m, spine and south block 11 m, stepped blocks 8 to 10 m, north wing 8 m. The cube
size (about 26 m a side, measured on the aerial view) and places from the corners of the mapped outline.

`along` runs down the spine, bearing 158.5 (south-south-east); `out` runs square to it towards the west-south-west, so
the cubes on the sea side sit at negative out. The spine's west wall is at out = -2.5.
"""


def draw(h):
    s = h.site(158.5, 26.2408, 50.5982)
    part = h.part

    def chamfer(pts, c):
        """The corners of a polygon cut back by c metres along each edge."""
        out = []
        n = len(pts)
        for i in range(n):
            (pa, po), (va, vo), (na, no) = pts[i - 1], pts[i], pts[(i + 1) % n]
            for qa, qo in ((pa, po), (na, no)):
                L = ((qa - va) ** 2 + (qo - vo) ** 2) ** 0.5
                out.append((va + (qa - va) * c / L, vo + (qo - vo) * c / L))
        return out

    def diamond(a, o, d):
        return [(a - d, o), (a, o + d), (a + d, o), (a, o - d)]

    p = []
    # The north wing at the head of the spine, with its rooflights.
    p.append(part(s.box(-98.8, -62, -23.2, -2.5), 0, 8.0))
    # The spine, from the north wing to the south block.
    p.append(part(s.box(-62, 33, -14.5, -2.5), 0, 11.0))
    # The low stepped blocks between the spine and the eastern cubes.
    p.append(part(s.box(-62, 33, -21, -14.5), 0, 9.5))
    p.append(part(s.box(-60, 30, -27, -21), 0, 8.0))
    # The south block, where the museum meets the courtyard building.
    p.append(part(s.box(33, 63, -25.7, -2.5), 0, 11.0))
    # The four cubes, turned 45 degrees to the spine: three on the sea side, one on the west.
    d = 18.5
    for a, o in ((-50.7, -43.5), (-14.5, -43.5), (21.3, -43.5), (3.0, 8.0)):
        sq = diamond(a, o, d)
        p.append(part(s.ring(sq), 0, 15.0))
        p.append(part(s.ring(chamfer(sq, 2.6)), 15.0, 20.0))
    # The small square links between the eastern cubes' corners.
    for a in (-32.6, 3.4):
        p.append(part(s.box(a - 3.5, a + 3.5, -47.0, -40.0), 0, 12.0))
    # The ground the building covers, as OpenStreetMap outlines it (way 28582671).
    o = [[50.5984638, 26.2402852], [50.598509, 26.2403012], [50.5986704, 26.2403569], [50.5985705, 26.2405896],
         [50.5985615, 26.2406104], [50.598654, 26.2406451], [50.5987473, 26.2406081], [50.5988612, 26.2408282],
         [50.5986614, 26.2409004], [50.5986447, 26.2409464], [50.5987245, 26.2411254], [50.5985287, 26.241206],
         [50.5985099, 26.2412456], [50.5985921, 26.2414283], [50.5983137, 26.2415205], [50.5982765, 26.2414345],
         [50.5981822, 26.2414035], [50.5980537, 26.2417015], [50.5979026, 26.2416495], [50.5978597, 26.241633],
         [50.5979895, 26.2413318], [50.5979787, 26.241312], [50.5979567, 26.2412733], [50.5980251, 26.2412511],
         [50.5982083, 26.2408469], [50.5980661, 26.2408985], [50.5979618, 26.2406857], [50.5981137, 26.2406257],
         [50.5981995, 26.2405919], [50.5982724, 26.2407057], [50.5983146, 26.2406126], [50.5983314, 26.2405756]]
    # Its mark: a plain cube with its top corners notched, and the lower wing beside it.
    mark = ['.#######...',
            '.#######...',
            '#########..',
            '#########..',
            '#########..',
            '###########',
            '###########',
            '###########',
            '###########']
    # Seen from the sea-side plaza: the camera looks west-south-west across the three cubes in a row.
    return {'o': [o + [o[0]]], 'p': p, 'v': 248, 'g': mark}
