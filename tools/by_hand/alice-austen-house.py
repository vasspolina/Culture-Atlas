"""Alice Austen House (Clear Comfort), Staten Island, New York: a one-room Dutch farmhouse of about 1690, bought by John
Haggerty Austen in 1844 and remodelled and enlarged into a Gothic Revival cottage (the Landmarks report credits the
long low range facing the Narrows to James Renwick), with later additions at the south end, the rear and the north.
One and a half storeys under one long shingled roof, cresting on the ridge, three gabled dormers with scrolled
bargeboards, a full-length porch on the water side, three chimneys, and an L-shaped plan from the rear wing.

Sources: OpenStreetMap way 244060305 (building, name "Alice Austen House", tourism=museum, height 6.8 m), whose outline
is kept as `o` and gives the plan positions; Wikipedia; the NRHP nomination and NYC Landmarks report as quoted in
search results (east porch running the full length, dormers, chimneys, building stages). Photographs seen: Wikimedia
Commons Clear_Comfort_01.jpg (the long front, three dormers, two chimneys, ridge cresting) and
Alice_Austen_House_06.JPG (from the beach below, the house on its bank above the shore).
Published: OSM height 6.8 m (NYC survey). Estimated from the photographs: eaves about 3 m, ridge 7 m, dormers 5.6 m,
chimneys 8.3 m, rear wing 6 m, the low rear strip and the small enclosed porch at the south end 3.2 to 3.5 m. The
roof is drawn symmetric and hipped; the real roof sweeps lower over the porch on the water side.

Frame: h.site(148) at the record's pin, which lies inside the building: `along` runs south-east down the long range,
`out` runs south-west from the water (north-east) front towards the rear wing, in metres. The water front faces
north-east, so the camera looks south-west.
"""

OSM = [(-74.0628921, 40.6150749), (-74.062913, 40.6150648), (-74.062978, 40.6150335), (-74.0629819, 40.6150382),
       (-74.0629912, 40.6150337), (-74.0630054, 40.6150362), (-74.0630126, 40.6150449), (-74.0630095, 40.6150565),
       (-74.0630003, 40.6150609), (-74.0630079, 40.6150701), (-74.0630315, 40.6150587), (-74.0630575, 40.6150901),
       (-74.0631228, 40.6150586), (-74.0631388, 40.6150779), (-74.0631418, 40.6150815), (-74.0631472, 40.615088),
       (-74.0631651, 40.6151095), (-74.0630966, 40.6151425), (-74.0631192, 40.6151698), (-74.0630967, 40.6151806),
       (-74.0630323, 40.6152116), (-74.0630131, 40.6152208), (-74.0629526, 40.6151478), (-74.062946, 40.6151399),
       (-74.0629392, 40.6151317)]


def draw(h):
    s = h.site(148)
    part = h.part
    o = [[list(p) for p in OSM] + [list(OSM[0])]]
    p = [
        # the long range under one hipped roof, porch side to the north-east (out negative)
        part(s.box(-8.4, 10.8, -7.6, 1.0), 0, 7.0, 4.0, 'hipped'),
        # low rear strip behind the main roof
        part(s.box(-8.4, 6.1, 1.0, 3.1), 0, 3.5, 0.8, 'skillion'),
        # rear (kitchen) wing to the south-west, the foot of the L
        part(s.box(-4.7, 2.0, 3.1, 9.9), 0, 6.0, 2.8, 'gabled'),
        # small enclosed porch at the south-east end
        part(s.box(6.1, 10.2, 1.0, 3.4), 0, 3.2),
    ]
    # three gabled dormers on each long slope
    for a in (-4.0, 0.6, 7.3):
        p.append(part(s.box(a - 0.8, a + 0.8, -6.8, -4.8), 2.8, 5.6, 1.3, 'gabled'))
        p.append(part(s.box(a - 0.8, a + 0.8, -1.6, 0.4), 2.8, 5.6, 1.3, 'gabled'))
    # chimneys
    p.append(part(s.box(9.0, 9.8, -3.7, -2.9), 5.0, 8.3))
    p.append(part(s.box(-4.9, -4.1, -2.4, -1.6), 5.5, 8.3))
    p.append(part(s.box(-1.6, -0.8, 6.0, 6.8), 4.5, 7.2))
    g = [
        ".#...#...#.",
        "###.###.###",
        ".#########.",
        "###########",
        ".#.#.#.#.#.",
        ".#.#.#.#.#.",
        "###########",
    ]
    return {'o': o, 'p': p, 'v': 238, 'g': g}
