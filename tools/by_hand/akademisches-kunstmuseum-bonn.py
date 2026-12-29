"""Akademisches Kunstmuseum, Bonn, on the Hofgarten: built in the 1820s as the university's anatomy to Hermann Friedrich
Waesemann's design, revised by Karl Friedrich Schinkel, with extensions behind it from 1883 and 1907 (University of Bonn, as
reported in search results). A square front building with two gabled wings and a round lantern, and behind it a cross
of low top-lit halls with three taller cross blocks. The university's archaeology institute and its library share it.

Measured: North Rhine-Westphalia's open surface model (0.5 m), terrain model, 20 cm aerial and LoD2 building model
(DENW36AL10009mrQ, DENW36AL10006w0s); the rotunda and front wings follow OpenStreetMap, which fits both better than the state
model does. Heights are above the ground at the front, 59.3 m above the sea: front wings 9 m, lantern 13.8 m at its edge and
15.6 at its peak, halls 8.6, cross blocks 11 to 11.4, rear hall 13.6. The ground at the back is about 0.5 m higher.
Photographs seen: the Hofgarten front straight on and from both sides (Bing image search thumbnails).
The front steps have been taken up for the renovation; they are drawn as older photographs show them, their sizes estimated.
Left out: statues, railings, the finial.

Frame: h.site(219, 50.73182, 7.106187), the record's pin: `along` runs south-west with the front, `out` north-west to the Hofgarten.
"""


def draw(h):
    s = h.site(219, 50.73182, 7.106187)
    F, B = 309, 129

    def lean(pts, base, top, fall, bearing):
        q = h.part(pts, base, top, fall, 'skillion')
        q[5] = bearing
        return q

    P = [
        # Front building.
        h.part(s.box(-12, -4, 10.8, 32.1), 0, 9, 1.6, 'gabled'),
        h.part(s.box(6.7, 14.7, 10.8, 32.1), 0, 9, 1.6, 'gabled'),
        h.part(s.box(-8, 10.7, 15, 26), 0, 9),
        lean(s.box(-8, -4, 26, 30.4), 0, 9, 1.5, F),
        lean(s.box(-4, 6.7, 26, 30.4), 0, 9, 1.5, F),
        lean(s.box(6.7, 10.7, 26, 30.4), 0, 9, 1.5, F),
        lean(s.box(-8, 10.7, 10.8, 15), 0, 9, 1.7, B),
        h.part(s.circle(1.35, 21.4, 5.9), 9, 13.2),
        h.part(s.circle(1.35, 21.4, 6.5), 13.2, 15.6, 1.8, 'cone'),
        # Front steps.
        h.part(s.box(-4, 6.7, 30.4, 32.1), 0, 2.7),
        lean(s.box(-3.8, -.7, 32.1, 36.6), 0, 2.7, 2.3, F),
        lean(s.box(3.4, 6.5, 32.1, 36.6), 0, 2.7, 2.3, F),
        h.part(s.box(-5, 7.7, 36.6, 38.4), 0, .4),
        # Halls behind.
        h.part(s.box(-4.5, 7.1, 5.4, 10.8), 0, 7.1),
        h.part(s.box(-21.9, -4.4, -8, .5), 0, 8.6),
        h.part(s.box(7.1, 24.6, -8, .5), 0, 8.6),
        lean(s.box(-21.9, -4.4, .5, 5.4), 0, 8.6, .7, F),
        lean(s.box(7.1, 24.6, .5, 5.4), 0, 8.6, .7, F),
        h.part(s.box(-4.4, 7.1, -11.6, 5.7), 0, 11.2, 1.8, 'gabled'),
        h.part(s.box(-31.3, -21.9, -12.6, 5.9), 0, 11, 1.8, 'gabled'),
        h.part(s.box(24.6, 34.2, -12.6, 5.9), 0, 11, 1.8, 'gabled'),
        h.part(s.box(-8.3, -4.4, -11.6, -8), 0, 4),
        h.part(s.box(7.1, 10.9, -11.6, -8), 0, 4),
        # Rear hall and what joins it.
        h.part(s.box(-4.5, 7, -18.4, -11.6), 0, 11.4),
        h.part(s.box(-8.6, -4.5, -18.4, -11.6), 0, 9.4),
        h.part(s.box(7, 11.2, -18.4, -11.6), 0, 9.4),
        lean(s.box(-6, 1.3, -30.3, -18.4), 0, 13.6, 2.3, 39),
        lean(s.box(1.3, 8.6, -30.3, -18.4), 0, 13.6, 2.3, 219),
        h.part(s.box(-12.4, .9, -29.4, -18.4), 0, 10.7, 1.5, 'hipped'),
        h.part(s.box(1.7, 15, -29.4, -18.4), 0, 10.7, 1.5, 'hipped'),
    ]
    o = s.ring([(-12, 32.1), (-12, 10.8), (-4.5, 10.8), (-4.5, 5.4), (-21.9, 5.4), (-21.9, 5.9), (-31.3, 5.9), (-31.3, -12.6), (-21.9, -12.6),
                (-21.9, -8), (-8.3, -8), (-8.6, -18.4), (-12.4, -18.4), (-12.4, -29.4), (-6, -29.4), (-6, -30.3), (8.6, -30.3), (8.6, -29.4), (15, -29.4),
                (15, -18.4), (11.2, -18.4), (10.9, -8), (24.6, -8), (24.6, -12.6), (34.2, -12.6), (34.2, 5.9), (24.6, 5.9), (24.6, 5.4), (7.1, 5.4),
                (7.1, 10.8), (14.7, 10.8), (14.7, 32.1), (7.7, 32.1), (7.7, 38.4), (-5, 38.4), (-5, 32.1)])
    return {
        'o': [o],
        'p': P,
        'v': 143,
        'g': ['....###....',
              '...#####...',
              '...#.#.#...',
              '...#####...',
              '.#.#####.#.',
              '###########',
              '#.##.#.##.#',
              '#.##.#.##.#',
              '###########',
              '#.#######.#'],
    }
