"""Laboratorio Arte Alameda, Doctor Mora 7, Mexico City: the church and chapel of the former convent of San Diego (begun
1591; the present neoclassical front is later; Pinacoteca Virreinal from 1964, Laboratorio Arte Alameda since 2000).

A yellow church front at the back of a walled garden: a pedimented stone portal, a heavy cornice, a parapet with a round
medallion, and one tower at the left (south) with a square belfry, an octagonal lantern stage, a small red dome and a
cross. On the left of the garden runs a three-storey range with blind arches; at the street stands a free stone gateway.
Behind the front is the nave with a tiled dome over the crossing, and north of it a wider, lower chapel with a second
dome. Photographs seen: the front from the street and from the garden, the tower and the range (Flickr, set of the
Pinacoteca Virreinal), the domes from below, a dome seen over the Museo Mural Diego Rivera (mexicocity.cdmx.gob.mx);
satellite (Esri World Imagery).

Plan: OpenStreetMap way 276602465 (church, both crossings, rear block), its two mapped domes, way 1300587090 (tower) and
the western 27 m of way 526476163, which the satellite picture shows as the chapel's vault; the separate red-roofed
houses east of that vault are left out. Estimated from the frontal photographs, scaled by the 12 m front: cornice 12.8 m,
parapet 14.3 m, medallion 16.3 m, tower base 16.6 m, belfry 21.1 m, dome 26.3 m, cross 29.3 m. The domes (20 m, lanterns
22 m) come from sight lines in two photographs, about 2 m either way; the chapel (9.5 m) from the nave's shadow on it.
Guesses: the rear block, the length and depth of the side range (and whether all of it is the museum's), the gateway's place.

`along` runs north (bearing 7.1) from the rear block's south-west corner; `out` runs east, to the garden and Doctor Mora.
It shares this frame with the Museo Mural Diego Rivera, which adjoins on the south.
"""


def draw(h):
    s = h.site(7.1, 19.4364558, -99.1469739)
    P = h.part
    church = s.ring([(4.0, 13.8), (6.9, 10.6), (11.0, 10.6), (14.0, 13.8), (14.1, 18.3), (11.0, 21.2), (6.8, 21.2), (4.0, 18.4)])
    chapel = s.ring([(19.0, 13.3), (21.2, 11.3), (25.9, 11.3), (28.1, 13.3), (28.2, 17.5), (25.8, 20.0), (21.2, 20.0), (19.0, 17.6)])
    t, u = 0.55, 45.8                                            # the tower's axis
    f = 8.8                                                      # the front's axis
    return {
        'o': [s.ring([(0, 0), (14.9, 0), (14.9, 11.2), (34, 11.4), (33.6, 48.3), (14.7, 48.3), (2.7, 47.9), (-1.7, 47.9), (-1.7, 76), (-9, 76), (-9, 47.9),
                      (-1.7, 47.9), (-1.7, 41.7), (2.8, 41.6), (2.9, 12.8), (0, 12.8)])],
        'p': [
            P(s.box(0, 14.9, 0, 9.5), 0, 10.5),                         # rear block on Colon
            P(s.box(2.9, 14.9, 9.5, 47.2), 0, 13.4),                     # nave and crossing
            P(church, 13.4, 16.3), P(church, 16.3, 20.2, 3.9, 'dome'),
            P(s.circle(9, 15.9, 1.1, 8), 19.6, 21.4), P(s.circle(9, 15.9, 1.1, 8), 21.4, 22.2, 0.8, 'dome'),
            P(s.box(14.9, 33.8, 20.7, 48), 0, 9.5),                      # chapel
            P(s.box(14.9, 34, 11.3, 20.7), 0, 10.5),                     # its crossing
            P(chapel, 10.5, 15.5), P(chapel, 15.5, 19.8, 4.3, 'dome'),
            P(s.circle(23.6, 15.6, 1, 8), 19.2, 21.2), P(s.circle(23.6, 15.6, 1, 8), 21.2, 22, 0.8, 'dome'),
            # the front
            P(s.box(2.7, 14.9, 47.2, 48.1), 0, 12.6),
            P(s.box(2.3, 15.1, 47.1, 48.7), 12.6, 13.2),
            P(s.box(3.0, 14.6, 47.3, 48), 13.2, 14.0),
            P(s.box(5.2, 12.4, 47.3, 48), 14.0, 14.5),
            P(s.box(f - 0.7, f + 0.7, 47.4, 47.9), 14.5, 16.4),          # the round medallion
            P(s.box(f - 1.1, f + 1.1, 47.4, 47.9), 14.8, 16.0),
            P(s.box(f - 3.2, f - 1.5, 48.1, 49), 0, 7.0),                # portal
            P(s.box(f + 1.5, f + 3.2, 48.1, 49), 0, 7.0),
            P(s.box(f - 1.5, f + 1.5, 48.1, 48.8), 5.0, 7.0),
            P(s.box(f - 3.5, f + 3.5, 48.1, 49.2), 7.0, 7.5),
            P(s.box(f - 2.4, f + 2.4, 48.1, 49.1), 7.5, 8.1),
            P(s.box(f - 1.1, f + 1.1, 48.1, 49.1), 8.1, 8.7),
            # the tower
            P(s.box(t - 2.15, t + 2.15, u - 2.15, u + 2.15), 0, 15.6),
            P(s.box(t - 2.4, t + 2.4, u - 2.4, u + 2.4), 15.6, 16.2),
            P(s.box(t - 1.8, t + 1.8, u - 1.8, u + 1.8), 16.2, 20.6),
            P(s.box(t - 2.2, t + 2.2, u - 2.2, u + 2.2), 20.6, 21.2),
            P(s.circle(t, u, 1.6, 8), 21.2, 24.1),
            P(s.circle(t, u, 1.9, 8), 24.1, 24.5),
            P(s.circle(t, u, 1.6, 8), 24.5, 26.3, 1.8, 'dome'),
            P(s.circle(t, u, 0.4, 8), 26.0, 27.2),
            P(s.box(t - 0.12, t + 0.12, u - 0.12, u + 0.12), 27.2, 29.3),
            P(s.box(t - 0.7, t + 0.7, u - 0.12, u + 0.12), 28.3, 28.55),
            # the side range and the gateway on the street
            P(s.box(-9, -1.7, 48, 76), 0, 12),
            P(s.box(6.2, 7.4, 79, 80.2), 0, 5.2),
            P(s.box(10, 11.2, 79, 80.2), 0, 5.2),
            P(s.box(6.2, 11.2, 79, 80.2), 4.2, 5.5),
        ],
        'v': 290,
        'g': [
            '..#........',
            '.###.......',
            '.###.......',
            '.#.#..##...',
            '.###..##...',
            '.##########',
            '.##########',
            '.###.##.###',
            '.##.####.##',
            '.##.#..#.##',
            '.##.#..#.##',
        ],
    }
