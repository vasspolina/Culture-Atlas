"""Museum Kunst der Westkueste, Alkersum on Foehr (Gregor Sunder-Plassmann; opened 2009): a village of parts round a garden,
the thatched exhibition hall and the white inn, Grethjens Gasthof, on the street, two white brick gallery cubes behind
them, and a glass corridor along the garden to a second thatched house on the west.

Sources: the museum's own page on its architecture (architect, what each part is); the state survey's LoD2 model on
basemap.de (every outline and height); Wikimedia Commons photographs of the street side, the inn, the garden and the west
house, and the museum's own of the garden side; Esri's aerial view.
Measured (LoD2): the plan; hall eaves 5.7 m and ridge 10.9 m; inn eaves 6.8 and 7.2 m and ridges 9.6 and 9.7 m; cubes
7.2 m; corridor 4.8 m; west house 5.2 to 9.4 m. Estimated, from the photographs: the glazed bay on the inn's gable, the
vestibule of the west cube, the roof lights.
`along` runs up the hall and the cubes (bearing 11, about north); `out` runs east, to the street.
"""


def draw(h):
    s = h.site(11, 54.7082, 8.51)
    part = h.part
    p = []

    def flat(pts, top, base=0):
        p.append(part(s.ring(pts), base, top))

    def roofed(pts, eave, top, shape):
        p.append(part(s.ring(pts), 0, top, round(top - eave, 2), shape))
    roofed([(-20.4, 12.4), (4.6, 12.5), (4.6, 21.5), (-20.4, 21.4)], 5.7, 10.9, 'half-hipped')    # the thatched hall
    p.append(part(s.box(-17.5, 1.8, 16.6, 17.4), 10.6, 11.2))                                     # the ridge of its thatch
    # the inn: two roofs side by side, the bay on its gable, the low rooms on the garden and the street
    roofed([(21.4, -14.6), (11.4, -19.3), (3.9, -3.0), (13.9, 1.6)], 6.8, 9.6, 'half-hipped')
    roofed([(21.0, -6.2), (11.7, 13.9), (3.2, 10.0), (12.5, -10.1)], 7.2, 9.7, 'gabled')
    flat([(18.2, -7.4), (20.3, -6.4), (22.1, -10.5), (20.1, -11.4)], 5.8)
    flat([(7.8, -1.2), (3.9, -3.0), (1.1, 3.2), (5.0, 5.0)], 5.1)
    flat([(10.8, 13.4), (10.0, 15.2), (7.0, 13.8), (7.8, 12.0)], 4.4)
    # the gallery cubes
    flat([(-21.5, -5.4), (-6.8, -5.4), (-6.8, 1.5), (-21.5, 1.5)], 7.2)
    flat([(-23.1, 3.5), (-4.4, 3.5), (-4.4, 10.4), (-23.1, 10.4)], 7.2)
    flat([(-20.4, -4.3), (-8.0, -4.3), (-8.0, 0.4), (-20.4, 0.4)], 7.5, 7.2)
    flat([(-22.0, 4.6), (-5.6, 4.6), (-5.6, 9.3), (-22.0, 9.3)], 7.5, 7.2)
    flat([(-19.4, 1.5), (-9.7, 1.5), (-9.7, 3.5), (-19.4, 3.5)], 5.5)
    flat([(-19.4, 10.4), (-4.4, 10.4), (-4.4, 5.9), (2.0, 5.8), (3.0, 9.6), (3.5, 12.5), (-19.4, 12.4)], 5.5)   # the foyer
    flat([(-19.5, -8.0), (-13.3, -8.0), (-13.3, -5.4), (-19.5, -5.4)], 4.8)
    # the glass corridor along the garden, with its boxes on the outside
    flat([(-19.5, -8.0), (-17.2, -8.1), (-17.3, -11.7), (-10.3, -38.5), (-14.0, -38.0), (-19.5, -11.8)], 4.8)
    for a, o in ((-20.3, -13.8), (-19.1, -18.6), (-17.9, -23.3), (-16.8, -28.0), (-15.6, -32.7)):
        flat([(a - 0.6, o - 0.9), (a + 1.4, o - 0.4), (a + 0.9, o + 1.6), (a - 1.1, o + 1.1)], 4.6)
    flat([(-14.9, -38.3), (-13.7, -43.1), (-6.0, -40.6), (-1.7, -39.3), (-2.8, -36.0), (-10.3, -38.5)], 4.8)
    # the thatched house on the west and its low wing
    roofed([(-7.5, -41.1), (0.1, -65.0), (7.3, -62.7), (-0.3, -38.9)], 5.2, 9.4, 'half-hipped')
    flat([(6.7, -60.8), (23.0, -55.3), (21.3, -51.2), (19.5, -51.8), (18.8, -48.6), (5.0, -53.2)], 3.0)
    out = [(4.6, 21.5), (-20.4, 21.4), (-20.4, 12.4), (-23.1, 10.4), (-23.1, 3.5), (-21.5, 1.5), (-21.5, -5.4),
           (-19.5, -8.0), (-21.4, -12.7), (-16.7, -33.8), (-14.9, -38.3), (-13.7, -43.1), (-7.5, -41.1), (0.1, -65.0),
           (7.3, -62.7), (23.0, -55.3), (18.8, -48.6), (5.0, -53.2), (-0.3, -38.9), (-2.8, -36.0), (-10.3, -38.5),
           (-17.3, -11.7), (-13.3, -8.0), (-13.3, -5.4), (-6.8, -5.4), (-6.8, 1.5), (-9.7, 3.5), (-4.4, 3.5), (-4.4, 5.9),
           (1.8, 5.8), (1.1, 3.2), (3.9, -3.0), (11.4, -19.3), (21.4, -14.6), (20.3, -6.4), (11.7, 13.9), (10.0, 15.2),
           (3.2, 10.0), (4.6, 12.5)]
    mark = ['...#.......',
            '..###......',
            '.#####...#.',
            '#######.###',
            '###########',
            '.#####.####',
            '.#####.#.##',
            '.#####.#.##']
    return {'o': [s.ring(out)], 'p': p, 'v': 268, 'g': mark}
