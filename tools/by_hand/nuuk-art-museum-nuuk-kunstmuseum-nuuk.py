"""Nuuk Art Museum (Nuuk Kunstmuseum), Kissarneqqortuunnguaq 5, Nuuk.

The former Adventist church: a timber hall clad in green boards under a dark pitched roof, its gable to the street,
with a slim green spire on the ridge. Lower timber houses with dormers stand joined to it on the south, and a taller
gabled hall for changing exhibitions on the north. The museum opened in 2005, given by Svend and Helene Junge
Pedersen (Danish Wikipedia gives about 600 m2).

Sources: the OpenStreetMap outline (way 253675197, named Nuuk Kunstmuseum, source=survey), used as it is, and the
Wikimedia Commons photograph "Nuuk kunstmuseum.jpg", taken from the street on the east side. No dimensions are
published: every height is estimated from that photograph against storeys and doors. Church walls 5.5 m, ridge
10.5 m; spire about 17.5 m; north hall walls 7.5 m, ridge 13 m; the houses 5 m at the eaves (on a raised base), 9.5 m
at the ridge.

Frame: `along` runs north-north-east (bearing 21) along the street front, `out` runs east-south-east toward the
street (Kissarneqqortuunnguaq, about 20 m out). The camera looks west-north-west from the street, as in the photo.
"""


def draw(h):
    s = h.site(21)
    o = s.ring([(18.0, -4.6), (9.7, -4.5), (9.7, 1.6), (8.1, 1.6), (8.0, -3.4), (1.0, -3.4), (1.0, -9.0),
                (-9.3, -9.0), (-9.3, -3.5), (-17.9, -3.4), (-17.8, 4.3), (-9.1, 4.2), (-9.1, 6.6), (0.2, 6.6),
                (0.2, 9.0), (18.1, 8.9)])
    P = h.part

    def dormer(ring):
        q = P(ring, 5, 7.8, 1.6, 'gabled')
        q[6] = 1   # ridge square to the roof it sits on, gable to the street
        return q

    p = [
        # South house: ridge with the street, dormers to the front.
        P(s.box(-17.9, -9.1, -3.4, 4.3), 0, 9.5, 4.5, 'gabled'),
        dormer(s.box(-15.5, -11.5, 1.8, 4.0)),
        # Middle house, ridge with the street, its back part lower.
        P(s.box(-9.3, 1.0, -3.0, 6.6), 0, 9.5, 4.5, 'gabled'),
        P(s.box(-9.3, 1.0, -9.0, -3.0), 0, 7.5, 3, 'gabled'),
        dormer(s.box(-6.0, -1.0, 4.0, 6.2)),
        # The church: gable to the street.
        P(s.box(0.2, 9.0, -3.4, 8.9), 0, 10.5, 5, 'gabled'),
        # Its spire on the ridge toward the back: square base and a tall pyramid.
        P(s.box(3.7, 5.5, -2.0, -0.2), 9, 12, 0, 'flat'),
        P(s.box(3.7, 5.5, -2.0, -0.2), 12, 17.5, 5.5, 'pyramidal'),
        # North hall for changing exhibitions, taller, gable to the street, a skylight on its ridge.
        P(s.box(9.0, 18.1, -4.6, 8.9), 0, 13, 5.5, 'gabled'),
        P(s.box(12.8, 14.3, -2.5, 6.5), 12.2, 13.4, 0, 'flat'),
    ]
    g = [
        '.....#.....',
        '.....#.....',
        '.....#..#..',
        '....###.##.',
        '...####.###',
        '#.######.##',
        '###########',
        '###########',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 291, 'g': g}
