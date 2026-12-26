"""The Palace Museum, Beijing: the Forbidden City (built 1406 to 1420, the halls rebuilt since; a museum since 1925).
Drawn are the city wall with its four corner towers and four gates, and the main axis from the Meridian Gate (south) to
the Gate of Divine Prowess (north): the Gate of Supreme Harmony, the three great halls on their three-stepped marble
terrace, the towers and galleries round their courts, the Gate of Heavenly Purity, the three back palaces with their
galleries, and the hall and two pavilions of the Imperial Garden. The several hundred other buildings either side of the
axis (the Six Eastern and Western Palaces, the Palace of Tranquil Longevity, the halls of Martial Valour and Literary
Glory), the moat, the marble rails and most stairs are left out.

Sources: OpenStreetMap, which maps the axis part by part (plans of every hall, eave, terrace and gallery, taken over
here, simplified to rectangles; ways 638449354 for the Hall of Supreme Harmony, 638156914 for the Meridian Gate and
their neighbours); Esri aerial picture; Wikimedia Commons photographs "Beijing (50540559551).jpg" (the whole axis from
the hill to the north), "China (Beijing, Forbidden City) View of Meridan gate from courtyard.jpg", "... Outer court and
the Hall of Supreme Harmony1.jpg", "2010 CHINE (4565571989).jpg" (corner tower) and "View over southern Forbidden City
form east.jpg" (the three great halls from the side).

Heights: the mapped ones are up to 7 m too high for the great halls and gates, and are replaced. Found published:
Supreme Harmony 26.92 m, 35.05 m with its terrace (so the terrace 8.13 m), Central Harmony 27 m, Preserving Harmony 29
to 29.5 m. Taken from the figures usually given, not found again in a source for this drawing: Meridian Gate 37.95 m
(one source has its ridge at 35.6 m) on a 12 m base, Gate of Supreme Harmony 23.8 m, Gate of Divine Prowess 31 m, city
wall 10 m (also mapped), corner towers 27.5 m, the pavilions east and west of the great court 25 m. Estimated: eaves
between those tops, in the mapped proportions; the side gates and galleries at about 0.85 of the mapped height; the back
palaces as mapped. A roof in two tiers is drawn as a lower hipped roof with the walls of the upper storey rising
through it.

`along` is east and `out` south, turned with the axis (bearing 87.9 and 177.9), from the pin, which lies between the
Hall of Supreme Harmony and the Gate of Supreme Harmony's court.
"""


def draw(h):
    s = h.site(87.9)
    part, box = h.part, s.box
    p = []

    def b(a0, a1, o0, o1, base, top, roof=0, shape='', fall=None):
        p.append([[box(a0, a1, o0, o1)], base, round(top, 2), round(roof, 2), shape, fall, 0])

    def hall(a0, a1, o0, o1, base, eave, top, shape='hipped', wall=2.0, step=None, great=False):
        """Walls standing in under the eaves, and the roof; step: (inset, eave, top) of a lower roof round the walls."""
        i = 0
        if step:
            i, e, t = step
            b(a0 - i, a1 + i, o0 - i, o1 + i, e, t, t - e, 'hipped')
            if great:                                           # the ground floor's walls stand further out
                b(a0 - i + wall, a1 + i - wall, o0 - i + wall, o1 + i - wall, base, e + 0.4)
            w = wall * 0.6
            b(a0 + w, a1 - w, o0 + w, o1 - w, e + 0.4 if great else base, eave + 0.4)
        else:
            b(a0 + wall, a1 - wall, o0 + wall, o1 - wall, base, eave + 0.4)
        b(a0, a1, o0, o1, eave, top, top - eave, shape)

    # The city wall, 10 m high, with a square bastion at each corner.
    wall = lambda pts: p.append(part(s.ring(pts), 0, 10))
    wall([(26, -611), (347.6, -614.1), (347.6, -607), (26, -604.5)])
    wall([(-26, -611), (-345.2, -606.4), (-345.2, -599.6), (-26, -604)])
    wall([(370, -586), (376.4, -586), (377.2, 323), (370.6, 323)])
    wall([(-373.7, -577), (-367.3, -577), (-368.2, 331), (-374.4, 331)])
    wall([(62.6, 353.4), (350, 350.6), (350, 344.8), (62.6, 348.4)])
    wall([(-62.2, 354.7), (-346.2, 358.7), (-346.2, 352.4), (-62.2, 349.6)])
    for c, o in ((364.3, -603.8), (-362.4, -594.8), (363.8, 339.4), (-362.8, 348.2)):
        b(c - 13.8, c + 13.8, o - 13.8, o + 13.8, 0, 10)
        hall(c - 4.4, c + 4.4, o - 4.4, o + 4.4, 10, 22.2, 27.5, 'pyramidal', 1.0, (3.6, 14.8, 19.4))
        for x, y in ((8.2, 3.4), (3.4, 8.2)):                      # the gabled arms of the second roof
            b(c - x, c + x, o - y, o + y, 17.2, 21.0, 2.6, 'gabled')

    # The Meridian Gate: a base like a U, the great gate hall, four square pavilions, galleries along the arms.
    b(-62.2, 62.9, 329, 356, 0, 12)
    b(-62.7, -41.5, 356, 436, 0, 12)
    b(38.6, 62.4, 356, 437, 0, 12)
    hall(-29.5, 29.5, 331.6, 353.6, 12, 27.4, 37.95, 'hipped', 2.0, (2.8, 20.6, 27.0), True)
    for c, o in ((-50.4, 340.6), (51.4, 341.6), (-52.2, 425.6), (50.2, 426.2)):
        hall(c - 8.8, c + 8.8, o - 8.8, o + 8.8, 12, 25.0, 32.5, 'pyramidal', 2.0, (2.8, 18.6, 23.4))
    b(-57.5, -46.5, 353, 415, 12, 21, 4.6, 'gabled')
    b(44.5, 55.5, 353, 416, 12, 21, 4.6, 'gabled')
    b(-41, -30, 334.5, 348, 12, 18, 2.8, 'gabled')
    b(30, 42, 334.5, 348, 12, 18, 2.8, 'gabled')

    # The court before the Gate of Supreme Harmony, with its long low galleries and two side gates.
    for a in (108.0, -109.0):
        b(a - 5.5, a + 5.5, 188, 343, 0, 9.5, 3, 'gabled')
        b(a - 5.9, a + 5.9, 250, 278, 0, 13, 4.6, 'gabled')
    b(-29, 27, 163, 193, 0, 3.4)
    hall(-24.5, 20.5, 168.5, 186.5, 3.4, 15.8, 23.8, 'hipped', 2.0, (3.4, 11.0, 15.4))
    for a in (62.0, -64.5):                                     # the gates either side of it
        b(a - 12.4, a + 12.4, 168.6, 185.4, 0, 17.5, 6.5, 'hipped')
    for a0, a1 in ((27, 100), (-101, -29)):
        b(a0, a1, 173.5, 182, 0, 11.5, 4, 'gabled')

    # The great court: corner towers, side galleries, the two storeyed pavilions east and west.
    for a, o in ((108, 177.2), (-107.5, 177.8), (107.3, -161), (-109.4, -160.4)):
        hall(a - 6.2, a + 6.2, o - 6.2, o + 6.2, 0, 16.6, 21.4, 'hipped', 1.6, (2.2, 10.6, 13.6))
    for a in (109.0, -109.5):
        hall(a - 7.8, a + 7.8, 52, 95, 0, 17.2, 25, 'hipped', 1.6, (2.4, 9.6, 12.6))
        b(a - 5.5, a + 5.5, 105, 163, 0, 12, 4, 'gabled')
        b(a - 5.5, a + 5.5, 2, 29, 0, 12.4, 4.4, 'gabled')
        b(a - 7.0, a + 7.0, -149, 0, 0, 12.6, 5, 'gabled')

    # The three-stepped terrace, narrow in the middle, and its long stairs.
    p.append(part(s.ring([(-68.6, 2.6), (-45, 2.8), (-45.4, 37.8), (43, 38.4), (43, 2), (64.6, 2), (65.2, -81), (34.2, -81.4),
              (34.4, -110.7), (64, -110.5), (64.6, -191), (-67.6, -192.4), (-68.6, -110.4), (-37.6, -110.2),
              (-38.4, -81), (-67.4, -81.4)]), 0, 2.71))
    p.append(part(s.ring([(-59.6, -3), (-38.8, -2.8), (-38.8, 28.4), (37.8, 29.2), (38, -3.5), (58.2, -3.3), (58.8, -75),
             (26.5, -75.2), (26.8, -115.7), (57.4, -115.5), (58.1, -184), (-58.9, -185.3), (-59.6, -116), (-28.9, -115.7),
             (-29.3, -75), (-58.9, -75.3)]), 2.71, 5.42))
    p.append(part(s.ring([(-53.8, -10.2), (-33, -10), (-33.2, 21.1), (32.2, 21.9), (32.5, -9), (53.2, -8.9), (53.8, -69.6),
             (21, -70), (21.4, -120.6), (52.6, -120.4), (53.3, -178.5), (-53.6, -179.9), (-54.6, -121), (-22.8, -120.7),
             (-23.2, -69.9), (-53, -70.2)]), 5.42, 8.13))
    p.append([[box(-15.8, 10.8, 21.5, 52)], 0, 8.13, 8.13, 'skillion', 177.9, 0])
    p.append([[box(-15.6, 10.6, -209, -179.6)], 0, 8.13, 8.13, 'skillion', 357.9, 0])
    # The Hall of Supreme Harmony, with the red walls that close the court either side of it.
    hall(-30, 29.6, -55, -21, 8.13, 23.6, 35.05, 'hipped', 2.4, (3.8, 17.6, 23.2), True)
    b(33, 53, -27.6, -25.0, 8.13, 13.6)
    b(-53, -33, -27.6, -25.0, 8.13, 13.6)
    # The Hall of Central Harmony: square, one pointed roof with a gilded ball.
    hall(-13, 13.2, -115.7, -89.3, 8.13, 17.2, 26, 'pyramidal', 3.0)
    p.append(part(s.circle(0.1, -102.5, 0.9, 10), 25.4, 27))
    # The Hall of Preserving Harmony: two roofs, the upper one with gables.
    hall(-22.4, 23.2, -171, -151, 8.13, 21.4, 26.4, 'hipped', 2.0, (3.8, 16.6, 21.2), True)
    b(-18, 19, -166.5, -155.5, 23.0, 29.5, 5.6, 'gabled', 177.9)
    b(27, 53, -162, -159.2, 8.13, 13.6)
    b(-54, -26, -161, -158.2, 8.13, 13.6)
    # The gates and galleries in line with the two outer halls.
    for a, o in ((76.4, -25.2), (-80, -26), (75.8, -161.4), (-79.4, -161)):
        b(a - 12.4, a + 12.4, o - 8.4, o + 8.4, 0, 17.8, 6.2, 'hipped')
        side = 1 if a > 0 else -1
        b(*sorted((a + side * 12, side * 100.5)), o - 3.6, o + 3.6, 0, 8, 2.6, 'gabled')

    # The back court: the Gate of Heavenly Purity, the three back palaces on one terrace, galleries round them.
    b(-20, 17, -265, -245, 0, 1.4)
    hall(-16, 14.5, -264, -246.5, 1.4, 9.6, 15.4)
    b(-49, 47, -260.5, -250, 0, 9, 3.4, 'gabled')
    for a in (53.0, -54.6):
        b(a - 5.4, a + 5.4, -466, -250, 0, 10, 4, 'gabled')
        for o in (-288, -393):                                  # a gate through it in the middle of each court
            b(a - 6, a + 6, o - 8, o + 8, 0, 14.4, 4, 'gabled')
    b(-49, 47.6, -468, -458.5, 0, 10, 4, 'gabled')
    b(-11, 8, -468.2, -457, 0, 14.6, 4.4, 'gabled')
    p.append(part(s.ring([(-25, -320.5), (21.5, -320), (21.8, -349), (43.8, -349.6), (44.3, -376), (15.3, -377), (15.3, -410.5),
             (44.3, -419), (44.7, -438), (-45.8, -438.8), (-46, -419), (-18.2, -411.2), (-18.6, -376), (-46, -375.8), (-46, -350),
             (-24.8, -349.4)]), 0, 2.8))
    hall(-24, 21.6, -366.5, -344.5, 2.8, 15, 23.4, 'hipped', 1.8, (2.6, 10.6, 14.6))
    hall(-12.8, 8.8, -403.6, -382.4, 2.8, 11.8, 21, 'pyramidal', 2.6)
    hall(-22.6, 21.2, -434, -417, 2.8, 13, 21.4, 'hipped', 1.6, (2.8, 8.8, 12.6))
    for a0, a1, o0, o1 in ((-43, -30, -370.5, -363.5), (28, 41, -369.8, -363), (-43, -29, -436.5, -429.5), (28, 41, -434.6, -427.8)):
        b(a0, a1, o0, o1, 2.8, 12.6, 3.2, 'gabled')
    # The Imperial Garden: the Hall of Imperial Peace and the two round-roofed pavilions.
    b(-11, 10, -538.5, -526.5, 0, 10.6, 3.6, 'hipped')
    for a, o in ((51.8, -511.3), (-55, -510.3)):
        p.append(part(s.circle(a, o, 5.4, 16), 0, 11.4, 4.4, 'cone'))

    # The Gate of Divine Prowess on the north wall; the east and west gates.
    b(-26, 26, -611, -585, 0, 10)
    hall(-21, 21, -608, -588, 10, 23, 31, 'hipped', 2.0, (2.4, 17.2, 22.6))
    for a, o in ((365.4, 220), (-361.4, 223.6)):
        b(a - 13.4, a + 13.4, o - 25, o + 25, 0, 10)
        hall(a - 9.4, a + 9.4, o - 21.6, o + 21.6, 10, 21.6, 28, 'hipped', 1.8, (1.8, 15.8, 20.6))

    return {
        'o': [s.ring([(-374, -606.5), (376.4, -614), (377, 350.6), (62.6, 353.4), (62.4, 437), (38.6, 437), (38.6, 356),
                      (-41.5, 356), (-41.5, 436), (-62.7, 436), (-62.2, 354.7), (-374.5, 358.6)])],
        'p': p,
        'v': 358,   # looking north along the axis from the Meridian Gate
        'g': [
            '..#.....#..',
            '..#######..',
            '.#########.',
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '..#.#.#.#..',
            '..#######..',
            '.#########.',
            '###########',
        ],
    }
