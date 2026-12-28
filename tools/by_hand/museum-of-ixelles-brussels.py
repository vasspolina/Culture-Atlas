"""Museum of Ixelles (Musée d'Ixelles / Museum van Elsene), rue Jean Van Volsem 71, Brussels.

Several buildings joined into one museum round a front court: the brick hall of the former municipal slaughterhouse,
under three parallel roofs; a tall white hall (a former banquet hall) that runs back from the street; lower annexes
on the west; and the new glass entrance hall along the court by B-architecten, the first stage of the rebuilding, which
is finished. The museum has been closed since 2018 and is due to open in March 2027. The house beside the hall, also
part of the museum now, is left out: no source seen says which of the row it is.

Sources: OpenStreetMap ways 238061555 (the hall, number 71), 238061557 (slaughterhouse) and 138182196 (annexes), outlines
used as they are; an aerial by MK Engineering that marks the museum's own buildings; the open DHMV II 1 m surface and
terrain models (flown 2013-2015, before the works) read in this frame; photographs of the old and new entrance from the
street (monument.heritage.brussels, patrimoineculturel.cfwb.be, L'Echo) and inside the new entrance hall (Metalocus).
The street falls about 3 m along the front and the ground more at the back: all heights are given from 0.3 m under the
front court. Measured: white hall ridge 14.2 m, eaves 10.6 m; slaughterhouse ridges 9.6, 9.0 and 8.2 m; annexes 5 to
8.4 m. Estimated from the photographs: the glass hall (it is not mapped yet and the aerials show only its building
site), 5 m wide and 6.6 m high, its canopy, and the white corner block above it, raised to the hall's parapet.

Frame: origin at 50.831611, 4.372301; `along` runs north-east with the street (bearing 43), `out` south-east, into the block.
"""


def draw(h):
    s = h.site(43, 50.831611, 4.372301)
    P, B, R = h.part, s.box, s.ring
    main = [(6.6, 2.6), (11.6, 2.6), (11.6, 2.1), (31.4, 2.1), (31.6, 13.4), (31.6, 55.9), (15.9, 53.8), (15.9, 52.9), (8.9, 52.9),
            (8.9, 48.8), (-19.1, 48.8), (-19.1, 46.5), (-26.6, 46.5), (-26.5, 41.9), (-24.3, 41.9), (-23.9, 22.1), (6.6, 22.0)]
    west = [(-39.1, 1.8), (-32.6, 1.8), (-32.6, 20.7), (-23.9, 20.7), (-23.9, 22.1), (-24.3, 41.9), (-35.4, 41.9), (-35.3, 26.4),
            (-39.2, 26.3)]
    parts = [
        # the white hall, its flat front on the street and its corner block over the entrance
        P(R([(15.9, 7), (31.5, 7), (31.6, 55.9), (15.9, 53.8)]), 0, 14.2, 3.6, 'gabled'),
        P(B(15.9, 31.4, 2.1, 7), 0, 10.9),
        P(B(11.6, 15.9, 2.1, 13), 0, 10.9),
        P(B(11.6, 15.9, 13, 22), 0, 6.6),
        # the glass entrance hall along the court, and its canopy
        P(B(6.6, 11.6, 2.6, 22), 0, 6.6),
        P(B(4.0, 6.6, 7, 17), 3.2, 3.7),
        # the slaughterhouse: three parallel roofs, and the block at its south-east corner
        P(B(-23.9, 15.9, 22, 31.6), 0, 9.6, 2.4, 'gabled'),
        P(B(-24.2, 15.9, 31.6, 42), 0, 9.0, 2.2, 'gabled'),
        P(R([(-19.1, 42), (15.9, 42), (15.9, 48.8), (-19.1, 48.8)]), 0, 8.2, 1.6, 'gabled'),
        P(B(-26.6, -19.1, 41.9, 46.5), 0, 7),
        P(B(8.9, 15.9, 44, 52.9), 0, 8.4),
        # the west annexes
        P(B(-39.2, -32.6, 1.8, 20.7), 0, 7.7),
        P(B(-39.2, -23.9, 20.7, 26.3), 0, 8.4),
        P(B(-35.4, -24.0, 26.3, 41.9), 0, 5.1),
    ]
    g = ['.......####',
         '.....######',
         '.....######',
         '.....######',
         '###########',
         '#.#.#.#.###',
         '#.#.#.#.###',
         '#######.###',
         '#.#.#.#.###',
         '#.#.#.#.###',
         '###########']
    return {'o': [R(main), R(west)], 'p': parts, 'v': 100, 'g': g}
