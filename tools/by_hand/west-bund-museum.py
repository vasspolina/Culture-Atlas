"""West Bund Museum, 2600 Longteng Avenue, Xuhui, Shanghai (David Chipperfield Architects, 2013-2019; opened November 2019).

Sources: the architects' project page and ArchDaily (three gallery volumes, each 17 m high, in a pinwheel round a central
lobby with a double-height atrium; the atrium roof stays below the galleries' roofline and cantilevers out toward the
road and the river on a tapering column at each end; 22,000 m2), the published plans, section and east elevation
(with its 20 m scale bar), two Wikimedia Commons photographs ("West Bund Museum, Shanghai, Jun 2020.jpg": the east
canopy on its column over the two-storey lobby front and the stair coming down beside it; "Appearance of west bund
museum shanghai, June 2020.jpg": a gallery box in its gridded glass skin) and Esri World Imagery at zoom 19.

Heights: the 17 m galleries are published; the east elevation, scaled, gives the same 17 m, the canopy 11.1 to 13.1 m
and the lobby block 7 m, the open stair running down from that terrace over some 27 m. Plan was measured on the aerial
image: the three boxes (north about 27 x 50 m on 3 degrees, southwest about 24 x 42 m on 15 degrees, southeast about
27 x 39 m on 80 degrees), the atrium roof and its central skylight, the terrace and stair east of the north box. The
image is taken from the east, so every roof is drawn some 7 m west and 3 m south of its walls (the east facades show
as pale strips); the corners below are the roofs moved back by that lean, scaled to each part's height. OpenStreetMap's
single outline (way 745277168) agrees to within a few metres. Estimated: the skylight frame 0.8 m, the lobby block's
extent under the east canopy, the columns 1.6 m across and their places. The raised esplanade the building stands on,
and the cafe pavilion the architects place at the river's edge (not identified on the image), are left out.

Coordinates are metres east and north of the pin (`h.site(0)`: along = north, out = east); the pin sits in the
central atrium, on the building.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The three gallery boxes, 17 m, clad in translucent glass, flat roofs with north-light rows behind a parapet.
    north = [(-15.5, 60.9), (11.7, 59.2), (9.0, 9.5), (-17.8, 11.0)]
    southwest = [(-30.2, 5.9), (-7.6, -0.5), (-18.2, -40.7), (-40.8, -34.4)]
    southeast = [(-5.9, -19.0), (32.0, -11.8), (36.7, -38.2), (-1.2, -45.4)]
    for box in (north, southwest, southeast):
        p.append(part(ring(box), 0, 17.0))
    # The lobby between them, up to the underside of the atrium roof.
    lobby = [(-30.2, 5.9), (-17.8, 10.6), (30.0, 9.6), (32.0, -11.8), (-5.9, -19.0), (-7.6, -0.5)]
    p.append(part(ring(lobby), 0, 11.0))
    # The atrium roof: one slab across the site, lower than the boxes, cantilevered west to the road and east to the river.
    roof = [(-34.2, 11.1), (41.2, 8.5), (42.5, -12.4), (30.1, -12.5), (-7.8, -19.8), (-9.5, -1.3), (-32.0, 5.1)]
    p.append(part(ring(roof), 11.0, 13.0))
    # The skylight over the atrium.
    p.append(part(ring([(-1.9, 2.5), (20.3, 3.3), (20.3, -10.8), (-1.4, -12.0)]), 13.0, 13.8))
    # The tapering columns under the two ends of the canopy.
    for e, n in ((-31.5, 8.6), (38.5, -2.0)):
        p.append(part(s.circle(n, e, 0.8, 12), 0, 11.0))
    # The river front: the two-storey lobby block under the east canopy, its roof a terrace that runs north beside the
    # north box and comes down to the esplanade as a long open stair.
    p.append(part(ring([(28.0, 9.0), (35.5, 8.8), (35.5, -12.2), (30.0, -12.4)]), 0, 7.0))
    p.append(part(ring([(20.2, 11.4), (27.8, 11.4), (25.8, 25.0), (19.8, 25.0)]), 0, 7.0))
    n0, n1 = 25.0, 45.9
    for i in range(4):
        a, b = n0 + (n1 - n0) * i / 4, n0 + (n1 - n0) * (i + 1) / 4
        # the stair's two sides narrow toward the north, as the aerial image shows
        def west(n):
            return 19.8 - 1.2 * (n - n0) / (n1 - n0)
        def east(n):
            return 25.8 - 2.8 * (n - n0) / (n1 - n0)
        p.append(part(ring([(west(a), a), (east(a), a), (east(b), b), (west(b), b)]), 0, round(7.0 * (4 - i) / 5, 2)))
    terrace = [(18.6, 45.9), (23.0, 45.9), (27.8, 11.4), (20.2, 11.4)]

    # The ground covered: the three boxes and the atrium roof as one ring, the terrace and its stair as another.
    whole = [(-15.5, 60.9), (11.7, 59.2), (9.1, 9.6), (41.2, 8.5), (42.5, -12.4), (32.1, -12.45), (36.7, -38.2),
             (-1.2, -45.4), (-5.83, -19.42), (-7.8, -19.8), (-9.06, -6.05), (-18.2, -40.7), (-40.8, -34.4),
             (-30.53, 4.68), (-32.0, 5.1), (-34.2, 11.1), (-17.8, 11.0)]
    o = [ring(whole), ring(terrace)]
    # Its mark: the near glass box, the canopy slab on its column over the lobby front, the next box beyond.
    mark = ['###........',
            '###........',
            '#########..',
            '###....#.##',
            '###....#.##',
            '###....#.##',
            '######.#.##',
            '######.#.##',
            '###########']
    # Seen from the river, as the east elevation and the entrance photographs show it: the camera looks west.
    return {'o': o, 'p': p, 'v': 262, 'g': mark}
