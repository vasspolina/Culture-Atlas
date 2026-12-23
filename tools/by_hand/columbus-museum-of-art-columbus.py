"""Columbus Museum of Art, 480 East Broad Street, Columbus, Ohio.

Three buildings joined into one: the Ross Building (Richards, McCarty and Bulford, 1929-31), Second Renaissance
Revival, two floors of limestone under a truncated copper hipped roof, facing Broad Street with a central section
projecting in front of two wings and three arched portals; the 1974 rear addition (the Ross Wing, about 38,000 sq ft,
"visually unobtrusive"); and the Margaret M. Walter Wing (DesignGroup, Michael Bongiorno, opened October 2015), a
two-storey long bar of galleries on the east side, its upper floor clad in pre-patinated copper with glass
"cinematic" ends and cantilevered at the south end over the shop, joined to the old buildings by a glass concourse.

Sources: the OpenStreetMap outline of the museum (way 293476179, wikidata Q5935366), Wikipedia (style, two floors,
roof, projecting centre), worldconstructionnetwork.com (two-storey bar on the east side, three bridges, glazed
concourse), a Bluffton University photo page (cantilevered second storey, copper over limestone). No photographs or
aerials were viewed directly (Wikimedia was rate-limited). The footprint is OpenStreetMap's, and is square to a
bearing of 82 degrees, so the parts are boxes in that frame. Every height is estimated from the floor counts:
1931 building walls 12 m with a low roof to 15 m, centre 13/16 m; 1974 wing 10 m; concourse 11 m; Walter Wing
upper box 6.5 to 14 m. The split between the 1931 block and the 1974 wing (out = 0) and the length of the
cantilever (ground floor ends 12 m short of the south end) are estimates.

along: east, with Broad Street (bearing 82); out: square to it, positive towards Broad Street (south).
"""


def draw(h):
    s = h.site(82)
    P = h.part
    p = [
        # the 1931 Ross Building: two wings and the projecting centre, low truncated copper hipped roofs
        P(s.box(-43.1, 19.1, 0, 31.5), 0, 12),
        P(s.box(-41.5, 17.5, 1.5, 30), 12, 15, 3, 'hipped'),
        P(s.box(-22.5, -0.5, 25, 35.8), 0, 13),
        P(s.box(-22.0, -1.0, 25.5, 35.3), 13, 16, 3, 'hipped'),
        # 1974 rear wing
        P(s.box(-30.5, 19.1, -29.0, 0), 0, 10),
        P(s.box(-41.4, -30.5, -9.4, 0), 0, 10),
        P(s.box(-21.2, -2.4, -38.5, -29.0), 0, 9),
        P(s.box(15.4, 18.4, -29.4, -26.3), 0, 10),
        # glazed concourse between the old buildings and the Walter Wing
        P(s.box(19.1, 25.7, -29.4, 20.5), 0, 11),
        # Margaret M. Walter Wing: limestone ground floor, copper upper box cantilevered to the south
        P(s.box(25.6, 41.4, -43.0, 34.0), 0, 6.5),
        P(s.box(25.6, 41.4, -43.0, 46.0), 6.5, 14),
    ]
    o = [s.ring([(41.2, -43.0), (25.5, -43.0), (25.6, -29.5), (15.4, -29.8), (-2.4, -29.8), (-2.4, -38.5),
                 (-21.2, -38.5), (-21.2, -29.0), (-30.5, -29.0), (-30.5, -9.4), (-41.4, -9.4), (-43.1, 0.3),
                 (-43.1, 22.4), (-41.5, 31.5), (-22.5, 31.5), (-22.5, 35.8), (-0.5, 35.7), (-0.5, 31.1),
                 (19.1, 31.1), (19.0, 22.0), (25.8, 20.5), (25.9, 46.0), (41.5, 46.0)])]
    g = [
        '...........',
        '....###....',
        '..#######..',
        '###########',
        '#.#.....#.#',
        '#.#.....#.#',
        '###.#.#.###',
        '#.##.#.##.#',
        '#.##.#.##.#',
        '###########',
    ]
    return {'o': o, 'p': p, 'v': 352, 'g': g}
