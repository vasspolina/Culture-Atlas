"""E. Fay and Gus Jones House, 1330 North Hillcrest Avenue, Fayetteville, Arkansas (E. Fay Jones, completed May 1956;
the architect's own house, given to the University of Arkansas in 2015).

Two storeys on a lot that falls to the east. The house turns its back to the street on the uphill (west) side and opens
to a wooded view on the east. The lower level is fieldstone, and the upper level is redwood board and batten under a broad,
low gabled roof whose ridge runs north to south. A diamond window sits in each gable. The car shelter is the north end of
the lower level, a balcony carried on fieldstone piers over the cars, and a balcony with a solid board parapet wraps the
east and north sides. A broad fieldstone chimney rises through the middle of the ridge. A tall stone retaining wall
stands against the south end.

Sources: the National Register nomination (Arkansas Historic Preservation Program, WA0830), which gives the orientation,
the car shelter on the north, the wrapping balcony, the ridge chimney, the south retaining wall and the lot (70 ft north
to south on Hillcrest, 152 ft deep). Photograph seen: Timothy Hursley's view of the east front from the downhill garden
(iconichouses.org). It shows the stone lower storey with glass, the board parapet and clerestory band above, the gable
at the north end, and stone piers under the car shelter. The Esri World Imagery aerial shows only one patch of brown roof
under tall trees, between the mapped houses 1314 and 1336. OpenStreetMap maps no building here. Published: room sizes
only (living room 11 x 17 ft, dining room 8 x 14 ft). Estimated: every plan size and height. The house plus car shelter
is kept inside the 21 m lot width, at about 2.8 m a storey, with the ridge at about 7.6 m and the chimney top at about 8.6 m.
Position: from the roof patch on the aerial, with the house extending east from it under the trees. The exact outline is
hidden by canopy.

Frame: h.site(0) at 36.08006, -94.15305: `along` runs north along the east front, `out` runs east (downhill), in metres.
"""

LAT, LON = 36.08006, -94.15305


def draw(h):
    s = h.site(0, LAT, LON)
    part = h.part
    p = []
    # Lower storey, fieldstone, from the south retaining wall to the car shelter.
    p.append(part(s.box(-9, 3.5, -4.5, 4.5), 0, 2.8))
    # Fieldstone piers carrying the balcony over the car shelter (north end).
    for a0, a1, o0, o1 in ((8.6, 10, 3.6, 5.2), (8.6, 10, -4.5, -3.0), (3.5, 5.0, 3.6, 4.5)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 2.8))
    # Upper storey, board and batten, reaching over the car shelter.
    p.append(part(s.box(-9, 7, -4.5, 4.5), 2.8, 5.6))
    # Balcony wrapping the east and north sides: a deck with a solid board parapet.
    p.append(part(s.box(-7, 10, 4.5, 6), 2.8, 3.9))
    p.append(part(s.box(7, 10, -4.5, 4.5), 2.8, 3.9))
    # Broad low gabled roof, ridge north to south, deep eaves.
    p.append(part(s.box(-10, 8.5, -5.8, 6.2), 5.6, 7.6, 2.0, 'gabled'))
    # Fieldstone chimney through the middle of the ridge.
    p.append(part(s.box(-1.5, 1.5, -1.2, 1.2), 0, 8.6))
    # Tall stone retaining wall against the south end.
    p.append(part(s.box(-10, -9, -6, 3), 0, 3.0))
    o = [s.box(-10, 10, -6, 6)]
    g = [
        "...........",
        "...........",
        "....#......",
        "..#######..",
        ".#########.",
        "..#.#.#.#..",
        ".#########.",
        ".#########.",
        ".##.#...##.",
        ".##.#...##.",
        "...........",
    ]
    return {'o': o, 'p': p, 'v': 270, 'g': g}
