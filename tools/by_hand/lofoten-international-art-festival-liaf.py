"""Lofoten International Art Festival (LIAF), Svolvaer: the festival has no fixed venue, so this draws the seat of its
organiser, the North Norwegian Art Centre (Nordnorsk Kunstnersenter, NNKS), Torget 20 on the square in Svolvaer, where
the record's pin falls (on OpenStreetMap's gallery node 6604884335). NNKS moved its gallery and offices here from
Svinoya in 2009; the gallery and shop take the ground floor.

The building: an old timber house of three storeys, clad in grey vertical boarding, with a tiled gabled roof whose
ridge runs along the square, a small hipped dormer in the middle of the front slope, a top storey set back behind a
lean-to roof over the first floor, and at its west end a two-storey bay with a flat top that stands a little forward.
Thon Hotel Lofoten's low glazed entrance block adjoins it to the east, the hotel's glass tower rises behind.

Sources: the NNKS photograph of the front from the square (Kjell Ove Storvik, on nnks.no) and the visitnorway.com
listing photographs (front, and front with the hotel behind); OpenStreetMap: the house is part of one large mapped
building, way 1009814689 (Torget 18-22, which also takes in the tourist office and the hotel entrance block); the
small jogs in that way's north edge give the house's frontage (about 13.2 m) and its bay (4 m wide, 0.5 m forward),
which match the proportions in the photographs. Nothing is published about the house's size: every height is
estimated from the photographs, with the frontage as the scale (ground floor 3.2 m, first floor to 6.4 m, eaves 8.6 m,
ridge 11 m). The house's depth (11 m) is an estimate: only the front is seen in the photographs, and no aerial view
clear enough to show the roof was found. Behind it a one-storey block (4.2 m, estimated) fills the mapped ground back to
the hotel's north wall, where OpenStreetMap places the gallery; its height is a guess.

Frame: `along` runs east along the square front (bearing 87) from the house's front corner at the bay; `out` runs
south, into the block. The front faces north onto the square, so the camera looks south.
"""

BEARING = 87
LAT, LON = 68.231846, 14.565010    # front line of the main body, at the east side of the bay
A0, A1 = -4.0, 9.2                 # west end (bay) and east end of the house
DEPTH = 11.0


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []

    # Ground and first floor, main body, and the bay at the west end standing 0.5 m forward with its flat top.
    p.append(part(s.box(0, A1, 0, DEPTH), 0, 6.4))
    p.append(part(s.box(A0, 0, -0.5, DEPTH), 0, 6.6))

    # The lean-to roof over the first floor in front of the set-back top storey, falling to the square.
    p.append([[s.box(0, A1, -0.2, 1.2)], 6.0, 6.9, 0.9, 'skillion', (BEARING + 270) % 360, 0])

    # Top storey set back 1.2 m, full width, under the tiled gabled roof (ridge along the square).
    p.append(part(s.box(A0, A1, 1.2, DEPTH), 6.0, 11.0, 2.4, 'gabled'))

    # The dormer in the middle of the front slope, with its own low hipped roof.
    p.append(part(s.box(0.7, 5.9, 1.2, 4.6), 8.0, 10.1, 0.8, 'hipped'))

    # Behind the house, the ground floor runs on back to the hotel's north wall: a low flat block (the deep gallery
    # room in the NNKS interior photographs; the gallery node, the pin, lies here).
    back = [(A1, DEPTH), (A1, 17.4), (-3.1, 19.0), (A0, 19.0), (A0, DEPTH)]
    p.append(part(s.ring(back), 0, 4.2))

    o = [s.ring([(A0, -0.5), (0, -0.5), (0, 0), (A1, 0), (A1, 17.4), (-3.1, 19.0), (A0, 19.0)])]

    # Its mark: the front from the square, the long tiled roof with the dormer, the set-back top storey over the
    # lean-to, the bay on the right, the shop windows below.
    g = [
        '...........',
        '...#####...',
        '.#########.',
        '###########',
        '.#.#.#.#.#.',
        '##########.',
        '.#.#.#.####',
        '.#.#.#.#..#',
        '###########',
        '.##.##.#..#',
        '.##.##.#..#',
    ]
    return {'o': o, 'p': p, 'v': (BEARING + 90) % 360, 'g': g}
