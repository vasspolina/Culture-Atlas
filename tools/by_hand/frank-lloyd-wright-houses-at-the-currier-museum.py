"""Frank Lloyd Wright's two Usonian houses on Heather Street, Manchester, New Hampshire, run by the Currier Museum of Art:
the Isadore and Lucille Zimmerman House, 223 Heather Street (designed 1950, built 1951-52; red glazed brick and Georgia
cypress, one storey, rooms in a line round a central chimney, a raised living room under a clerestory) and the Toufic
and Mildred Kalil House, 117 Heather Street (1955-57; a Usonian Automatic of concrete block, flat roofs). The museum
building itself, 2.8 km south at 150 Ash Street, is drawn in currier-museum-of-art.py, which leaves both houses out.

Sources: English Wikipedia on both houses (addresses, coordinates 43.02172, -71.46287 for the Zimmerman House and
43.0215, -71.4654 for the Kalil House, materials, the Kalil House's 1,380 sq ft); OpenStreetMap, whose two unnamed
footprints at those coordinates (ways 871561813 and 871561810) line up with the roofs on Esri World Imagery at zoom 19:
a long staggered bar in the trees south of the Heather Street cul-de-sac (Zimmerman) and an L of reddish flat roofs
on the next lot west (Kalil). No photograph could be fetched while drawing (Wikimedia was refusing requests), so the
heights are estimates for one-storey Usonian houses: walls and roofs about 3 m, the Zimmerman living room and the Kalil
living wing raised to about 4 to 4.6 m, the chimneys about 1 m above the roofs. All roofs are drawn flat. A small
square OpenStreetMap shed east of the Kalil House, not visible under the trees, is left out.

Each house has its own frame at its first mapped corner. Zimmerman: `along` runs west-north-west down the bar
(bearing 290), `out` runs north-north-east; the south wall is the straight line from (0, 0) to (31.8, 6.3). Kalil:
`along` runs north-east (bearing 38), `out` runs south-east; the bedroom bar lies along, the living wing runs out to
the south-east.
"""


def draw(h):
    part = h.part
    p = []
    # Zimmerman House.
    z = h.site(290, 43.0217075, -71.462596)
    def south(a):
        return 0.198 * a
    zim = [
        # the east end, by the drive
        [(0, 0), (1.3, -6.5), (12.4, -4.3), (12.4, south(12.4))],
        # the deepest part, the living room
        [(12.4, -4.3), (13.6, -10.4), (21.4, -8.8), (21.4, south(21.4)), (12.4, south(12.4))],
        [(21.4, -5.9), (20.9, -6.0), (28.7, -4.4), (28.7, south(28.7)), (21.4, south(21.4))],
        # the west end
        [(28.7, -1.3), (28.1, -1.4), (36.0, 0.1), (34.9, 5.7), (32.1, 5.1), (31.8, 6.3), (28.7, south(28.7))],
    ]
    for ring, top in zip(zim, (3.1, 4.6, 3.3, 3.0)):
        p.append(part(z.ring(ring), 0, top))
    p.append(part(z.box(20.0, 23.5, -3.5, -0.5), 0, 5.6))     # the central chimney
    # Kalil House.
    k = h.site(38, 43.0215216, -71.4652367)
    bar = [(0, 0), (-1.2, 4.8), (-6.5, 3.5), (-6.7, 4.4), (-12.9, 2.9), (-13.8, 6.5), (-22.8, 4.3), (-20.4, -5.6),
           (-18.2, -5.1), (-17.7, -6.8), (-13.8, -5.9), (-9.1, -7.2), (-10.2, -2.5)]
    wing = [(-13.8, -5.9), (-11.3, -16.4), (-5.7, -15.0), (-7.7, -6.9), (-9.1, -7.2)]
    p.append(part(k.ring(bar), 0, 3.0))
    p.append(part(k.ring(wing), 0, 4.0))
    p.append(part(k.box(-16.5, -11.0, -5.5, 1.5), 3.0, 3.8))    # the raised roof over the kitchen core
    p.append(part(k.box(-13.6, -11.6, -3.5, -1.5), 0, 4.8))     # the chimney
    outline_z = z.ring([(0, 0), (1.3, -6.5), (12.4, -4.3), (13.6, -10.4), (21.4, -8.8), (20.9, -6.0),
                        (28.7, -4.4), (28.1, -1.4), (36.0, 0.1), (34.9, 5.7), (32.1, 5.1), (31.8, 6.3)])
    outline_k = k.ring(bar[:11] + wing[1:4] + bar[11:])
    # Its mark: a long low brick house, the living room raised under its clerestory, the chimney above.
    mark = ['...........',
            '......#....',
            '......#....',
            '...######..',
            '...#.#.##..',
            '###########',
            '#.#.#####.#',
            '###########']
    # Seen from the south, across the garden side of the Zimmerman House: the camera looks north-north-east.
    return {'o': [outline_z, outline_k], 'p': p, 'v': 20, 'g': mark}
