"""Capitol Lichtspieltheater, Alleenstrasse 24, Schwenningen: the cinema of 1927, one long hall behind a windowless
street front with a stepped parapet, a three-sided bay over the entrance and the entrance block in front of it.

Sources: OpenStreetMap way 257231339 for the outline; the state's LoD2 building model and 1 m surface model of
Baden-Wuerttemberg, and its aerial; photographs of the front (stadtfuehrer-vs.de, kino-im-capitol.de) in the record's
folder.

Measured above the pavement (1.5 m above the reader's zero): ridge of the hall 12.5 m, its eaves 10.3; raised middle of
the parapet 13.2, its shoulders 11.7; flat roof at the back 8.5, the raised piece on it 9.7. Read from the
photographs against the parapet: top of the bay 9.8 m, top of the entrance block 6.0, and the widths of both; they stand
about 0.8 m and 1.3 m in front of the wall. No photograph shows the back: its steps come from the aerial and the heights.

`along` runs north-east with the street front (bearing 39.5); `out` runs south-east, to the Alleenstrasse.
"""


def plane(h, s, pts, low, high, fall):
    """A roof plane over a piece of ground: `low` to `high` metres, falling towards the compass bearing `fall`."""
    q = h.part(s.ring(pts), 0, high, round(high - low, 2), "skillion")
    q[5] = fall % 360
    return q


def draw(h):
    s = h.site(39.5, 48.06028, 8.52872)
    W, E = 219.5, 39.5
    parts = [
        plane(h, s, [(-7.9, -13.5), (1.8, -13.5), (2.0, 21.2), (-7.6, 21.2)], 10.3, 12.5, W),
        plane(h, s, [(1.8, -13.5), (11.0, -13.5), (11.5, 21.2), (2.0, 21.2)], 10.3, 12.5, E),
        plane(h, s, [(4.8, -17.5), (10.9, -17.5), (11.0, -13.5), (4.8, -13.5)], 10.4, 11.8, E),
        h.part(s.ring([(-8.1, -21.7), (10.9, -21.8), (10.9, -17.5), (4.8, -17.5), (4.8, -13.5), (-7.9, -13.5)]), 0, 8.5),
        h.part(s.box(-3.4, 4.4, -16.2, -13.5), 0, 9.7),
        h.part(s.box(-7.6, 11.6, 21.2, 21.9), 0, 11.7),
        h.part(s.box(-5.2, 9.1, 21.2, 21.9), 11.7, 13.2),
        h.part(s.ring([(-1.8, 21.9), (4.6, 21.9), (3.2, 22.7), (-0.4, 22.7)]), 6.0, 9.8),
        h.part(s.box(-2.1, 4.8, 21.9, 23.2), 0, 6.0),
    ]
    ring = [(-8.1, -21.7), (10.9, -21.8), (11.6, 21.9), (4.8, 21.9), (4.8, 23.2), (-2.1, 23.2), (-2.1, 21.9), (-7.6, 21.9)]
    return {'o': [s.ring(ring)], 'p': parts, 'v': 309.5,
            'g': ['.#########.', '###########', '####...####', '###.###.###', '####...####', '###########', '###.#.#.###', '###.#.#.###']}
