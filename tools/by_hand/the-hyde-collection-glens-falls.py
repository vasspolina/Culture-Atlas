"""The Hyde Collection, 161 Warren Street, Glens Falls, New York: Hyde House, the founders' home, joined to Cunningham House by a
gallery and education wing by Edward Larrabee Barnes, 1989 (Wikipedia).

Three buildings in a row on one lawn: the flat-roofed stucco villa with its raised middle, the low blank concrete box of the wing,
stepping up once behind its entrance, and at the east end the smaller hipped house with a curved gable over the door.

Measured, from the USGS laser scan of 2020 (NY_HudsonRiverRegion_1_2020), in metres above the wing's entrance: villa 8.4 in the
middle, 7.1 at the front corners, 10.0 at the back on the east, roof lanterns 9.3; wing 4.1 and 5.0; links 3.7 and 2.8; Cunningham House
ridges 7.0 and 5.7, eaves 4.6; and every plan line except the back of its east part, which trees hide (taken from
OpenStreetMap). OpenStreetMap's outlines (ways 244907795, 244907796, 244907805) lie 2 to 3 m west of scan and aerial;
the drawing is set 1 m towards them. The lawn at the villa's door is 0.7 m higher than at the wing; behind, the ground falls 6 m.
Estimated from photographs: the curved gable's outline, the canopy's posts. Hoopes House, which stands apart to the west, is not drawn;
the balustrades on the villa are left out.

`along` runs east by north (bearing 81.5), `out` runs south, away from the street.
"""


def draw(h):
    s = h.site(81.5, 43.310281, -73.634457)
    part, box = h.part, s.box
    p = [
        # Hyde House.
        part(box(-6.6, 3.5, -4.3, 12.1), 0, 8.4),
        part(box(-13.6, -6.6, -4.9, 1), 0, 7.1),
        part(box(3.5, 10.6, -4.9, 1), 0, 7.1),
        part(box(-13.6, -6.6, 1, 11.9), 0, 8.4),
        part(box(3.5, 10.6, 1, 11.9), 0, 10),
        part(box(-3.5, .8, -1.8, 1.4), 8.4, 9.3),
        part(box(-3.8, .9, 4.2, 8.6), 8.4, 9.3),
        # The wing of 1989 with its recessed door, and the links to either side.
        part(box(19.4, 40.6, -2, 6.6), 0, 4.1),
        part(box(19.4, 26.4, -3.6, -2), 0, 4.1),
        part(box(33.6, 40.6, -3.6, -2), 0, 4.1),
        part(box(26.4, 33.6, -3.6, -2), 3, 4.1),
        part(box(19.4, 40.6, 6.6, 33.5), 0, 5),
        part(box(10.6, 19.4, .2, 3.6), 0, 3.7),
        part(s.ring([(40.6, -.2), (49.9, -.2), (49.9, 3.2), (45.4, 6.2), (40.6, 3.2)]), 0, 2.8),
        # The canopy over the path to the door.
        part(box(27.9, 32.5, -16.4, -3.6), 3.4, 4.2, .7, 'gabled'),
        # Cunningham House: the hipped main part with its curved gable, the lower east part.
        part(box(49.9, 62.4, -5.8, 4.4), 0, 7, 2.4, 'hipped'),
        part(box(54.6, 60.2, -5.9, -5.4), 0, 5.2),
        part(box(55.4, 59.4, -5.9, -5.4), 5.2, 5.9),
        part(box(56, 58.8, -5.9, -5.4), 5.9, 6.5),
        part(box(56.6, 58.2, -5.9, -5.4), 6.5, 6.8),
        part(box(62.4, 73.3, -5.2, 1.5), 0, 5.7, 1.3, 'hipped'),
    ]
    p += [part(box(a - .06, a + .06, o - .06, o + .06), 0, 3.4) for a in (28, 32.4) for o in (-16.3, -12.2, -8.1)]
    outline = [s.ring([(-13.6, -4.9), (10.6, -4.9), (10.6, .2), (19.4, .2), (19.4, -3.6), (40.6, -3.6), (40.6, -.2), (49.9, -.2), (49.9, -5.8), (62.4, -5.8),
                       (62.4, -5.2), (73.3, -5.2), (73.3, 1.5), (62.4, 1.5), (62.4, 4.4), (49.9, 4.4), (49.9, 3.2), (45.4, 6.2), (40.6, 3.2), (40.6, 33.5),
                       (19.4, 33.5), (19.4, 3.6), (10.6, 3.6), (10.6, 11.9), (-13.6, 11.9)])]
    # The villa from the lawn: raised middle, two rows of openings, the door.
    mark = ['...#####...',
            '####...####',
            '#.........#',
            '#.#..#..#.#',
            '#.#..#..#.#',
            '#.........#',
            '#.#..#..#.#',
            '#.#..#..#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 155, 'g': mark}
