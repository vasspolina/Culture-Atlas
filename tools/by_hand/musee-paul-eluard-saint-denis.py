"""Musee d'art et d'histoire Paul Eluard, Saint-Denis: the former Carmelite convent, founded in 1625, with the chapel that
Richard Mique rebuilt for Louise de France from 1779.

The chapel has a four-columned porch with a pediment on a flight of steps, a square crossing with a round dome, and a
short arm behind. A wing joins it to the convent ranges, which stand round the cloister garden.

Sources: photographs of the porch, the dome from behind and the cloister (parisjetaime.com, sortiraparis.com, filmfrance.net,
monumentum.fr, actu.fr); archeologie.culture.gouv.fr and tourisme93.com for the dates; OpenStreetMap for the outlines; IGN's
aerial photograph and LiDAR HD. Measured, to about half a metre: outlines, dome 21.7 m, chapel arms 13 to 17 m, joining wing
16 m, cloister ranges 13.8 and 14.4 m, porch 13 m at the eaves and 15.5 m at the ridge, lower ranges, the head of the steps
2.9 m. Estimated, from photographs: the underside of the porch's beam, the columns' thickness, and the height and place of
the bell lantern over the cloister clock. Not drawn: the houses on the street and the long tiled range north-east of the
chapel, which no source read here gives to the museum.

Frame: h.site(343.5, 48.932222, 2.356389): `along` runs north-north-west with the porch front, `out` runs east-north-east,
from the street into the site, in metres.
"""


def draw(h):
    s = h.site(343.5, 48.932222, 2.356389)
    P = h.part
    b = s.box

    p = [P(b(17.2, 28.6, -5.8 + 1.1 * i, -1.3), 0 if i == 0 else 0.72 * i, 0.72 * (i + 1)) for i in range(4)]
    p += [P(b(17.9, 28.1, -1.3, 4.6), 0, 2.9)]
    p += [P(s.circle(a, -0.5, 0.5, 12), 2.9, 10.8) for a in (18.6, 21.5, 24.5, 27.4)]
    p += [
        # chapel: roof of porch and body, body, crossing and dome, rear arm, low rooms behind
        P(b(17.5, 28.5, -1.3, 13.0), 10.8, 15.5, 2.4, 'gabled'),
        P(b(17.8, 28.3, 4.6, 12.0), 0, 10.8),
        P(b(13.3, 32.9, 11.7, 21.8), 0, 17.0, 3.9, 'hipped'),
        P(s.circle(23.1, 17.0, 5.0), 13.1, 21.7, 4.6, 'dome'),
        P(b(17.4, 29.2, 20.5, 28.0), 0, 15.3, 2.2, 'hipped'),
        P(b(14.9, 31.3, 24.9, 33.0), 0, 8.7),
        P(b(11.5, 17.4, 21.2, 24.9), 0, 6.4),
        # wing between chapel and cloister
        P(b(-8.1, 13.3, 11.9, 21.1), 0, 16.0, 3.8, 'gabled'),
        P(b(-7.9, -6.1, 15.6, 17.4), 14.0, 20.0, 1.2, 'pyramidal'),      # bell lantern over the cloister front
        # ranges north-west of the cloister, facing the forecourt
        P(b(-8.1, 9.3, -4.6, 4.2), 0, 13.5, 2.7, 'gabled'),
        P(b(2.4, 9.3, -8.2, -4.6), 0, 11.8),
        P(b(-8.1, 2.4, -8.2, -4.6), 0, 10.6),
        P(b(-8.1, 4.2, -17.8, -8.2), 0, 4.2),
        P(b(-8.1, -1.1, 4.2, 11.9), 0, 7.2),
        P(b(2.3, 7.4, 4.2, 10.9), 0, 7.2),
        # south-west range of the cloister and its lower end
        P(b(-33.4, -8.1, -14.0, -3.3), 0, 13.8, 4.2, 'gabled'),
        P(b(-46.4, -33.4, -14.0, -7.5), 0, 10.6, 2.0, 'hipped'),
        P(b(-46.4, -38.6, -20.0, -7.5), 0, 11.0, 2.8, 'hipped'),
        P(b(-62.6, -46.4, -18.0, -10.7), 0, 7.0, 2.4, 'gabled'),
        # north-east range and its lower end
        P(b(-33.0, -4.6, 21.0, 31.2), 0, 14.4, 5.2, 'gabled'),
        P(b(-42.4, -33.0, 23.5, 31.3), 0, 12.2, 3.0, 'hipped'),
        P(b(-58.9, -44.5, 14.4, 21.8), 0, 11.3, 3.1, 'gabled'),
        P(b(-46.7, -41.7, 14.4, 25.3), 0, 11.2, 2.4, 'hipped'),
        P(b(-41.7, -33.8, 14.4, 23.5), 0, 3.5),
        # wall-high walk closing the cloister on the south
        P(b(-35.8, -33.8, -6.8, 14.4), 0, 2.8),
    ]
    out = [(17.2, -5.8), (28.6, -5.8), (28.6, 4.1), (28.3, 11.7), (32.9, 11.7), (32.9, 21.8), (31.3, 21.8), (31.3, 33.0), (14.9, 33.0),
           (14.9, 24.9), (11.5, 24.9), (11.5, 21.1), (-4.6, 21.1), (-4.6, 31.2), (-42.4, 31.3), (-42.4, 25.3), (-46.7, 25.3), (-46.7, 21.8),
           (-58.9, 21.8), (-58.9, 14.4), (-35.8, 14.4), (-35.8, -7.5), (-46.4, -7.5), (-46.4, -10.7), (-62.6, -10.7), (-62.6, -18.0),
           (-46.4, -18.0), (-46.4, -20.0), (-38.6, -20.0), (-38.6, -14.0), (-8.1, -14.0), (-8.1, -17.8), (4.2, -17.8), (4.2, -8.2),
           (9.3, -8.2), (9.3, 4.2), (7.4, 4.2), (7.4, 11.9), (17.8, 11.9), (17.2, 4.6)]
    return {
        'o': [s.ring(out)],
        'p': p,
        'v': 58,
        'g': [
            '....###....',
            '...#####...',
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#########.',
            '###########',
        ],
    }
