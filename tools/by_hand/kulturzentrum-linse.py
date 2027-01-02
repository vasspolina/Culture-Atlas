"""Kulturzentrum Linse, Liebfrauenstrasse 58, Weingarten: the old house with the former Welfentheater cinema, and the
extension finished in 2000 with the small hall, an oval drum clad in dark boards, and a curved glass foyer between the two
(years: kulturzentrum-linse.de).

Sources: OpenStreetMap way 216242551 (number 58) for the outline; the 1 m surface model, LoD2 model and aerial of
Baden-Wuerttemberg; photographs in the record's folder: the street side (agkino.de, kulturzentrum-linse.de), an aerial
from the street (solmotion.de), the wall with the Welfentheater lettering.

Measured above the pavement at the door (0.3 m above the reader's zero): ridge of the old house 12.0 m, its street eaves
7.8, its dormers 9.6, the flat band of dormers at the back 9.8; oval hall 6.9 m at the tip falling to 6.0 at the foyer;
foyer 5.7; planted roof behind it 5.9; lower roof behind the house 3.3 to 4.0; gabled wing at the back 8.9; terrace at
the far end 6.7; rounded ground-floor bay on the street 3.3.

`along` runs south-south-east with the ridge of the old house (bearing 157.5); `out` runs west-south-west, to the street.
"""


def plane(h, s, pts, low, high, fall):
    """A roof plane over a piece of ground: `low` to `high` metres, falling towards the compass bearing `fall`."""
    q = h.part(s.ring(pts), 0, high, round(high - low, 2), "skillion")
    q[5] = fall % 360
    return q


def draw(h):
    s = h.site(157.5, 47.80446, 9.63699)
    N, S, W, E = 337.5, 157.5, 247.5, 67.5
    oval = [(-26.0, -6.2), (-25.8, -7.7), (-25.0, -9.4), (-23.9, -10.7), (-22.4, -11.5), (-20.7, -11.7), (-18.4, -11.3),
            (-15.6, -10.5), (-13.2, -9.2), (-11.8, -7.7), (-11.4, -6.3), (-11.9, -4.9), (-13.4, -3.4), (-16.2, -2.0),
            (-18.8, -1.1), (-21.1, -0.8), (-22.7, -1.2), (-24.2, -2.1), (-25.2, -3.5), (-25.8, -4.8)]
    foyer = [(-16.2, -2.0), (-15.6, -1.4), (-14.9, -0.5), (-14.0, 0.3), (-12.9, 0.7), (-11.0, 0.9), (-11.3, -3.4), (-13.4, -3.4)]
    parts = [
        plane(h, s, oval, 6.0, 6.9, S),
        h.part(s.ring(foyer), 0, 5.7),
        h.part(s.ring([(-15.6, -10.5), (-0.8, -11.9), (-0.8, -3.8), (-11.3, -3.4), (-13.4, -3.4), (-11.4, -6.3)]), 0, 5.9),
        plane(h, s, [(-0.8, -11.9), (9.2, -10.6), (9.2, -4.1), (-0.8, -3.8)], 3.3, 4.0, E),
        plane(h, s, [(9.2, -10.2), (12.9, -10.0), (12.3, -4.1), (9.2, -4.1)], 6.3, 8.9, N),
        plane(h, s, [(12.9, -10.0), (15.5, -9.6), (16.3, -4.5), (12.3, -4.1)], 6.3, 8.9, S),
        h.part(s.ring([(12.3, -4.1), (15.1, -4.4), (19.6, 4.8), (12.8, 5.4)]), 0, 6.7),
        plane(h, s, [(-11.0, 2.6), (12.6, 1.2), (12.8, 5.4), (-10.4, 7.3)], 7.8, 12.0, W + 3.5),
        plane(h, s, [(-11.3, -3.4), (12.3, -4.1), (12.6, 1.2), (-11.0, 2.6)], 7.4, 12.0, E + 3.5),
        h.part(s.ring([(-8.2, -3.5), (12.2, -4.1), (12.4, -1.2), (-8.1, -0.4)]), 0, 9.8),
        h.part(s.ring([(-6.9, 6.9), (0.5, 6.3), (0.7, 9.5), (-4.9, 10.0), (-6.2, 9.4), (-6.8, 8.3)]), 0, 3.3),
    ]
    for a in (-8.7, -5.6, -2.4, 1.5, 5.4, 9.0):
        o = 6.4 - 0.08 * (a + 10.4)
        parts.append(h.part(s.box(a - 1.25, a + 1.25, o - 2.1, o + 0.2), 7.6, 9.6))
    ring = oval[:7] + [(-15.6, -10.5), (-0.8, -11.9), (9.2, -10.6), (15.5, -9.6), (16.3, -4.5), (15.1, -4.4), (19.6, 4.8),
                       (0.5, 6.3), (0.7, 9.5), (-4.9, 10.0), (-6.2, 9.4), (-6.9, 6.9), (-10.4, 7.3), (-11.0, 0.9)] + foyer[4::-1] + oval[14:]
    return {'o': [s.ring(ring)], 'p': parts, 'v': 75,
            'g': ['........#..', '.......###.', '......#####', '.####.#####', '###########', '#####.#.#.#', '#####.#.###', '#####.#.###']}
