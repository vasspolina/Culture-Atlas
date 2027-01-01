"""The Jersey Opera House, Gloucester Street, St Helier: the theatre of 1900, rebuilt behind the same front by Jesse Boot after
the fire of 1921 and restored in 2000 and again in 2023-25; a tall stucco front with a great arched window and a pedimented
attic, a canopy over the doors.

Plan: OpenStreetMap's outline (way 802022765, named Jersey Opera House), 20.6 m of street front and 42 m deep, with the Esri
aerial for the hall and the stage house behind.
No height is published. Read from the photographs of the front (the restoration architects' and contractor's pages, press
photographs), against the people on the pavement, the three-storey house on its left and the five-storey glass building on its
right: the doors' storey about 4.5 m, the main cornice about 16 m, the end bays' small pediments about 17.5 m, the attic in the
middle about 19.5 m and its pediment about 21 m. Estimated from the aerial: the hall's roof (16.5 m), the stage house (19 m)
and the low part on the south-west side (9 m).
Left out: the urns and balustrades of the parapet, the lettering; the glazed balcony that stood on the canopy until the last
restoration (the photographs of 2025 show the canopy alone); the glass-fronted building on the right, mapped as a separate building.
`along` runs north-east (bearing 59.3) with the street front, `out` runs south-east, back into the plot; the front is at out -17.8.
"""


def draw(h):
    s = h.site(59.3)
    p = [
        h.part(s.box(-12.9, 7.7, -17.8, -11), 0, 16),                                   # the front
        h.part(s.box(-12.9, -9.4, -17.8, -15), 16, 17.5),                              # the end bays
        h.part(s.box(4.2, 7.7, -17.8, -15), 16, 17.5),
        h.part(s.box(-7.5, 2.3, -17.8, -14.5), 16, 19.5),                              # the attic
        [[s.box(-5.1, -0.1, -17.8, -14.5)], 19.5, 21, 1.5, 'gabled', None, 1],          # its pediment
        h.part(s.box(-9, 3.8, -20.3, -17.8), 4.2, 4.8),                                # the canopy over the doors
        [[s.box(-8, 7.6, -11, 6)], 0, 16.5, 3, 'hipped', None, 0],                      # the hall
        h.part(s.ring([(-8, 6), (8.5, 6), (10.4, 16.6), (-6.4, 24), (-12.5, 14.5)]), 0, 19),    # the stage house
        h.part(s.ring([(-16.5, 0.1), (-8, -1), (-8, 6), (-12.5, 14.5), (-15.2, 10.4), (-12.6, 8.5), (-15.9, 4.3)]), 0, 9),
    ]
    o = [(-12.9, -17.8), (7.7, -17.8), (7.5, 0.4), (10.4, 16.6), (-6.4, 24.0), (-15.2, 10.4), (-12.6, 8.5), (-15.9, 4.3),
         (-16.5, 0.1), (-7.9, -1.0), (-9.0, -10.7), (-12.4, -11.1)]
    # The attic and its pediment over the arched window, the canopy below.
    mark = ['....###....',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '##..###..##',
            '##.#...#.##',
            '##.#...#.##',
            '.#########.',
            '##.#.#.#.##',
            '##.#.#.#.##']
    return {'o': [s.ring(o)], 'p': p, 'v': 149, 'g': mark}
