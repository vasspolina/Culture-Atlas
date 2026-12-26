"""Canadian Museum for Human Rights, The Forks, Winnipeg (Antoine Predock with Architecture49, opened 2014).

OpenStreetMap maps this one in good detail and its plan is kept: the stone and grass "roots", the stone galleries at the
back, the glass "cloud" and the tower. Corrected from two aerial photographs on Commons ("Canadian Museum for Human Rights
(Winnipeg, MB).jpg" from the southwest and "The Forks, Winnipeg (501337)" from the north) and the Esri aerial: the cloud
is lifted off the ground and split into its overlapping bands, and the tower is drawn in its narrowing stages.
Published: the tower, 100 m. The heights of the cloud (about 14 to 54 m), the stone blocks and the tower's stages are
measured on the photographs against those 100 m, in part from OpenStreetMap, so they are estimates.
Points are metres east and north of the building's middle.
"""


def draw(h):
    s = h.site(0, 49.890595, -97.130924)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def slope(pts, base, top, roof, toward):
        q = part(ring(pts), base, top, roof, 'skillion')
        q[5] = toward
        return q

    def push(pts, k, c=(10, 10)):
        """The same line drawn in or out about a point inside the cloud."""
        return [(c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k) for x, y in pts]

    west = [(20.2, -17.8), (8, -19.0), (-5.9, -15.5), (-18.7, -8.2), (-26.2, -0.7), (-31.4, 6.7), (-34.0, 17.0), (-33.9, 26.0), (-33.8, 34.0), (-33.1, 44.1)]
    east = [(6, -18.0), (20.2, -17.8), (33.8, -14.2), (43.6, -5.0), (52.3, 17.7), (55.6, 22.0)]
    p = [
        # The roots: long wedges of grass and stone that run down to the ground.
        slope([(-72.3, 9.9), (-70.2, 1.6), (-56.3, -1.4), (-26.2, -0.7), (-31.4, 6.7), (-34.0, 17.0)], 0, 14, 14, 265),
        slope([(-18.7, -8.2), (-5.9, -15.5), (1.2, -17.6), (-2.7, -21.7), (-21.2, -38.5), (-44.3, -52.4), (-47.4, -50.5)], 0, 17, 16, 225),
        slope([(20.2, -17.8), (43.6, -16.3), (41.5, -23.3), (34.4, -35.0), (23.6, -52.8), (14.7, -54.7), (18.3, -33.7), (20.0, -19.3)], 0, 16, 15, 185),
        slope([(-75.2, 35.4), (-79.8, 48.4), (-55.2, 55.0), (18.4, 65.4), (21.7, 63.6), (5.3, 46.8), (-13.1, 55.8), (-13.5, 49.9), (-26.3, 50.0),
               (-26.3, 44.1), (-33.1, 44.1), (-33.8, 34.0)], 0, 27, 26, 265),
        # The porch between two roots, and the dark ground floor under the cloud.
        part(ring([(-2.7, -21.7), (4.6, -24.9), (12.8, -28.8), (14.0, -22.8), (20.0, -19.3), (20.2, -17.8), (1.2, -17.6)]), 0, 10),
        part(ring([(40, -4), (30, -11), (10, -13), (-14, -4), (-26, 10), (-28, 34), (4, 36), (48, 27), (50, 18)]), 0, 14),
        # The cloud: a lower and an upper band on the west, a taller wing behind them on the east.
        part(ring(west + [(4, 36), (20, 25)]), 14, 33),
        part(ring(push(west, 0.965) + [(4, 36), (20, 25)]), 33, 53),
        part(ring(push(east, 0.97) + [(48.3, 26.9), (18, 25), (0, 10)]), 13, 31),
        part(ring(east + [(48.3, 26.9), (18, 25), (0, 10)]), 31, 49),
        # The glass roof, rising from the cloud's rim to the tower's foot.
        slope([(14, -10), (-12, -2), (-25, 14), (-26, 36), (6, 36), (20, 22)], 49, 58, 5, 250),
        slope([(14, -10), (30, -7), (42, 6), (46, 22), (20, 22)], 47, 56, 7, 140),
        # The stone galleries at the back, stepping down to the river side.
        part(ring([(-26.3, 50.0), (-26.3, 37.1), (-11.6, 36.9), (-11.4, 49.8)]), 0, 54),
        part(ring([(7.8, 24.7), (6.7, 36.4), (3.7, 36.5), (6.1, 43.8), (10.7, 43.2), (28.1, 40.8), (23.0, 32.4), (28.2, 27.9), (43.5, 40.1), (49.7, 30.7), (48.3, 26.9), (18.3, 25.2)]), 0, 57),
        part(ring([(9.6, 24.8), (9.3, 33.1), (18.2, 33.4), (18.3, 25.2)]), 57, 66),
        part(ring([(43.5, 40.1), (44.8, 41.1), (39.1, 48.7), (33.5, 50.0), (28.1, 40.8), (23.0, 32.4), (28.2, 27.9)]), 0, 51),
        part(ring([(28.1, 40.8), (33.5, 50.0), (31.0, 50.6), (10.7, 43.2)]), 0, 48),
        part(ring([(5.3, 46.8), (21.7, 63.6), (36.6, 54.8), (45.3, 42.4), (53.3, 30.9), (52.0, 24.4), (44.8, 41.1), (39.1, 48.7), (31.0, 50.6), (10.7, 43.2), (6.1, 43.8), (3.7, 36.5), (-11.6, 36.9),
                   (-11.4, 49.8), (-13.1, 55.8), (2.5, 54.9)]), 0, 36),
        part(ring([(45.3, 42.4), (53.3, 30.9), (53.4, 48.7)]), 0, 18),
    ]
    # The tower: a glass shaft that narrows, then the open steel in two stages, the upper one off to one side.
    hexagon = [(9.0, 20.2), (18.5, 20.4), (20.6, 15.6), (18.0, 8.6), (11.0, 7.6), (6.6, 14.1)]
    for k, base, top in ((1.0, 50, 62), (0.92, 62, 69), (0.84, 69, 76)):
        p.append(part(ring(push(hexagon, k, (14, 14.5))), base, top))
    p.append(part(ring(push(hexagon, 0.72, (14, 14.5))), 76, 88))
    p.append(part(ring(push(hexagon, 0.40, (12.5, 15.5))), 88, 100))
    o = [(36.6, 54.8), (45.3, 42.4), (53.4, 48.7), (53.3, 30.9), (55.6, 22.0), (52.3, 17.7), (46.9, -3.4), (41.5, -23.3), (34.4, -35.0), (23.6, -52.8),
         (14.7, -54.7), (18.3, -33.7), (20.0, -19.3), (14.2, -19.1), (12.8, -28.8), (4.6, -24.9), (-2.7, -21.7), (-21.2, -38.5), (-44.3, -52.4),
         (-47.4, -50.5), (-31.6, -27.0), (-18.7, -8.2), (-26.2, -0.7), (-56.3, -1.4), (-70.2, 1.6), (-72.3, 9.9), (-34.0, 17.0), (-33.8, 34.0),
         (-75.2, 35.4), (-79.8, 48.4), (-55.2, 55.0), (18.4, 65.4)]
    mark = ['......#....',
            '......#....',
            '.....###...',
            '.....###...',
            '....####...',
            '.########..',
            '##########.',
            '#######.###',
            '.######.##.',
            '..##.##.##.',
            '###..##..##']
    # From the southwest: the glass cloud and the tower, the roots running toward the viewer.
    return {'o': [ring(o)], 'p': p, 'v': 50, 'g': mark}
