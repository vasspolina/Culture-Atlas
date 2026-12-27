"""Patan Museum, Keshav Narayan Chowk, the northern court of the old royal palace on Patan Durbar Square, Lalitpur: four brick
ranges around a square court with a small domed shrine, a tower pavilion over the north-west corner and a lower one over the
south-west, and a taller range to the north-east behind.

Sources: the museum's own project report on asianart.com (chapter 3: the measured ground plan with its scale bar, the
long section, and a photograph from the square), a photograph of the display panel with both sections (wisdomlib.org), and
OpenStreetMap relation 1652064 for the position. The report gives 1734 for the palace's present shape. The restoration was
coordinated by Gotz Hagmueller.

Measured in the drawings: wall lines, court, range widths, and the heights of eaves (7 m) and ridges (9.6 m), the
north-west pavilion (13.2 m) and the north-east range (to 12.5 m), about half a metre either way. Estimated: the south-west
pavilion's height and the length of the west range's upper storey, from the photograph. The Degutale temple beside it to the
south, the garden, the cafe and the rest of the palace are left out.

`along` runs south along the square at bearing 193 and `out` west, towards the square, from the north-west corner.
"""


def draw(h):
    k = 0.8855 * 111320
    s = h.site(193, 27.6734438 + 16.0 / 111320, 85.3253354 - 9.9 / k)
    part = h.part
    S = 28.0
    p = [
        part(s.box(0, S, -4.1, 0), 0, 7.1),                          # west range, on the square
        part(s.box(0, 4.2, -22.6, -4.1), 0, 7.0),                    # north
        part(s.box(S - 3.9, S, -22.6, -4.1), 0, 7.0),                # south
        part(s.box(0, S, -29.3, -22.6), 0, 7.1),                     # east
        # the roofs, with deep eaves
        part(s.box(-1.3, S + 1.3, -5.4, 1.3), 7.0, 9.0, 1.8, 'gabled'),
        part(s.box(-1.3, 5.5, -26.0, -2.0), 6.9, 9.6, 2.5, 'gabled'),
        part(s.box(S - 5.2, S + 1.3, -26.0, -2.0), 6.9, 9.6, 2.5, 'gabled'),
        part(s.box(-1.3, S + 1.3, -30.6, -21.3), 7.0, 9.8, 2.6, 'gabled'),
        # the west range's upper storey and its roof
        part(s.box(4.0, S - 0.6, -3.6, -0.5), 7.2, 9.2),
        part(s.box(4.0, S, -4.7, 0.6), 9.2, 10.8, 1.4, 'gabled'),
        # the corner pavilions
        part(s.box(0.2, 4.4, -4.1, -0.2), 7.2, 11.2),
        part(s.box(-1.0, 5.6, -5.3, 1.0), 11.2, 13.3, 1.9, 'hipped'),
        part(s.box(S - 4.3, S - 0.3, -4.0, -0.3), 7.2, 10.4),
        part(s.box(S - 5.3, S + 0.7, -5.0, 0.7), 10.4, 12.2, 1.6, 'hipped'),
        # north-east range
        part(s.box(-0.4, 6.2, -43.9, -25.8), 0, 10.0),
        part(s.box(-1.7, 7.5, -45.2, -29.3), 7.1, 8.2, 0.9, 'mansard'),
        part(s.box(-1.5, 7.3, -45.0, -25.0), 10.0, 11.8, 1.6, 'gabled'),
        part(s.box(-1.7, 7.5, -31.6, -24.6), 10.2, 12.4, 2.0, 'hipped'),
        part(s.box(-1.7, 7.5, -45.3, -38.3), 10.2, 12.6, 2.2, 'hipped'),
        # the shrine of Keshav Narayan in the court
        part(s.box(11.6, 17.2, -19.6, -13.9), 0, 0.7),
        part(s.box(12.6, 16.2, -18.6, -14.9), 0.7, 3.2),
        part(s.box(12.9, 15.9, -18.3, -15.2), 3.2, 5.0, 1.8, 'dome'),
        part(s.circle(14.4, -16.7, 0.35, 8), 5.0, 6.2, 1.0, 'cone'),
        # the step along the square and the platform before the golden door
        part(s.box(-1.0, S + 1.0, 0, 1.2), 0, 0.5),
        part(s.box(12.0, 16.2, 1.2, 2.6), 0, 0.5),
    ]
    outer = s.ring([(-0.4, -43.9), (6.2, -43.9), (6.2, -29.3), (S, -29.3), (S, 0), (0, 0), (0, -25.8), (-0.4, -25.8)])
    court = s.box(4.2, S - 3.9, -22.6, -4.1)
    return {
        'o': [outer, court],
        'p': p,
        'v': 103,
        'g': [
            '.#.........',
            '###.....#..',
            '.#.....###.',
            '##########.',
            '.#.#.#.#.#.',
            '###########',
            '.#########.',
            '.#.##.##.#.',
            '.####.####.',
            '.####.####.',
        ],
    }
