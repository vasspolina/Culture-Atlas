"""Musée communal Sogossira Sanon, Bobo-Dioulasso: the town museum by the Place de la Nation, in a white colonial
building in the Sudanese manner: one flat-roofed block, its front a tall pointed archway in a raised middle piece
between two tapering pylons, with a lower pointed buttress at each front corner and round steps before the door.

The plan is OpenStreetMap's outline (way 284282794, 19 by 15 m, with the museum's node on it), which agrees with the
Esri aerial picture; the steps show there on the west side, towards the square. No dimensions are published. Heights
are read from photographs of the front behind the gate with the museum's name (lefaso.net, sentinellebf.com) by the
blue doors in the archway (2.2 m): the walls about 5 m, the middle piece 6.8 m, the pylons 8.3 m, the corner
buttresses 6 m. The back, which no photograph found shows, is left as the plain block.
`along` runs south with the front (bearing 175), `out` runs west, to the square.
"""


def draw(h):
    s = h.site(175.1, 11.1690375, -4.2972666)
    part, box = h.part, s.box
    p = [
        part(box(-7.65, 7.65, -9.7, 9.7), 0, 5.0),
        # The raised middle piece with the archway, and the two pylons beside it.
        part(box(-2.6, 2.6, 7.7, 10.2), 0, 6.8),
        part(box(-3.5, -2.6, 9.4, 10.4), 0, 6.0),
        part(box(-3.5, -2.6, 9.4, 10.4), 6.0, 8.3, 2.3, 'pyramidal'),
        part(box(2.6, 3.5, 9.4, 10.4), 0, 6.0),
        part(box(2.6, 3.5, 9.4, 10.4), 6.0, 8.3, 2.3, 'pyramidal'),
        # The buttresses at the front corners.
        part(box(-7.85, -7.15, 9.2, 9.9), 0, 5.2),
        part(box(-7.85, -7.15, 9.2, 9.9), 5.2, 6.0, 0.8, 'pyramidal'),
        part(box(7.15, 7.85, 9.2, 9.9), 0, 5.2),
        part(box(7.15, 7.85, 9.2, 9.9), 5.2, 6.0, 0.8, 'pyramidal'),
        # The round steps.
        part(s.arc(0, 10.2, 0, 3.6, 0, 180, 12), 0, 0.45),
    ]
    outline = s.ring([(-7.85, -9.7), (7.85, -9.7), (7.85, 10.2), (3.6, 10.2), (2.5, 12.7), (0, 13.8), (-2.5, 12.7), (-3.6, 10.2), (-7.85, 10.2)])
    # The archway between the two pylons, a lower wall each side.
    mark = ['...........',
            '...#...#...',
            '...#...#...',
            '...#####...',
            '#..#####..#',
            '###########',
            '#####.#####',
            '####...####',
            '####...####',
            '####...####',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 85, 'g': mark}
