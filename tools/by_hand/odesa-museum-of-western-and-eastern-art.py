"""Odesa Museum of Western and Eastern Art, in the Abaza palace, Pushkinska (Italiiska) 9, Odesa (L. Otton,
1856-58: Wikipedia).

A two-storey palace round a court, on a street corner. Its corner is cut off, and a glazed bay hangs from the cut on
the upper floor. A raised attic and a small round-topped gable stand over the corner, over the entrance in the middle of
the long front and over the side entrance; a small roof runs back from each gable to the main ridge.

Sources: OpenStreetMap (way 38187423): its size agrees with Esri's aerial, whose roofs lean 4 m; pictures from the
street (tonkosti.ru, photo.i.ua, igotoworld.com, jigidi.com) and a flattened one of the whole front (sky-post.odesa.ua).
Heights, no survey: solved from those five together on the outline, above the pavement at the corner, to about 0.7 m:
cornice 16, attic 17.4, gables 20.2. The side street falls about 1.5 m to the east, which is not drawn.
Estimated: the main ridge 19.5 (the gables' roofs meet it), the wing on the north side of the court 15, the bay's depth.
Left out: balconies, the canopy, columns against the walls, the curved gables beside the corner.

`along` runs south (bearing 186.7) down the long front, `out` runs west, to the street.
"""


def draw(h):
    s = h.site(186.7, 46.48266, 30.74327)
    P = lambda pts, b, t, r=0, k='': h.part(s.ring(pts), b, t, r, k)
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': h.part(s.box(a0, a1, o0, o1), b, t, r, k)
    # a point on the cut corner's own axis: f outwards from the middle of the cut, w across it
    n = 0.7071
    K = lambda f, w: (22.25 + n * f + n * w, 10.95 + n * f - n * w)
    cut = [(20.3, 12.9), (24.2, 9.0)]
    p = [
        # front wing, side wing, corner
        B(-24.8, 14.6, -9.5, 12.9, 0, 16),
        B(5.1, 23.8, -33.5, 1.7, 0, 16),
        P([(5.1, -9.5), (24.2, -9.5), cut[1], cut[0], (5.1, 12.9)], 0, 16),
        B(-24.8, 14.6, -9.5, 12.9, 16, 19.5, 3.5, 'gabled'),
        B(5.1, 24.1, -33.5, 1.7, 16, 19.5, 3.5, 'gabled'),
        P([(5.1, -9.5), (24.2, -9.5), cut[1], cut[0], (5.1, 12.9)], 16, 19.5, 3.5, 'pyramidal'),
        # wing on the north side of the court
        P([(-24.8, -9.5), (-18.8, -9.5), (-18.8, -16.2), (-15.7, -16.3), (-15.7, -26.8), (-18.7, -26.9), (-18.7, -32.7), (-24.8, -32.7)], 0, 15),
        # entrance in the middle of the front: section, attic, gable and its roof
        B(-8.3, 5.4, 12.0, 13.5, 0, 17.1),
        B(-3.8, 0.9, 12.4, 13.3, 17.1, 20.2, 0.9, 'round'),
        B(-3.7, 0.8, 1.7, 12.4, 16, 19.7, 2.0, 'gabled'),
        # side entrance
        B(22.6, 24.7, -19, -9, 0, 17.1),
        B(23.6, 24.5, -16.3, -11.7, 17.1, 20.2, 0.9, 'round'),
        B(14.6, 23.6, -16.2, -11.8, 16, 19.7, 2.0, 'gabled'),
        # corner: attic, gable and its roof
        P([K(0, -2.75), K(0, 2.75), K(-1.2, 3.9), K(-1.2, -3.9)], 16, 17.4),
        P([K(-0.1, -2.2), K(-0.1, 2.2), K(-1.0, 2.2), K(-1.0, -2.2)], 17.4, 20.2, 0.9, 'round'),
        P([K(-1.0, -2.1), K(-1.0, 2.1), K(-11.5, 2.1), K(-11.5, -2.1)], 16, 19.7, 2.0, 'gabled'),
        # hanging bay, on its tapering foot
        P([K(-0.1, -2.5), K(-0.1, 2.5), K(1.2, 2.2), K(2.0, 1.2), K(2.0, -1.2), K(1.2, -2.2)], 7.8, 14.8),
        P([K(-0.1, -1.7), K(-0.1, 1.7), K(1.0, 1.4), K(1.0, -1.4)], 6.4, 7.8),
        P([K(-0.1, -0.8), K(-0.1, 0.8), K(0.6, 0.7), K(0.6, -0.7)], 0, 6.4),
    ]
    for q in p:
        if q[4] == 'round':
            q[6] = 1     # the round tops face the street: their crowns run through the wall, not along it
    o = [(-24.8, 12.9), (-8.3, 12.9), (-8.3, 13.5), (5.4, 13.5), (5.4, 12.9), cut[0], cut[1], (24.2, -9), (24.7, -9), (24.7, -19), (23.8, -19), (23.8, -33.5), (5.1, -33.5), (5.1, -9.5),
         (-18.8, -9.5), (-18.8, -16.2), (-15.7, -16.3), (-15.7, -26.8), (-18.7, -26.9), (-18.7, -32.7), (-24.8, -32.7)]
    return {'o': [s.ring(o)], 'p': p, 'v': 52, 'g': [
        '.....#.....',
        '....###....',
        '...#####...',
        '###########',
        '#.##.#.##.#',
        '#.##.#.##.#',
        '###########',
        '#.##.#.##.#',
        '#.#######.#',
        '###########']}
