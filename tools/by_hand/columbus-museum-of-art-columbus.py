"""Columbus Museum of Art, 480 East Broad Street, Columbus, Ohio.

Three buildings joined into one: the Ross Building (Richards, McCarty and Bulford, 1929-31), limestone, facing Broad
Street with a centre of three arches in front of two wings; the 1974 rear addition; and the Margaret M. Walter Wing
(DesignGroup, Michael Bongiorno, 2015), a bar on the east side with a glass and limestone ground floor and a box of
pre-patinated copper over it, joined to the old buildings by a glass concourse.

Footprint: OpenStreetMap way 293476179, square to a bearing of 82 degrees, so the parts are boxes in that frame.
Roof plan: the Esri World Imagery vertical aerial (taken with this outline laid on it): the brown metal roof runs round
the front and the two sides of the 1931 building only, over low flat roofs, with the hipped glass roof of the central
court between two small hipped roofs in the middle; three roof lights stand across the east half of the Walter Wing.
Photographs (Wikimedia Commons): Columbus Museum of Art 01 (front), 02 to 04 (north side), 05 to 07 (Walter Wing from
the north-east, south-west and south-east), Columbus CMA 01 (from Broad Street), Columbus, Ohio (2018) 380 and 386 (west
side; the two wings from the south), and DPLA ced01bf1 (the west side before 2015).
Heights were measured in the photographs that look square at a front of known width (the 22 m centre of the 1931
building, the 15.8 m north end of the Walter Wing) and are good to about a metre: 1931 parapets 10.8 m (centre) and
10.3 m (wings), roofs 2 m more; Walter Wing copper box from 4.8 to 13 m; 1974 wing and concourse 11.3 to 11.5 m. No
published height was found.
Estimated: the copper box's overhang at both ends, 4 to 4.5 m; the glass court roof, 14.2 m, and the small roofs beside
it, 13 m; the low service block on the west side, 5 m. The 1931 roof has a flat top about 2.5 m wide, drawn as a ridge.

along: east, with Broad Street (bearing 82); out: square to it, positive towards Broad Street (south).
"""


def draw(h):
    s = h.site(82)
    P = h.part
    p = [
        # the 1931 Ross Building: walls and low inner roofs, then the roof round the west, south and east sides
        P(s.box(-43.1, 19.1, 0, 31.3), 0, 10.3),
        P(s.box(-43.1, -34.6, 0, 31.3), 10.3, 12.2, 1.9, 'hipped'),
        P(s.box(-43.1, 19.1, 22.8, 31.3), 10.3, 12.2, 1.9, 'hipped'),
        P(s.box(10.8, 19.1, 0, 31.3), 10.3, 12.2, 1.9, 'hipped'),
        # the projecting centre with the three arches
        P(s.box(-22.5, -0.5, 22.0, 35.8), 0, 10.8),
        P(s.box(-22.5, -0.5, 24.0, 35.8), 10.8, 12.8, 2.0, 'hipped'),
        # the glass roof of the central court, between two small hipped roofs
        P(s.box(-24.0, -0.8, 2.3, 18.0), 10.3, 14.2, 3.0, 'hipped'),
        P(s.box(-31.0, -24.0, 4.5, 17.0), 10.3, 13.0, 2.0, 'hipped'),
        P(s.box(-0.8, 6.0, 4.5, 17.0), 10.3, 13.0, 2.0, 'hipped'),
        # 1974 rear wing, its north block with the glazed front, the low service block on the west side
        P(s.box(-30.5, 19.1, -29.4, 0), 0, 11.3),
        P(s.box(-21.2, -2.4, -38.5, -29.4), 0, 11.5),
        P(s.box(-41.4, -30.5, -9.4, 0), 0, 5.0),
        # glass concourse between the old buildings and the Walter Wing
        P(s.box(19.1, 25.6, -29.4, 20.5), 0, 11.3),
        # Margaret M. Walter Wing: ground floor, copper box overhanging it at both ends, three roof lights
        P(s.box(25.6, 41.4, -39.0, 41.5), 0, 4.8),
        P(s.box(25.6, 41.4, -43.0, 46.0), 4.8, 13.0),
        P(s.box(30.8, 40.8, -26.4, -24.0), 13.0, 14.2),
        P(s.box(30.8, 40.8, -5.2, -2.4), 13.0, 14.2),
        P(s.box(30.8, 40.0, 18.0, 20.0), 13.0, 14.2),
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
