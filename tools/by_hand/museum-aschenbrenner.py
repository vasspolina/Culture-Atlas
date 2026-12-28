"""Museum Aschenbrenner, Loisachstrasse 44, Garmisch-Partenkirchen: the former home of Marianne Aschenbrenner, a chalet
with a wide gable to the street and the river, and behind it a square new wing for the nativity scenes, opened in July
2006 (pages about the museum and its nativity collection).

Sources seen: two photographs of the street front, one with the east side and the new wing, one with the west side; Esri's
aerial, which shows the two broad roof dormers and the glass lantern on the wing.

Measured (state LoD2 model, basemap.de; OpenStreetMap outline of the roof): the chalet's roof 16.4 x 19.1 m, ridge 11.2 m;
the dormers' ridges 10.2 m; the wing 11.2 x 11.1 m, eaves 7.6 m, tip of the roof 10.7 m. Estimated from the photographs:
the heights and depths of the balconies, the timber bay on the east side, how far the roof stands out, and the size of the
corner bay under the balcony. Estimated from the aerial: the lantern, 4.6 m square. The low link between the two houses
is only known from the state model.

`along` runs east-north-east (bearing 63.3) along the street front, `out` runs south-south-east to the street and the
river Loisach. The pin stands on the chalet.
"""


def draw(h):
    s = h.site(63.3, 47.495333333, 11.085591666)
    part, box = h.part, s.box
    a0, a1, o0, o1 = -6.9, 5.7, -8.0, 7.3
    p = [
        part(box(a0, a1, o0, o1), 0, 8.0),
        # The big roof, standing out on all sides.
        part(box(-8.2, 8.2, -9.5, 9.6), 7.45, 11.2, 3.75, 'gabled'),
        # The broad dormers, one on each slope.
        part(box(-7.4, -2.2, -4.2, 2.1), 8.0, 10.2, .7, 'gabled'),
        part(box(1.8, 6.6, -5.2, 2.2), 8.0, 10.2, .7, 'gabled'),
        # The balcony round three sides, and the upper one in the gable.
        part(box(a0 - 1.2, a1 + 1.3, o1, 8.7), 2.9, 4.0),
        part(box(a1, a1 + 1.3, -6.0, o1), 2.9, 4.0),
        part(box(a0 - 1.2, a0, -6.0, o1), 2.9, 4.0),
        part(box(-4.6, 3.4, o1, 8.6), 5.6, 6.7),
        # The timber bay on the east side and the bay under the balcony's west corner.
        part(box(a1, a1 + 1.3, 2.6, 6.4), 4.0, 7.6),
        part(s.ring([(-7.9, 5.0), (a0, 5.0), (a0, o1), (-5.2, o1), (-5.2, 8.1), (-7.0, 8.1), (-7.9, 7.2)]), 0, 2.9),
        # The link and the new wing with its lantern.
        part(box(a0, 1.9, -14.2, o0), 0, 4.5),
        part(box(a0, 1.9, -14.2, o0), 4.5, 7.5, 3.0, 'skillion'),
        part(box(-2.3, 8.9, -25.2, -14.1), 0, 7.4),
        part(box(-2.9, 9.5, -25.8, -13.5), 7.4, 10.7, 3.3, 'pyramidal'),
        part(box(1.0, 5.6, -22.0, -17.4), 9.0, 10.9),
    ]
    p[2][5] = p[3][5] = 153.3
    p[11][5] = 243.3
    return {
        'o': [s.ring([(a0, -14.2), (-2.3, -14.2), (-2.3, -25.2), (8.9, -25.2), (8.9, -14.1), (1.9, -14.1), (1.9, o0),
                      (a1, o0), (a1, o1), (a0, o1)])],
        'p': p,
        'v': 303,
        'g': [
            ".....#.....",
            "...#####...",
            ".#########.",
            "###########",
            ".#.......#.",
            ".#.#####.#.",
            ".#.......#.",
            "###########",
            ".#.##.##.#.",
            ".#########.",
        ],
    }
