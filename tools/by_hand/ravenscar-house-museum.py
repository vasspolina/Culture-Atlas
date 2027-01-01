"""Ravenscar House Museum, 52 Rolleston Avenue, Christchurch. Patterson Associates; opened in November 2021.

From the museum's and the architects' photographs of the street front (the name cut into the wall), their views
from above, and Esri's imagery. Four single-storey pavilions of precast concrete stand round a small court, each
under a folded roof. From the avenue the left pavilion shows a gable with its peak right of the middle and the
entrance in the gap beside it; the right pavilion stands forward and its wall falls from the entrance to the south.
The plan is OpenStreetMap's outline with its court (relation 13459937), which fits the imagery. No height is
published: they are read from two people walking on the pavement in front of the steps (the tallest edge about four
times a person once the distance is allowed for). The folded roofs are simplified: the two street pavilions as
planes that fall the way the street walls show, the two behind as plain gables on the ridges seen from above.
`along` runs east, away from the avenue; `out` runs south, from the pin.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    p = []
    # North-west pavilion: the gable on the avenue, peak at out = 2.
    p.append(part(s.box(4.1, 16.3, -4.1, 6.6), 0, 3.2))
    p.append(part(s.box(4.1, 16.3, 2.0, 6.6), 3.2, 5.4))
    p.append(s.slope(((4.1, -4.1), (16.3, -4.1)), ((4.1, 2.0), (16.3, 2.0)), 3.2, 6.8))
    p.append(s.slope(((4.1, 6.6), (16.3, 6.6)), ((4.1, 2.0), (16.3, 2.0)), 5.4, 6.8))
    # South-west pavilion: stands forward, high by the entrance, low at the south end.
    p.append(part(s.ring([(-0.5, 6.6), (12.1, 6.6), (12.1, 19.2), (6.8, 19.2), (6.8, 23.5), (-0.5, 23.5)]), 0, 3.2))
    p.append(s.slope(((-0.5, 23.5), (6.8, 23.5)), ((-0.5, 6.6), (6.8, 6.6)), 3.2, 7.0))
    p.append(part(s.box(6.8, 12.1, 6.6, 19.2), 3.2, 4.2))
    p.append(s.slope(((6.8, 19.2), (12.1, 19.2)), ((6.8, 6.6), (12.1, 6.6)), 4.2, 7.0))
    # North-east pavilion, ridge running north to south, and the link to the north-west one.
    p.append(part(s.box(16.3, 25.5, 0.6, 4.8), 0, 4.2))
    q = part(s.box(21.4, 32.9, 4.8, 14.2), 0, 6.6, 3.2, 'gabled')
    q[6] = 1
    p.append(q)
    # South pavilion, ridge running east to west.
    p.append(part(s.box(11.3, 24.3, 15.9, 23.5), 0, 6.2, 2.8, 'gabled'))
    p.append(part(s.box(12.1, 21.4, 14.1, 15.9), 0, 3.4))
    p.append(part(s.box(21.4, 24.3, 14.1, 15.9), 0, 3.4))
    o = [s.ring([(4.1, -4.1), (4.1, 6.6), (-0.5, 6.6), (-0.5, 23.5), (6.8, 23.5), (6.8, 19.2), (11.3, 19.2),
                 (11.3, 23.5), (24.3, 23.5), (24.3, 14.2), (32.9, 14.2), (32.9, 4.8), (25.5, 4.8), (25.5, 0.6),
                 (16.3, 0.6), (16.3, -4.1)])]
    mark = ['....#......',
            '...###.#...',
            '..####.##..',
            '.#####.###.',
            '######.####',
            '######.####',
            '######.####']
    # From the avenue, a little from the south, as in the architects' photographs.
    return {'o': o, 'p': p, 'v': 75, 'g': mark}
