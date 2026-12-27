"""TIFF Lightbox, King Street West at John Street, Toronto (KPMB Architects, with Kirkor Architects and Planners, completed
2010: KPMB's project page). The five-storey home of the film festival fills the block front: a long glass and metal box
over a recessed arcade, whose roof is a wide stair falling eastward along King Street, a dark solid west end, and a
penthouse set back under a thin flat roof.

Sources: OpenStreetMap way 150431484 (outline); Natural Resources Canada's open lidar (HRDEM, Toronto region flight of May
2023, 1 m); Flickr photographs from King and John Streets (south-east) and from the west along King Street.

Measured (lidar): the roof levels, the fall of the stepped roof, the penthouse. Estimated from the photographs: the depth of
the arcade, the two canopies and the glazed second floor, the penthouse wall under its roof. Festival Tower (157 m), the
block of flats that stands on the north-east part of the podium, is a separate building and is not drawn; the podium's
roof under it is set at the level beside it.

Frame: h.site(73.5) at the point below: `along` runs east-north-east with King Street, `out` runs south-south-east
toward it, in metres.
"""

LAT, LON = 43.646835, -79.390221
KING = 27.4        # the King Street face
EAST = 19.2        # the John Street face


def draw(h):
    s = h.site(73.5, LAT, LON)
    part = h.part
    p = [
        part(s.box(-70.6, -22, -16.6, -12), 0, 27.2),        # north strip
        part(s.box(-70.6, -67, -12, 9), 0, 27.2),            # west strip
        part(s.box(-67, -22, -12, -9), 0, 35.2),
        part(s.box(-67, -22, -9, 13.5), 0, 37.0),            # the body
        part(s.box(-64.5, -32, -5, 11.5), 37.0, 42.4),       # penthouse
        part(s.box(-67, -29.5, -7.3, 13), 42.4, 43.6),       # its flat roof, standing out all round
        part(s.box(-70.6, -66.5, 9, KING), 0, 34.6),         # the west end
        part(s.box(-66.5, -59, 13.5, KING), 0, 37.0),
    ]
    # The stepped roof along King Street, falling to the east.
    p.append([[s.box(-59, -43.5, 13.5, KING)], 0, 34.5, 2.3, 'skillion', 73.5, 0])
    p.append([[s.box(-43.5, -21, 13.5, KING)], 10.2, 32.2, 4.3, 'skillion', 73.5, 0])
    p += [
        part(s.box(-21, 1.5, 19.5, KING), 10.2, 31.3),       # the box in front of the tower
        part(s.box(1.5, EAST, 19.5, KING), 10.2, 27.4),      # its corner on John Street
        part(s.box(-22, EAST, -15.8, 19.5), 0, 27.3),        # the podium under the tower
        # Below the box: the arcade, the canopy over it, the glazed second floor and the ledge the box stands on.
        part(s.box(-43.5, 14.5, 13.5, 22.5), 0, 5.2),
        part(s.box(-43.5, EAST + 1, 13.5, KING + 1), 5.2, 6.0),
        part(s.box(-43.5, 16.5, 13.5, 25), 6.0, 10.2),
    ]
    for a in (-38, -30, -22, -14, -6, 2, 10, 18):            # columns of the arcade
        p.append(part(s.box(a - .5, a + .5, 25.6, 26.6), 0, 5.2))
    o = [s.ring([(-70.6, -16.6), (EAST, -15.8), (EAST, KING), (-70.6, KING)])]
    # Its mark: the King Street front: the penthouse roof, the roof stepping down to the east, the dark west end, the box
    # over the arcade.
    mark = ['.######....',
            '..####.....',
            '#####......',
            '########...',
            '###########',
            '###########',
            '###########',
            '####.......',
            '###########',
            '####.#.#.#.',
            '####.#.#.#.']
    # From King and John Streets, to the south-east, as the photographs are taken.
    return {'o': o, 'p': p, 'v': 310, 'g': mark}
