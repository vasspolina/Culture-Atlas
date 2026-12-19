"""Charles H. Wright Museum of African American History, 315 East Warren Avenue, Detroit (Sims-Varner & Associates, 1997).

From the front view from the drop-off loop on the Warren Avenue side (Wikimedia Commons, "Charles Wright African-American
Museum.jpg"), the view from the sculpture plaza on the west across the footbridge ("Charles H. Wright Museum 2011 1.JPG"),
Esri World Imagery at zoom 19 and OpenStreetMap's outline (way 68957303, named for the museum, with its Wikidata item).
The museum is a round drum under a glass dome, stepped back in banded tiers, set into the south corner of a square
three-storey block, with a quarter-round lower wing fanning out to the southeast and two gateways with a chevron and
mask: the main one facing south-southwest down the ramp to the drop-off, the other facing west onto the footbridge.

Published: the dome is 100 ft (30.5 m) across (Wikipedia; the aerial view gives 31 m), the building has three storeys and
125,000 sq ft. Taken from the aerial view and OpenStreetMap: the block's corners (OSM's matches the roof), the drum's
centre and its tiers (24, 22, 20.5 and 17.2 m in radius), the wing's 42 m reach between bearings 120 and 174, the plant
room on the roof, the footbridge. Estimated: every height. The block at 15 m (three storeys; its shadow against the
wing's), the wing at 9 m (in the front view it stops a little under the drum's second band), the drum's bands at 5, 9,
12.5 and 15.5 m, the dome's top at 20.5 m (its rise about a sixth of its width, as photographed), the gateways at 14 m.
The published 55 ft for the dome is taken as the rotunda inside, not the outside.

`along` runs along the front of the drum, toward east-southeast (bearing 101.5); `out` runs from the drum's centre toward
the main entrance (bearing 191.5). The frame's origin is the centre of the drum.
"""

LAT, LON = 42.359000, -83.061006      # the drum's centre


def draw(h):
    s = h.site(101.5, LAT, LON)
    part = h.part
    p = []
    # The square block, three storeys, as OpenStreetMap outlines it (its fourth corner falls inside the drum).
    A, B, C = [-83.0613506, 42.3593929], [-83.060766, 42.3596107], [-83.0604378, 42.3591125]
    D = [round(A[0] + C[0] - B[0], 7), round(A[1] + C[1] - B[1], 7)]
    p.append(part([A, B, C, D, A], 0, 15.0))
    # The plant room on its roof, from the aerial view (metres east and north of the pin).
    pin = h.site(0)
    p.append(part(pin.ring([(24.7, -19.0), (29.8, -5.1), (6.4, 5.3), (2.0, -8.6)]), 15.0, 19.0))
    # The lower wing that fans out to the southeast, between bearings 120 and 174.
    p.append(part(s.arc(0, 0, 12.0, 42.0, 120 - 101.5, 174 - 101.5, 18), 0, 9.0))
    # The drum, stepped back in bands, and the glass dome.
    for r, lo, hi in ((24.0, 0, 5.0), (22.0, 5.0, 9.0), (20.5, 9.0, 12.5), (17.2, 12.5, 15.5)):
        p.append(part(s.circle(0, 0, r), lo, hi))
    p.append(part(s.circle(0, 0, 15.4), 15.5, 20.5, 5.0, 'dome'))
    # The two gateways: tall slabs that stand proud of the drum, the main one toward the drop-off, one onto the footbridge.
    for bearing in (191.5, 284.0):
        g = h.site(bearing, LAT, LON)
        p.append(part(g.box(18.5, 25.5, -4.0, 4.0), 0, 14.0))
    # The footbridge from the sculpture plaza to the west gateway, over the sunken garden.
    w = h.site(284.0, LAT, LON)
    p.append(part(w.box(25.0, 46.0, -3.2, 3.2), 0, 1.2))
    # The ground it covers: OpenStreetMap's outline, which matches the aerial view.
    o = [[-83.0613506, 42.3593929], [-83.060766, 42.3596107], [-83.0604378, 42.3591125], [-83.0605961, 42.3590561],
         [-83.060675, 42.3590241], [-83.0606741, 42.3590018], [-83.0606729, 42.3589817], [-83.0606772, 42.358954],
         [-83.0606873, 42.3589262], [-83.0606989, 42.3589044], [-83.0607185, 42.3588827], [-83.0605715, 42.3588203],
         [-83.0605524, 42.358813], [-83.0605794, 42.3587864], [-83.0606177, 42.3587509], [-83.0606522, 42.3587231],
         [-83.0606973, 42.3586959], [-83.0607356, 42.3586746], [-83.0607739, 42.3586632], [-83.0608172, 42.358649],
         [-83.0608579, 42.3586397], [-83.0609002, 42.3586336], [-83.0609268, 42.3586312], [-83.0609494, 42.3587744],
         [-83.0610379, 42.3587726], [-83.0610951, 42.3587856], [-83.061154, 42.3588063], [-83.0612224, 42.3588581],
         [-83.0612624, 42.3589188], [-83.0612792, 42.3589706], [-83.0612774, 42.3590163], [-83.0612693, 42.3590403],
         [-83.061261, 42.3590653], [-83.0612301, 42.3591089], [-83.061191, 42.3591419], [-83.0613506, 42.3593929]]
    # Its mark: the glass dome over the banded drum, the gateway in the middle.
    mark = ['...#####...',
            '..#.#.#.#..',
            '.#########.',
            '.#...#...#.',
            '###########',
            '#...###...#',
            '###########',
            '#...#.#...#',
            '###########']
    # Seen as in the front photograph: from the drop-off, looking north-northeast at the main gateway.
    return {'o': [o], 'p': p, 'v': 11, 'g': mark}
