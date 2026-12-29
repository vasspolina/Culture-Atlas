"""Averoff Museum of Neohellenic Art, Metsovo: a cluster of stone houses under slate roofs, on a steep slope.

From the lane below it is a tall stone wall of three storeys over a terrace wall, with a white plastered top floor in the
middle, a deep timber balcony beside it and a lower wing with a loggia to the west. From the road above it is one storey
of slate roofs round a small paved entrance court. The museum's own page says its founder built it in the regional
tradition; Wikipedia gives 1988 for the opening and 1994 for the new wing.

OpenStreetMap has only a point here, no outline. The plan was read off two aerial photographs, the Greek Cadastre's
orthophoto and Esri World Imagery, which disagree by about 3 m; the walls are set between them.
Seen in photographs: the lower side (Wikimedia Commons) and the entrance court (Stavros Niarchos Foundation).
Estimated: every height, counted in storeys from the foot of the terrace wall. The map's ground is flat, so the walls on
the road side stand taller here than they do on the hill, and the entrance court is drawn as a raised deck.

`along` runs east with the road; `out` runs downhill, to the south.
"""


def draw(h):
    s = h.site(90, 39.7689854, 21.1832792)
    part = h.part
    p = [
        # The terrace wall along the lower lane.
        part(s.box(-27.0, 8.5, 6.0, 14.2), 0, 3.2),
        # The west wing, with the open loggia at its top.
        part(s.box(-27.0, -13.5, -4.8, 8.5), 0, 8.0),
        part(s.box(-27.0, -13.5, -4.8, 6.6), 8.0, 10.6),
        part(s.box(-27.6, -13.5, -5.3, 9.0), 10.6, 13.2, 2.6, 'hipped'),
        # The tall south range, its white top floor a little proud in the middle.
        part(s.box(-21.0, -13.0, 5.0, 11.0), 0, 11.2),
        part(s.box(-21.6, -12.5, 4.0, 11.6), 11.2, 13.6, 2.4, 'hipped'),
        part(s.box(-13.0, -3.5, 2.5, 11.8), 0, 12.6),
        part(s.box(-13.7, -2.9, 2.0, 12.5), 12.6, 15.6, 3.0, 'hipped'),
        # The set-back bay to the east and the balcony that hangs over it.
        part(s.box(-3.5, 5.0, 2.5, 9.6), 0, 12.6),
        part(s.box(-3.5, 5.0, 9.6, 12.4), 9.4, 9.9),
        part(s.box(-3.5, 5.0, 12.2, 12.4), 9.9, 10.9),
        part(s.box(-3.5, -3.2, 12.1, 12.4), 9.9, 12.6),
        part(s.box(0.6, 0.9, 12.1, 12.4), 9.9, 12.6),
        part(s.box(4.7, 5.0, 12.1, 12.4), 9.9, 12.6),
        part(s.box(-3.5, 5.6, 2.0, 12.9), 12.6, 15.4, 2.8, 'hipped'),
        # The ranges on the road, round the entrance court.
        part(s.box(-13.5, -8.8, -4.8, 3.0), 0, 12.4),
        part(s.box(-14.0, -8.3, -5.2, 3.0), 12.4, 14.4, 2.0, 'gabled'),
        part(s.box(-8.8, -2.5, -0.4, 3.0), 0, 12.4),
        part(s.box(-9.0, -2.3, -0.9, 3.4), 12.4, 14.0, 1.6, 'gabled'),
        part(s.box(-2.5, 9.0, -4.8, 4.0), 0, 12.4),
        part(s.box(-3.0, 9.5, -5.2, 4.5), 12.4, 15.0, 2.6, 'hipped'),
        part(s.box(-8.8, -2.5, -4.8, -0.4), 0, 9.4),
        # A dormer and two chimneys.
        part(s.box(-6.6, -5.0, 1.0, 2.8), 13.4, 15.6, 0.7, 'pyramidal'),
        part(s.box(-10.4, -9.6, 0.4, 1.2), 13.6, 16.0),
        part(s.box(-2.2, -1.4, -0.8, 0.0), 13.4, 15.8),
    ]
    o = s.ring([(-27.0, -4.8), (9.0, -4.8), (9.0, 4.0), (8.5, 4.0), (8.5, 14.2), (-27.0, 14.2)])
    # Its mark: the high slate roof, the balcony on the right, windows in the stone wall, the terrace wall.
    mark = ['...####....',
            '..#########',
            '..#.##....#',
            '..####.#.##',
            '###########',
            '#.#.##.#...',
            '######.####',
            '#.#.##.#.#.',
            '###########',
            '###########',
            '##.###.####']
    # From the lane below, looking up the slope.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
