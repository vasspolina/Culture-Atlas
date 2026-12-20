"""Fallingwater, Mill Run, Pennsylvania (Frank Lloyd Wright; main house 1936-37, guest wing 1939).

Sources: OpenStreetMap's outlines of the main house (way 354728127), the guest wing (354728128) and the curved
walkway between them (354728129), which match the Esri aerial and are drawn on one square grid turned 43 degrees; the
second-floor plan on Wikimedia Commons ("Fallingwaterfloorplan.jpg"), fitted to that outline; and two photographs, the
south front from across Bear Run ("Falling water - panoramio (1).jpg") and the living-room cantilever from the drive
bridge ("Fallingwater - DSC05598.JPG"). Published: three storeys, a living room of about 48 by 38.5 ft, the second-floor
terrace reaching further out than the living room, cantilevers carried from the stone core. Estimated from the
photographs (people for scale): the levels, with the stream under the house at 0, the living-room floor at 3.0 m, the
second floor at 6.2 m, the third at 9.2 m, the roofs at 9.0 and 12.0 m, and the chimney's top at 15.5 m. The ground
rises to the north; on the flat map every part stands on 0, so the guest wing, which is up the hill, is drawn at its
own one-storey height from 0.

`along` runs northeast with Bear Run and the house's long side (bearing 43); `out` runs southeast, toward the stream
and the falls. The pin is the frame's origin and sits inside the house.
"""


def draw(h):
    s = h.site(43)
    part = h.part
    box = s.box
    p = []
    # The stone base on the rock at the back, and the four bolsters that carry the living room over the stream.
    p.append(part(box(-8.5, 8.3, -7.0, -1.0), 0, 3.0))
    for a in (-6.8, -2.8, 1.2, 4.8):
        p.append(part(box(a, a + 1.0, -1.0, 3.5), 0, 2.3))
    # First floor: the living room and kitchen behind glass, and its terraces as solid bands (slab and parapet).
    p.append(part(box(-8.4, 8.3, -6.5, 6.5), 2.3, 6.0))
    p.append(part(box(-11.7, -8.4, 2.5, 10.0), 2.3, 4.1))       # west terrace, low over the trees
    p.append(part(box(-8.4, 4.5, 6.5, 8.2), 2.3, 4.1))          # the living room's own edge over the stream
    p.append(part(box(4.5, 8.0, 1.0, 10.0), 2.3, 4.1))          # east terrace
    p.append(part(box(0.8, 3.0, 8.2, 10.2), 0.4, 2.3))          # the hanging stair down to the water
    # Second floor: bedrooms and stair landing, the thin overhanging roof slab, and the three terraces.
    p.append(part(box(-11.2, 4.5, -7.1, 3.1), 6.0, 8.6))
    p.append(part(box(4.5, 8.3, -5.7, -0.9), 6.0, 8.6))
    p.append(part(box(-11.8, 5.0, -7.6, 3.7), 8.6, 9.0))
    p.append(part(box(-7.2, 0.4, 1.5, 12.2), 5.5, 7.3))         # master bedroom terrace, the furthest out
    p.append(part(box(-20.3, -11.2, -8.5, -3.0), 5.5, 7.3))     # west terrace off the dressing room
    p.append(part(box(4.7, 13.9, -2.2, 3.4), 5.5, 7.3))         # east terrace off the guest room
    # Third floor: the study and gallery at the back, its terrace over the master bedroom, its roof slab.
    p.append(part(box(-11.2, 1.6, -7.1, -1.0), 9.0, 11.6))
    p.append(part(box(-7.0, -1.8, -1.0, 2.6), 8.6, 10.1))
    p.append(part(box(-11.8, 2.2, -7.6, -0.4), 11.6, 12.0))
    # The stone: the chimney core rising above everything, and the piers at the west and east ends.
    p.append(part(box(-8.4, -5.6, -2.6, 1.0), 0, 15.5))
    p.append(part(box(-11.6, -10.6, -7.6, -1.4), 0, 12.6))
    p.append(part(box(4.2, 5.0, -2.6, 3.4), 0, 10.6))
    # The guest wing up the hill: an L of guest rooms and carport, one storey, with its chimney.
    guest = [(15.2, -26.2), (15.2, -33.5), (-4.4, -33.6), (-4.3, -41.9), (-13.7, -41.9), (-13.8, -29.1), (-6.2, -29.1),
             (-6.2, -26.3)]
    p.append(part(box(-6.2, 15.2, -33.5, -26.2), 0, 3.4))
    p.append(part(box(-13.7, -4.4, -41.9, -29.1), 0, 3.6))
    p.append(part(box(-7.4, -5.2, -33.0, -30.0), 0, 5.4))
    # The stepped concrete canopy over the curved walkway down to the house, as OpenStreetMap outlines it.
    walk = [(-6.2, -29.1), (-9.0, -27.1), (-10.6, -24.6), (-11.2, -22.0), (-10.6, -18.6), (-9.4, -15.9), (-7.2, -13.6),
            (-4.5, -12.5), (-2.8, -12.4), (-3.4, -9.0), (-0.6, -9.0), (-0.7, -7.3), (1.5, -8.8), (3.3, -10.1),
            (3.9, -11.4), (3.5, -13.3), (2.8, -14.3), (0.9, -14.9), (-3.1, -15.0), (-5.3, -15.5), (-7.5, -17.4),
            (-8.8, -20.0), (-8.9, -22.9), (-8.1, -24.8), (-6.2, -26.3)]
    p.append(part(s.ring(walk), 2.8, 3.2))
    main = [(-11.6, 4.8), (-11.7, 11.6), (7.2, 11.6), (7.3, 3.0), (13.8, 3.0), (13.9, -2.2), (3.0, -2.5), (3.2, -7.2),
            (-0.7, -7.3), (-0.6, -9.0), (-3.4, -9.0), (-3.4, -7.6), (-20.9, -8.1), (-21.1, -3.4), (-12.0, -3.2),
            (-12.0, -1.6), (-10.7, -1.6), (-10.8, 2.5), (-8.8, 2.6), (-8.9, 4.9)]
    # Its mark: the downstream view, terraces stacked across the tall stone chimney.
    mark = ['.....##....',
            '.....##....',
            '.#...##....',
            '.#########.',
            '.#...##....',
            '#######....',
            '.#...######',
            '.#.....#...',
            '#######....',
            '...#.......']
    # Seen from downstream, below the falls to the south-southwest, as in the famous photographs.
    return {'o': [s.ring(main), s.ring(guest), s.ring(walk)], 'p': p, 'v': 20, 'g': mark}
