"""MOCA Grand Avenue, 250 South Grand Avenue, Los Angeles (Arata Isozaki, 1983-1986; red Indian sandstone).

From photographs on Wikimedia Commons taken across Grand Avenue ("MOCA LA (2026).jpg", head-on; "The Museum of
Contemporary Art from Grand Ave (July 2023).jpg", from the north-west; "MOCA LA 04.jpg", from the south-west;
"MOCA downtown buildings and Mark Thompson's Airplane Parts.JPG", the big pyramid from the plaza) and OpenStreetMap's
outline of the museum (way 206463626), which is right and is kept. The main galleries are below the plaza; above
Grand Avenue stand a sandstone block, about 27 m long, parallel to the avenue, with a low green barrel vault (the
library) running its length and a gate under its south end on two pillars, leading to the stair down to the court;
north of it a low wing and south of the court a taller gallery block, both carrying glass pyramid skylights (eleven
in all, published; six are drawn, the ones the photographs show). No heights are published: all are estimated from
the photographs against people and cars and are measured from Grand Avenue's level (block 13 m, vault crown 15.5 m,
gate 7 m high, north wing 4.5 m, south block 7 m, the big pyramid to 14 m). OpenStreetMap's 27.8 m counts from the
court below.
`along` runs up Grand Avenue to the north-east (bearing 37); `out` runs away from the avenue, to the south-east; the
frontage is at out = 7.5, the lot from along = -38 to 64.5.
"""


def draw(h):
    s = h.site(37, 34.053333, -118.250833)
    part, box = h.part, s.box
    p = []
    # The vault block: solid north of the gate, carried over the gate on its south half, the pillars at its south end.
    p.append(part(box(31, 44, 7.5, 22.5), 0, 13.0))
    p.append(part(box(17, 31, 7.5, 22.5), 7.0, 13.0))
    p.append(part(box(17, 19.5, 7.5, 10.5), 0, 7.0))
    p.append(part(box(17, 19.5, 19.5, 22.5), 0, 7.0))
    p.append(part(box(28.5, 31, 7.5, 10.5), 0, 7.0))
    # The barrel vault along the top, and the small green cube behind it.
    p.append(part(box(17, 44, 7.8, 22.2), 13.0, 15.5, 2.5, 'round'))
    p.append(part(box(37, 43, 24, 30), 0, 17.0))
    # The low north wing, round the back of the block too, with three pyramids along the avenue.
    p.append(part(box(44, 64.4, 7.5, 43.4), 0, 4.5))
    p.append(part(box(27.8, 44, 26.1, 43.3), 0, 4.5))
    for a in (49, 55, 61):
        p.append(part(box(a - 2.5, a + 2.5, 13, 18), 4.5, 8.0, 3.5, 'pyramidal'))
    # The canopy over the stair down to the court.
    p.append(part(box(-2.5, 17.3, 12.8, 24.2), 3.6, 4.2))
    # The south gallery block and its pyramids: the big pair and a small one at its north end.
    p.append(part(box(-38.2, -2.5, 7.0, 43.1), 0, 7.0))
    p.append(part(box(-20, -8, 19, 31), 7.0, 14.0, 7.0, 'pyramidal'))
    p.append(part(box(-31, -22, 25, 34), 7.0, 12.5, 5.5, 'pyramidal'))
    p.append(part(box(-8.5, -3.5, 31, 36), 7.0, 10.5, 3.5, 'pyramidal'))
    # The ground, as OpenStreetMap outlines it.
    o = s.ring([(-38.2, 7.0), (-2.3, 7.1), (-2.3, 12.8), (17.0, 12.8), (17.0, 7.3), (64.5, 7.5), (64.4, 43.4),
                (27.8, 43.3), (27.8, 26.1), (32.8, 26.1), (32.8, 16.8), (17.3, 16.7), (17.3, 24.2), (-2.5, 24.2),
                (-2.6, 43.2), (-38.3, 43.1)])
    # Its mark: the vaulted block with the gate under its end, a pyramid beside it on the low wall.
    mark = ['...#######.',
            '..#########',
            '..#########',
            '#.######..#',
            '###.####..#',
            '###########']
    # Seen from across Grand Avenue: the camera looks south-east at the front.
    return {'o': [o], 'p': p, 'v': 127, 'g': mark}
