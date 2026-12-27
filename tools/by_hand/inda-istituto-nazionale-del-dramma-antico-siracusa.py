"""The Greek Theatre of Syracuse, where the Istituto Nazionale del Dramma Antico plays (its office is in another street).

The record's pin and its alias stand for the theatre, so the theatre is drawn. The centre of the seating, the radius of the
orchestra, of the walk half-way up, of the last rows still cut in the rock and of the grass bank behind them are measured on
the Esri satellite view (0.24 m to the pixel); OpenStreetMap maps only the outline of the ruin, and the guard house on the
bank. English Wikipedia gives an orchestra 21.4 m across, a seating bowl 138.6 m across and 67 rows; the radii measured
agree. The aerial photograph from the west and three views from the seats (Wikimedia Commons) show the rest. Estimated:
the heights. A rise of 0.35 m a row puts the walk at 8.5 m and the top row at 12 m over the orchestra; the bank's top at
15 m fits the slope in the EU-DEM terrain model. Rows are drawn in groups of about three. The hill it is cut from, the
caves above and the temporary stage and seat covers of the season are left out.
`along` runs north, up the hill; `out` runs east.
"""


def draw(h):
    s = h.site(0)
    p = []
    cn, ce = -23.0, 3.0            # the middle of the orchestra

    def arc(r0, r1, d0, d1, top, base=0):
        p.append(h.part(s.arc(cn, ce, r0, r1, d0, d1, 30), base, top))

    # The orchestra's paved half-round and its low kerb.
    arc(0.5, 9.6, -98, 98, 0.25)
    arc(9.6, 10.8, -98, 98, 0.7)
    # The lower seating, 26 rows in eight steps, up to the walk.
    n = 8
    for i in range(n):
        arc(10.8 + 22.2 * i / n, 10.8 + 22.2 * (i + 1) / n, -99, 99, 0.7 + 7.8 * (i + 1) / n)
    arc(33.0, 35.6, -97, 97, 8.5)
    # The upper rows that are left, higher on the walk's outer side; broken off sooner to the east.
    for i in range(4):
        arc(35.6 + 2.4 * i, 35.6 + 2.4 * (i + 1), -92 + 3 * i, 74 - 2 * i, 9.6 + 0.8 * i)
    # A longer piece of the top rows, at the middle.
    arc(45.2, 48.6, -8, 34, 12.6)
    # The bank where the highest rows once were, in low steps.
    for i, (d0, d1) in enumerate(((-74, 60), (-70, 58), (-66, 55), (-60, 50))):
        arc(45.2 + 5.2 * i, 45.2 + 5.2 * (i + 1), d0, d1, 12.3 + 0.9 * i)
    # The walled lawn west of the seats.
    p.append(h.part(s.box(-33.0, -12.0, -61.5, -40.5), 0, 7.0))
    # The guard house on the bank, on the outline mapped.
    tower = s.ring([(18.6, 50.0), (14.0, 52.7), (11.0, 47.6), (15.5, 44.9)])
    p.append(h.part(s.ring([(20.6, 50.4), (13.6, 54.7), (9.0, 47.0), (15.6, 42.9)]), 0, 13.6))
    p.append(h.part(tower, 13.6, 21.6, 1.3, 'hipped'))
    # What is left of the stage building: a strip along the orchestra and the rock-cut block behind it.
    p.append(h.part(s.box(-32.5, -30.0, -20.0, 40.0), 0, 0.6))
    p.append(h.part(s.box(-49.0, -36.0, -13.0, 15.0), 0, 1.2))
    p.append(h.part(s.box(-46.0, -38.5, -30.0, -17.0), 0, 1.0))
    p.append(h.part(s.box(-46.0, -38.0, 20.0, 31.0), 0, 1.0))
    outline = s.arc(cn, ce, 0.5, 66.0, -74, 60, 30)
    o = [q for q in outline[:31]] + [s.at(-10.0, 44.0), s.at(-33.0, 40.0), s.at(-49.0, 15.0), s.at(-49.0, -13.0), s.at(-33.0, -61.5), s.at(-12.0, -61.5)]
    # Its mark: the half-rounds of the seats over the stage.
    mark = ['...#####...',
            '.##.....##.',
            '#...###...#',
            '#.##...##.#',
            '#.#..#..#.#',
            '#.#.###.#.#',
            '...........',
            '..#######..']
    # From the stage side, looking up the seats.
    return {'o': [o + [o[0]]], 'p': p, 'v': 350, 'g': mark}
