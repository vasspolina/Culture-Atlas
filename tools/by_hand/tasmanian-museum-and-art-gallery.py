"""Tasmanian Museum and Art Gallery, Dunn Place, Hobart: a city block of joined buildings round a courtyard.

Clockwise from the corner of Macquarie and Argyle Streets: the first museum (Henry Hunter, foundation stone 1861, later
extended round its own court; a new wing opened in 1889); the Commissariat Store (1808-10) on Macquarie Street with the
range that runs back from it; the courtyard with its Watergate; the Bond Store (1824-26); the Custom House (1902) on Davey
Street, the side the block is known from; the small Private Secretary's Cottage; and the flat-roofed modern wing on
Argyle Street. Dates: the museum's history as quoted in search results, Wikipedia, and W. Bryden's 1966 paper on the museum.

Plan measured on the state orthophoto (LISTmap, about 0.1 m a pixel), +-0.5 m. OpenStreetMap's single outline has the right
length and bearing but lies some 4 m towards Macquarie Street, where its neighbours agree with the orthophoto; it is
not used. Heights are estimates, none is published. The Custom House: scaled from a square-on photograph of the front
against its measured 51.7 m width (cornice 11, balustrade 12, piers 13.8, centre turrets 16 m); the dome from a view
across the dock. Other walls: storeys and people in photographs. The first museum and the modern wing: the
length of their shadows on Argyle Street against the Custom House's; no photograph of the modern wing from the street
was found, so its height, and that of the low link beside the first museum, are the least certain.

`along` runs up Davey and Macquarie Streets to the north-east (44.2 degrees), `out` towards Davey Street and the dock.
"""


def draw(h):
    s = h.site(44.2, -42.88199, 147.33201)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)

    # The Custom House: three ranges round the back of the Bond Store, low roofs behind a balustrade.
    box(-2.0, 49.0, 26.5, 36.0, 0, 11.2)
    box(-2.0, 9.0, 21.6, 26.5, 0, 11.2)
    box(39.0, 49.0, 11.0, 26.5, 0, 11.2)
    box(9.0, 29.0, 22.3, 26.5, 0, 10.6)
    box(-2.2, 49.3, 35.2, 36.2, 11.2, 11.9)
    box(-2.4, -1.4, 21.4, 36.2, 11.2, 11.9)
    box(48.3, 49.3, 10.8, 36.2, 11.2, 11.9)
    box(39.0, 49.3, 10.8, 11.8, 11.2, 11.9)
    # Its end pavilions, a little proud of the front, and the tall piers that stand above the balustrade.
    box(-2.6, 4.0, 30.0, 36.6, 0, 12.4)
    box(42.8, 49.5, 30.0, 36.6, 0, 12.4)
    for a, o in ((-1.7, 22.3), (-1.7, 35.8), (3.1, 35.8), (17.3, 35.8), (29.5, 35.8), (43.7, 35.8), (48.6, 35.8),
                 (48.6, 22.3), (48.6, 11.7), (40.6, 11.7)):
        box(a - 0.8, a + 0.8, o - 0.8, o + 0.8, 11.2, 13.8)
    # The middle: entrance bay, attic with its pediment between two turrets, and the porch.
    box(16.5, 30.3, 33.0, 36.6, 0, 11.9)
    box(20.6, 26.2, 29.0, 36.8, 11.2, 14.7, 1.1, 'gabled')
    box(20.3, 21.7, 35.6, 37.0, 11.2, 16.0)
    box(25.1, 26.5, 35.6, 37.0, 11.2, 16.0)
    box(20.8, 26.0, 36.6, 37.8, 0, 7.5)
    # The dome: square, its sides curving in to a flat top with an iron cresting.
    for half, z0, z1 in ((4.3, 10.6, 13.6), (4.0, 13.6, 15.0), (3.5, 15.0, 16.3), (2.8, 16.3, 17.4), (1.9, 17.4, 18.2), (1.4, 18.2, 19.3)):
        box(23.6 - half, 23.6 + half, 26.3 - half, 26.3 + half, z0, z1)
    # The Bond Store: three storeys under one hipped slate roof, with the hoist on its courtyard side.
    box(4.8, 38.8, 9.4, 22.2, 0, 13.0, 3.6, 'hipped')
    box(19.4, 23.2, 7.6, 11.0, 0, 10.8, 0.9, 'hipped')
    # The Commissariat Store along Macquarie Street, the range behind it, and their lean-tos to the courtyard.
    box(5.0, 38.4, -30.0, -21.0, 0, 9.4, 2.9, 'hipped')
    box(5.0, 14.6, -30.0, 9.4, 0, 9.4, 2.9, 'hipped')
    box(14.6, 18.0, -17.2, 8.6, 0, 4.4, 1.2, 'skillion', 44.2)
    box(14.6, 37.4, -21.0, -17.2, 0, 4.4, 1.2, 'skillion', 134.2)
    # The courtyard wall and the Watergate in it, open under its arch.
    box(37.2, 38.0, -17.2, -10.6, 0, 5.6)
    box(37.2, 38.0, -2.4, 10.8, 0, 5.6)
    box(36.4, 38.3, -10.6, -8.3, 0, 6.3)
    box(36.4, 38.3, -4.7, -2.4, 0, 6.3)
    box(36.4, 38.3, -8.3, -4.7, 4.3, 6.3)
    # The link between the Commissariat range and the first museum.
    box(-3.4, 5.0, -22.0, -0.7, 0, 5.2)
    # The first museum: four tiled ranges behind a parapet, with a lower roof over the middle.
    box(-43.2, -33.8, -30.6, 0.6, 0, 12.4, 2.1, 'hipped')
    box(-13.6, -3.4, -30.6, 0.6, 0, 12.4, 2.1, 'hipped')
    box(-38.5, -8.5, -28.4, -19.4, 0, 12.4, 2.1, 'hipped')
    box(-33.8, -13.6, -19.4, 0.6, 0, 9.4)
    box(-31.8, -15.2, -17.0, -3.0, 9.4, 11.8, 2.4, 'hipped')
    box(-43.3, -42.3, -30.8, 0.6, 0, 10.8)
    box(-43.3, -32.7, -30.8, -29.9, 0, 10.8)
    box(-33.6, -12.8, -28.6, -27.7, 0, 10.8)
    box(-13.8, -3.4, -30.8, -29.9, 0, 10.8)
    box(-43.7, -42.3, -21.8, -15.4, 0, 11.6)       # the entrance bay on Argyle Street
    # The modern wing: a flat slab, set back where it meets the old one, with its plant room.
    box(-41.6, -24.5, 0.6, 7.0, 0, 10.4)
    box(-43.2, -17.5, 6.6, 37.2, 0, 12.7)
    box(-32.6, -25.0, 8.0, 16.0, 12.7, 15.2)
    # The Private Secretary's Cottage in the yard, with its chimney.
    box(-17.2, -5.6, 0.7, 13.0, 0, 6.6, 4.0, 'gabled')
    box(-10.4, -9.0, 8.0, 9.4, 3.0, 7.8)
    outline = [(-43.3, -30.8), (-32.7, -30.8), (-32.7, -28.6), (-13.8, -28.6), (-13.8, -30.8), (-3.4, -30.8), (-3.4, -22.0),
               (5.0, -22.0), (5.0, -30.0), (38.4, -30.0), (38.4, 10.8), (49.5, 10.8), (49.5, 36.6), (26.0, 36.6), (26.0, 37.8),
               (20.8, 37.8), (20.8, 36.6), (-2.6, 36.6), (-2.6, 21.4), (4.8, 21.4), (4.8, -0.7), (-5.4, -0.7), (-5.4, 12.6),
               (-17.5, 12.6), (-17.5, 37.2), (-43.3, 37.2)]
    # Its mark: the Custom House from the dock, the dome above the pedimented middle and the piers at the ends.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the dock, across Davey Street: the camera looks north-west.
    return {'o': [s.ring(outline)], 'p': p, 'v': 314, 'g': mark}
