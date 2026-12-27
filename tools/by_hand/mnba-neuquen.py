"""Museo Nacional de Bellas Artes Neuquen, Bartolome Mitre and Santa Cruz, in the Parque Central of Neuquen (Mario Roberto Alvarez, in
this building since 2005: Rio Negro). One low square ring of galleries round a sculpture court, closed to the street by a long
blank wall of light slabs carrying the letters MNBA; that wall runs on past the south-west corner as a free-standing screen,
and a second one leaves the north-west corner. East of it a glazed recess is the way in, then a darker block with a lighter
panel standing before it, and the separate box of the auditorium behind.

Sources: OpenStreetMap relations 15726147 and 15726148 (outlines, court, the free-standing walls); Esri aerial view (roofs); two
Flickr photographs of the south front, one square on and one from the south-east.

From the map: the plan and the 8 m of the walls, which the people in the front photograph bear out. Estimated: the recess,
the panel, the steps between the roofs east of the ring. The auditorium is mapped at 6 m; its shadow in the aerial view is
as long as the museum's, so it is drawn at 8 m.

Frame: h.site(90) at the point below: `along` runs east with the front, `out` runs south to Mitre street, in metres.
"""


def draw(h):
    s = h.site(90, -38.956589, -68.053733)
    part = h.part
    W, E, N, S = -15.3, 24.0, -23.8, 15.9
    p = [
        # the ring: roofs falling a little to the court, behind a parapet
        part(s.ring([(W, N), (E, N), (12.9, -12.4), (-3.7, -12.4)]), 0, 7.5),
        part(s.ring([(E, N), (E, S), (12.9, 4), (12.9, -12.4)]), 0, 7.5),
        part(s.ring([(E, S), (W, S), (-3.7, 4), (12.9, 4)]), 0, 7.5),
        part(s.ring([(W, S), (W, N), (-3.7, -12.4), (-3.7, 4)]), 0, 7.5),
        part(s.box(W, E, N, N + .5), 0, 8.0),
        part(s.box(E - .5, E, N, S), 0, 8.0),
        part(s.box(W, W + .5, N, S), 0, 8.0),
        # the long wall on the street, and its free-standing ends
        part(s.box(-30.1, 24.6, S - .4, S + .4), 0, 8.0),
        part(s.box(W - .25, W + .25, -37.9, N), 0, 8.0),
        # the entrance: glass under a deep lintel, set back
        part(s.box(E, 29.4, 6, 11.5), 0, 5.2),
        part(s.box(E, 29.4, 6, 14.2), 5.2, 8.2),
        # the block east of it, and the lighter panel before it
        part(s.box(29.4, 43.6, -2, 14.6), 0, 8.2),
        part(s.box(30.2, 43.0, 14.6, 15.3), 0, 6.9),
        part(s.box(E, 36.5, -12.6, 6), 0, 6.6),
        part(s.box(36.5, 46.2, -12.6, -4.3), 0, 7.2),
        part(s.box(E, 35, -21.5, -13), 0, 6.6),
        part(s.box(35, 49.5, -21.5, -12.6), 0, 7.4),
        part(s.box(43.6, 46.2, -4.3, 2.2), 0, 4.0),
        # the auditorium
        part(s.box(49.5, 69.8, -19.1, 2.1), 0, 8.0),
        part(s.box(46.2, 49.5, -12.6, 2.1), 0, 5.2),
    ]
    o = [s.ring([(W, N), (E, N), (E, -21.5), (69.8, -21.5), (69.8, 2.1), (46.2, 2.1), (43.6, S), (W, S)]),
         s.ring([(-3.7, -12.4), (12.9, -12.4), (12.9, 4), (-3.7, 4)])]
    # Its mark: the long blank wall, the glazed way in, the panel before the taller block.
    mark = ['...........',
            '.......####',
            '######.####',
            '######.#..#',
            '######.#..#',
            '######.#..#',
            '######.#..#',
            '###########']
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
