"""Pah Homestead, Monte Cecilia Park, Hillsborough, Auckland (about 1880), an Italianate house with a belvedere tower,
used as a gallery since 2010.

Drawn: the two-storey main block, its hipped ranges around a small sunken roof court; the tower on the east front; the
veranda round the front and the south corner, with its two rounded bays; the pillared porch on the west; the two-storey
north wing; and the single-storey rooms that run on to the north. Chimneys and the tower's little roof cap are left out.

Sources: the open 1 m lidar of Auckland (LINZ, 2024) for the roofs and for the walls' position; OpenStreetMap way
130018784 and its veranda (1387402356) for the outline; aerial and ground photographs on Wikimedia Commons (east front,
west front, straight down). OpenStreetMap's main block was traced from a leaning aerial and sits about 2 to 3 m too far
west, so the walls follow the lidar; the veranda agrees in both.

Measured (lidar, above the ground around): eaves about 9.5 m, ridges 12.0, tower 19.8 with its eaves at 17.3, veranda
4.3, porch 5.3, north wing ridge 10.6, single-storey rooms 3 to 5.8. Estimated: wall lines to about half a metre,
because the lidar shows the eaves.

`along` runs along the east front from south to north (bearing 341), `out` runs toward the lawn in front of it (71).
"""


def draw(h):
    s = h.site(341.4, -36.9145, 174.763)
    P, B = h.part, s.box
    veranda = [(-20.0, 14.6), (-20.0, 17.1), (-21.3, 18.8), (-22.0, 20.6), (-22.0, 22.2), (-21.6, 23.5), (-20.5, 25.2),
               (-20.1, 28.5), (-11.2, 28.6), (-11.3, 30.8), (-4.1, 30.8), (-2.2, 31.9), (-0.7, 32.6), (0.5, 32.7), (2.1, 32.4),
               (4.3, 31.2), (7.2, 31.0), (7.4, 14.6), (4.6, 14.6), (4.6, 22.0), (-17.0, 22.0), (-17.0, 14.6)]
    p = [
        P(s.ring(veranda), 0, 4.3),
        P(B(-18.0, -15.4, 7.0, 14.6), 0, 4.3),
        # main block: west range, south range, middle range, and the two blocks of the east front
        P(B(-15.4, 4.8, 6.5, 14.8), 0, 12.0, 2.5, 'hipped'),
        P(B(-15.4, -7.0, 6.5, 20.5), 0, 12.0, 2.5, 'hipped'),
        P(B(-12.0, 4.6, 14.0, 20.0), 0, 11.4, 1.9, 'hipped'),
        P(B(-17.8, -8.3, 17.8, 27.4), 0, 12.0, 2.5, 'hipped'),
        P(B(-3.4, 4.6, 17.8, 29.4), 0, 12.0, 2.5, 'hipped'),
        # the tower
        P(B(-8.0, -2.4, 23.2, 29.0), 0, 17.0),
        P(B(-8.5, -1.9, 22.7, 29.5), 17.0, 19.8, 2.5, 'pyramidal'),
        # the porch on the west side
        P(B(-7.6, -2.4, 1.2, 6.5), 0, 5.3),
        # north wing: the link, the cross block
        P(B(3.0, 13.0, 7.4, 15.6), 0, 10.2, 2.0, 'gabled'),
        P(B(9.4, 18.5, 6.6, 20.2), 0, 10.7, 2.5, 'hipped'),
        # single-storey rooms
        P(B(18.5, 27.2, 7.6, 14.6), 0, 5.8, 1.8, 'hipped'),
        P(B(18.5, 35.5, 14.6, 19.8), 0, 3.8),
        P(B(35.5, 40.2, 9.6, 19.8), 0, 3.0),
        P(B(40.2, 55.0, 7.4, 20.0), 0, 4.0),
        P(s.ring([(43.5, 7.4), (46.5, -1.4), (50.0, -1.4), (53.6, 7.4)]), 0, 3.3),
    ]
    outline = s.ring([(-18.0, 7.0), (-15.4, 7.0), (-15.4, 6.5), (-7.6, 6.5), (-7.6, 1.2), (-2.4, 1.2), (-2.4, 6.5), (4.8, 6.5),
                      (4.8, 7.4), (9.4, 7.4), (9.4, 6.6), (18.5, 6.6), (18.5, 7.6), (27.2, 7.6), (27.2, 14.6), (35.5, 14.6),
                      (35.5, 9.6), (40.2, 9.6), (40.2, 7.4), (43.5, 7.4), (46.5, -1.4), (50.0, -1.4), (53.6, 7.4), (55.0, 7.4),
                      (55.0, 20.0), (9.4, 20.2), (9.4, 15.6), (7.4, 15.6)] + list(reversed(veranda[:17])) + [(-18.0, 14.6)])
    g = ['...###.....',
         '..#####....',
         '...#.#.....',
         '...#.#.....',
         '...###.....',
         '##########.',
         '#.##.##.###',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 262, 'g': g}
