"""Cleveland Museum of Art, 11150 East Boulevard, Wade Park (Hubbell & Benes, 1916; north wing Marcel Breuer, 1971;
east, west and north wings and the Ames Family Atrium Rafael Vinoly, 2009 to 2013).

OpenStreetMap outlines the whole complex as one flat block 8 m high, and its outline runs out over a lawn wedge south of
the Breuer building where there is no building. Here the mapped outline is kept on its north, east and south sides and
redrawn on the west from Esri World Imagery; the parts are placed from that imagery and from photographs on Wikimedia
Commons: the south facade from the plaza ("Cleveland Museum of Art - south facade.jpg"), a drone view from over the
Fine Arts Garden ("Cleveland Museum of Art aerial.jpg"), a Vinoly wing from East Boulevard ("... new wing side view")
and the Breuer entrance ("Cleveland Museum of Art Breuer Entrance.jpg").

Published: the atrium is 104 by 298 ft (32 by 91 m) under a curved glass roof 55 to 66 ft (17 to 20 m) above its floor
(the museum; Architectural Record gives 61 ft). Estimated from the photographs, taking the portico's 17 m width from the
plan as the scale: the 1916 marble building stands about 15 m to its cornice above the plaza, with a low hipped glass
roof to 18.5 m and the portico's gable, which runs on north across the roof, to about 20 m; the Vinoly wings about 13 m,
their glass-box galleries at the south ends about 7 m; the four concrete stair towers at the atrium's north corners
about 23 m; the light-roofed gallery bar along the atrium's north side about 18 m; the Breuer block about 14 m, the
curved block west of it about 9 m, and Breuer's concrete entrance canopy at about 5 m. The site falls toward the lagoon;
the ground here is taken as level.

`along` runs east (bearing 82.5) with the 1916 south facade; `out` runs south, toward the Fine Arts Garden and the
lagoon. The 1916 building lies between along = -41 and 52, out = 33 to 67, its portico at out = 66 to 70.
"""


def draw(h):
    s = h.site(82.5)
    part = h.part
    p = []
    # The 1916 building: marble walls to the cornice under a low hipped glass roof.
    p.append(part(s.box(-41, 52, 33, 66), 0, 18.5, 3.5, 'hipped'))
    # Its end pavilions, a step forward of the facade.
    p.append(part(s.box(-41, -28, 54, 67), 0, 15.0))
    p.append(part(s.box(39, 52, 54, 67), 0, 15.0))
    # The portico, and its pediment's gable, which runs north across the roof.
    p.append(part(s.box(-3, 14, 66, 70), 0, 15.0))
    p.append(part(s.box(-3, 14, 38, 70), 15.0, 19.8, 4.8, 'gabled'))
    # The Ames Family Atrium behind it, under its curved glass roof.
    p.append(part(s.box(-43, 54, -3, 33), 0, 20.0, 3.0, 'round'))
    # The west wing, stepping out toward the ravine, and its glass-box gallery at the south end.
    p.append(part(s.ring([(-43, -17), (-43, 42), (-64, 42), (-64, 31), (-67, 31), (-67, 20), (-70, 20), (-70, 9),
                          (-74, 9), (-74, -2), (-79, -2), (-79, -17)]), 0, 13.0))
    p.append(part(s.box(-61, -43, 42, 54), 0, 7.0))
    # The east wing along East Boulevard, the same, its glass box at the south end.
    p.append(part(s.ring([(52, -20), (88, -20), (88, -7), (83, -7), (83, 5), (78, 5), (79, 17), (75, 17), (75, 29),
                          (72, 30), (72, 40), (52, 40)]), 0, 13.0))
    p.append(part(s.ring([(52, 40), (72, 40), (70, 53), (58, 52), (58, 49), (52, 49)]), 0, 7.0))
    # The north-east block and its low annex on the boulevard.
    p.append(part(s.ring([(40, -52), (45, -52), (45, -61), (50, -62), (49, -55), (91, -56), (91, -20), (40, -20)]), 0, 13.0))
    p.append(part(s.box(88, 100, -50, -27), 0, 9.0))
    # The light-roofed gallery bar along the atrium's north side, above the wings.
    p.append(part(s.box(-36, 40, -21, -3), 0, 18.0))
    # The north wing, west of the entrance court.
    p.append(part(s.box(-16, 27, -53, -21), 0, 13.0))
    # Breuer's block, and the curved block at its west end.
    p.append(part(s.ring([(-16, -21), (-16, -55), (-29, -55), (-29, -61), (-34, -61), (-34, -49), (-53, -49), (-54, -54),
                          (-78, -54), (-79, -17), (-36, -17), (-36, -21)]), 0, 14.0))
    curve = [(-121, -52), (-119, -48), (-118, -44), (-116, -41), (-114, -38), (-111, -36), (-107, -33), (-103, -31),
             (-99, -29), (-96, -28), (-92, -28), (-88, -27)]
    p.append(part(s.ring([(-78, -54), (-121, -54)] + curve + [(-78, -27)]), 0, 9.0))
    # Breuer's concrete canopy, reaching north over the drive.
    p.append(part(s.box(-16, -8, -83, -53), 4.6, 5.8))
    # The four concrete stair towers at the atrium's north corners.
    for a0 in (-59, -48, 41, 52):
        p.append(part(s.box(a0, a0 + 8, -13, -3), 0, 23.0))
    # The ground it covers: OpenStreetMap's outline, without the lawn wedge on the west.
    o = s.ring([(91, -56), (49, -55), (50, -62), (45, -61), (45, -52), (40, -52), (40, -23), (28, -23), (27, -52), (-8, -53),
                (-8, -49), (-16, -49), (-16, -55), (-29, -55), (-29, -61), (-34, -61), (-34, -49), (-53, -49), (-54, -54),
                (-121, -54)] + curve + [(-78, -27), (-79, -2), (-74, -2), (-74, 9), (-70, 9), (-70, 20), (-67, 20),
                (-67, 31), (-64, 31), (-64, 42), (-61, 42), (-61, 54), (-41, 54), (-41, 56), (-39, 56), (-39, 67),
                (-28, 67), (-28, 66), (-3, 66), (-3, 70), (14, 70), (14, 66), (39, 66), (39, 67), (50, 67), (50, 57),
                (52, 57), (52, 49), (58, 49), (58, 52), (70, 53), (72, 40), (72, 30), (75, 29), (75, 17), (79, 17),
                (78, 5), (83, 5), (83, -7), (88, -7), (88, -27), (100, -27), (100, -50), (91, -50)])
    # Its mark: the 1916 south front, the pedimented portico between long marble walls, over the steps.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '.#########.',
            '..#######..']
    # Seen from the Fine Arts Garden: the camera looks north-north-west at the south front.
    return {'o': [o], 'p': p, 'v': 352.5, 'g': mark}
