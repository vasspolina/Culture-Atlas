"""Independence Hall of Korea, Cheonan (Kim Ki-woong, opened 1987): the House of the Nation and the exhibition halls.

The great hall (Gyeore-ui Jip) stands across the end of the plaza: a stone podium with a wide stair, a row of eight stout
columns, and one huge tiled gable roof that curves in toward a white ridge with a block at each end. Seven low exhibition
halls, made of square pavilions with a skylight each, and a round theatre stand in a ring behind it.
Sources: OpenStreetMap's footprints (hall, exhibition halls 1 to 7, theatre), the Esri aerial, and photographs from the
plaza and past the tower (Wikimedia Commons, "Independence Hall of Korea 01.JPG", "Independence Hall of Korea(main hall).jpg",
"독립기념관 20181018.jpg", "Asl4.jpg"). Measured: every plan position. The hall's 45 m is the height usually given for it, not
found again in a source while drawing; the photograph past the 51 m tower gives about 43 m by proportion, and the eave at
17 to 18 m. Estimated: the podium (5 m), and all heights of the exhibition halls and the theatre (8 to 12 m), which no
photograph found shows from the ground.
The Tower of the Nation, a monument 530 m down the axis, and the plaza's tents are left out.
`along` runs north-east with the hall's front, `out` south-east toward the plaza, both from the pin, which is on the plaza.
"""


def draw(h):
    s = h.site(39, 36.783045, 127.224876)
    part = h.part
    p = []
    a0, a1, o0, o1 = -114.0, -2.9, -197.0, -118.5          # the hall's eaves
    am, om = (a0 + a1) / 2, (o0 + o1) / 2
    # Podium, the broad front stair in steps, and the splayed stone blocks at both ends.
    p.append(part(s.box(a0 + 2, a1 - 2, o0 + 3, o1 - 1), 0, 5.0))
    for k in range(4):
        p.append(part(s.box(am - 36, am + 36, o1 - 1 + 3.5 * k, o1 + 2.5 + 3.5 * k), 0, 4.0 - k))
    for x0, x1, y0, y1, z in ((a1 - 8, a1 + 5, o0 + 24, o1 - 6, 14.0), (a1 + 5, a1 + 13, o0 + 34, o1 + 4, 7.0),
                              (a0 - 5, a0 + 8, o0 + 24, o1 - 6, 14.0), (a0 - 13, a0 - 5, o0 + 34, o1 + 4, 7.0)):
        p.append(part(s.box(x0, x1, y0, y1), 0, z))
    # Eight columns in front, eight behind, and the closed bays at both ends of the open hall.
    for k in range(8):
        x = am - 45.5 + 13.0 * k
        for y in (o1 - 9, o0 + 9):
            p.append(part(s.circle(x, y, 1.5, 10), 5.0, 17.0))
    p.append(part(s.box(a0 + 9, a0 + 27, o0 + 14, o1 - 17), 5.0, 17.0))
    p.append(part(s.box(a1 - 27, a1 - 9, o0 + 14, o1 - 17), 5.0, 17.0))
    # The roof: a shallow gable at the eaves and a steeper one inside it, which together make its inward curve.
    p.append(part(s.box(a0, a1, o0, o1), 17.0, 36.0, 17.5, 'gabled'))
    p.append(part(s.box(a0 + 3, a1 - 3, om - 21, om + 21), 24.0, 42.0, 15.5, 'gabled'))
    p.append(part(s.box(a0 + 4, a1 - 4, om - 1.6, om + 1.6), 38.0, 43.0))
    p.append(part(s.box(a0 + 3, a0 + 12, om - 2.4, om + 2.4), 38.0, 45.0))
    p.append(part(s.box(a1 - 12, a1 - 3, om - 2.4, om + 2.4), 38.0, 45.0))
    # The exhibition halls, 1 to 7: the mapped outline, then a sloped roof and a skylight on each square pavilion.
    halls = [
        [(-188.8, -226.9), (-170.3, -226.9), (-170.3, -233.2), (-165.2, -233.2), (-165.2, -226.2), (-147, -226.2), (-147, -232.1), (-140.9, -232.1),
         (-141, -226.3), (-120.5, -226.2), (-120.5, -231.5), (-113.1, -231.5), (-113, -237.8), (-108.5, -237.8), (-108.4, -257.2), (-114.9, -257.2),
         (-114.9, -264.9), (-120.6, -265), (-120.5, -270.2), (-140.3, -270.3), (-140.3, -264.6), (-144.9, -264.7), (-144.8, -270.5), (-164.2, -270.6),
         (-164.3, -265.4), (-169.4, -265.4), (-169.3, -269.4), (-186.8, -269.4), (-186.8, -263.8), (-193.9, -263.8), (-193.9, -256.6), (-200.5, -256.6),
         (-200.5, -241), (-194.8, -241), (-194.9, -233.4), (-188.7, -233.3)],
        [(-164.2, -287.2), (-145.6, -287.1), (-145.6, -292.4), (-138.7, -292.4), (-138.6, -299.1), (-133.7, -299), (-133.6, -316.3), (-138, -316.4),
         (-138, -322.2), (-132, -322.1), (-132, -328.9), (-127, -328.9), (-126.9, -346.9), (-131.8, -346.9), (-131.8, -353.1), (-139.2, -353.1),
         (-139.2, -359.4), (-158.2, -358.8), (-158.2, -353.6), (-165, -353.6), (-165, -346.8), (-170.6, -346.9), (-170.7, -330.3), (-164.9, -330.2),
         (-165, -323.5), (-169.6, -323.6), (-169.6, -318.4), (-177.2, -318.4), (-177.3, -300.9), (-171.3, -300.9), (-171.3, -293.4), (-164.1, -293.4)],
        [(-116.1, -346.6), (-98.5, -346.3), (-98.3, -352.6), (-90.9, -352.5), (-90.7, -359.9), (-85.4, -359.8), (-85.2, -378.3), (-90.8, -378.4),
         (-90.7, -383.5), (-97, -383.6), (-96.9, -389.2), (-115, -389.6), (-115.1, -383.7), (-122, -383.8), (-122.1, -376.4), (-128.1, -376.5),
         (-128.4, -359.1), (-123.2, -359), (-123.3, -352.6), (-116, -352.5)],
        [(-67, -380), (-48, -379.7), (-47.9, -382.9), (-42.1, -382.8), (-41.9, -390.2), (-36.9, -390.1), (-36.7, -407), (-42.3, -407.1),
         (-42.1, -413.9), (-48.5, -414), (-48.4, -419.7), (-67.2, -419.9), (-67.3, -415), (-74.1, -415.1), (-74.2, -408.4), (-80.8, -408.5),
         (-81.1, -392), (-74.8, -391.9), (-74.9, -383.8), (-67, -383.7)],
        [(10.2, -340.3), (28.2, -340.2), (28.2, -345.8), (34.9, -345.8), (35, -354), (39.9, -354), (40, -371.1), (35.4, -371.1), (35.4, -378.3),
         (29.3, -378.3), (29.4, -383.6), (10.5, -383.7), (10.4, -377.6), (5.5, -377.7), (5.5, -383.9), (-0.6, -383.9), (-0.5, -389.2), (-19.1, -389.4),
         (-19.2, -384.5), (-24.7, -384.5), (-24.7, -378.2), (-31.5, -378.2), (-31.7, -361.6), (-26, -361.6), (-26.1, -353.8), (-20.7, -353.8),
         (-20.7, -345.6), (-0.3, -345.5), (-0.3, -353.3), (2.1, -353.3), (2, -347.1), (10.3, -347.1)],
        [(20.2, -250.7), (41, -250.2), (41.2, -256.8), (46.5, -256.7), (46.7, -264), (52.7, -263.8), (53.1, -281.5), (48.2, -281.6), (48.4, -286.6),
         (53.4, -286.5), (53.6, -293.5), (58.9, -293.4), (59.3, -310.8), (53.4, -310.9), (53.5, -317.5), (47.6, -317.7), (47.7, -324.2), (28.7, -324.7),
         (28.5, -318.8), (22.9, -318.9), (22.7, -311.6), (16.1, -311.8), (15.7, -294.4), (21, -294.3), (20.9, -288.6), (14.5, -288.8), (14.4, -282.6),
         (8.1, -282.7), (7.7, -265.6), (14.3, -265.4), (14.2, -257.9), (20.4, -257.8)],
        [(33.6, -203.6), (33.6, -189.3), (39.8, -189.3), (39.8, -182.1), (47.4, -182.1), (47.3, -176.7), (64, -176.7), (64, -170.9), (69.1, -170.9),
         (69.1, -161.9), (87.1, -161.8), (87.2, -171.1), (93.8, -171.1), (93.8, -175.7), (111.2, -175.6), (111.2, -180.2), (118.5, -180.2),
         (118.5, -187.5), (124.1, -187.5), (124.1, -203.7), (117.5, -203.7), (117.6, -210.5), (110.8, -210.5), (110.8, -215.6), (94.5, -215.7),
         (94.5, -210.3), (88.7, -210.3), (88.7, -203.5), (70.5, -203.6), (70.6, -210.1), (65.4, -210.2), (65.4, -215.7), (45.5, -215.7),
         (45.5, -210.4), (38.9, -210.4), (38.9, -203.6)]]
    for ring in halls:
        p.append(part(s.ring(ring), 0, 7.5))
    for x, y, r in ((-179, -248, 11.5), (-155, -248, 11.5), (-130, -248, 11.5), (-155.5, -309, 13), (-148.5, -338, 13), (-106.7, -368, 13.5),
                    (-59, -399.5, 13.5), (20, -362, 13), (-12.5, -367, 13), (37.5, -303.5, 13), (30.5, -267, 13), (54, -196, 13),
                    (79, -184.5, 11), (106, -195.5, 13)):
        p.append(part(s.box(x - r, x + r, y - r, y + r), 7.5, 11.0, 3.5, 'mansard'))
        p.append(part(s.box(x - 5, x + 5, y - 5, y + 5), 11.0, 12.0))
    # The round theatre, and the low links and the shop between the halls.
    p.append(part(s.circle(81, -240.5, 17, 28), 0, 8.0))
    p.append(part(s.circle(82, -239.5, 15, 28), 8.0, 12.0, 4.0, 'dome'))
    for b in ((-85.2, -31.5, -376, -368.2), (14.9, 41.4, -340.2, -325.5), (-159.6, -150.7, -287, -270.5), (-116.4, -103.8, -342.7, -311.5)):
        p.append(part(s.box(*b), 0, 4.0))
    # The hall from the plaza: the ridge with its end blocks, the spreading roof, columns, podium.
    mark = ['.##.....##.',
            '..#######..',
            '.#########.',
            '###########',
            '...........',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 309, 'g': mark}
