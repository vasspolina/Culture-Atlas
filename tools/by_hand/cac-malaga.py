"""CAC Málaga (MUCAC Mayoristas), the former Mercado de Mayoristas, Calle Alemania (Luis Gutiérrez Soto, competition
1937-38, finished 1939; converted into the Centro de Arte Contemporáneo in 2003).

A rationalist market hall on a triangular lot on the east bank of the Guadalmedina: the long straight side faces the
river promenade (Avenida Comandante Benítez), the diagonal side runs along Calle Alemania, the wide end to the south is
a curved front with a low band and a cantilevered canopy, and the narrow north tip is the entrance: a tall plain block
lettered MERCADO DE MAYORISTAS with lower wings and porches either side, and behind it the slender water-tank tower.
Inside the perimeter wings the roof steps up twice over the old hall.

Sources: the OpenStreetMap footprint and parts of way 34475528 ("Antiguo Mercado de Mayoristas", two levels); Esri
World Imagery, on which the outline, the two roof steps and the tower fit; Wikimedia Commons photographs of the north
front ("CAC Malaga.JPG", "CAC Málaga 2013.jpg", the "(CAC) 1/3/5" series), of the river side from across the river,
and of the south-west corner ("Ensanche Centro, Málaga, Spain - panoramio (3).jpg"). No published heights: the entrance
block (about 10.6 m), the wings (7.5 m), the south band (5.5 m) and the porches (4 m) are estimated from the doors in
the frontal photographs; the roof steps (to 10.5 and 13 m) from their shadows on the aerial view; the tower (16 m to
the tank stage, 19.2 m to its top) is OpenStreetMap's, and agrees with the photographs. The tower's position is taken
from the aerial view, about 3 m west of where OpenStreetMap puts it.

`along` runs north up the river side from the south-west corner of the main body; `out` runs east, away from the
river. The north front stands at along 97-99, the curved south front at along 0 (its low band to -7.4).
"""


def draw(h):
    s = h.site(358.6, 36.713609, -4.425582)
    part = h.part
    p = []
    ring = s.ring
    # The perimeter wings round the hall, the north block included, to 7.5 m.
    p.append(part(ring([(0.0, 0.0), (0.2, 14.4), (0.8, 21.6), (4.5, 37.2), (9.2, 49.2), (90.4, 17.9), (89.5, 15.4),
                        (76.9, 20.2), (74.8, 14.1), (73.4, 14.7), (72.4, 9.1), (73.5, 9.0), (73.5, 2.5), (87.0, 2.5),
                        (87.0, 0.0)]), 0, 7.5))
    p.append(part(ring([(73.5, 2.5), (97.4, 2.6), (97.9, 4.8), (97.0, 5.1), (97.8, 9.5), (98.8, 9.6), (99.3, 11.6),
                        (76.9, 20.2), (74.8, 14.1), (73.4, 14.7), (72.4, 9.1), (73.5, 9.0)]), 0, 7.5))
    # The entrance block at the north tip, taller than the wings, about 9 m across.
    p.append(part(ring([(85.0, 2.6), (97.4, 2.6), (98.6, 11.6), (85.0, 11.6)]), 7.5, 10.6))
    # The tower behind it: the tank stage and the narrow top.
    p.append(part(s.box(72.5, 79.0, 6.5, 12.0), 7.5, 16.0))
    p.append(part(s.box(76.0, 79.0, 8.0, 10.6), 16.0, 19.2))
    # The two roof steps over the hall, each about 2.5 m.
    p.append(part(ring([(66.3, 8.0), (8.7, 8.3), (9.2, 17.4), (10.7, 27.1), (14.4, 39.3), (68.3, 18.5)]), 7.5, 10.5))
    p.append(part(ring([(50.0, 13.5), (17.4, 14.2), (18.3, 22.2), (20.2, 30.4), (50.9, 19.1)]), 10.5, 13.0))
    # The curved south front: a low band, its outer edge a cantilevered canopy.
    p.append(part(ring([(0.0, 0.0), (-0.1, 5.7), (-5.2, 5.6), (-5.4, 14.3), (-3.9, 26.0), (-1.0, 37.0), (2.6, 45.7),
                        (6.4, 44.2), (4.5, 37.2), (0.8, 21.6), (0.2, 14.4)]), 0, 5.5))
    p.append(part(ring([(-5.2, 5.6), (-7.2, 5.6), (-7.4, 14.3), (-5.9, 26.5), (-3.0, 37.8), (0.7, 46.9), (7.3, 44.2),
                        (6.4, 44.2), (2.6, 45.7), (-1.0, 37.0), (-3.9, 26.0), (-5.4, 14.3)]), 4.0, 5.5))
    # The porches either side of the entrance, and the canopy along the river side.
    p.append(part(s.box(87.0, 91.9, -0.1, 2.5), 3.5, 4.1))
    p.append(part(ring([(94.0, 13.6), (89.5, 15.4), (90.4, 17.9), (94.9, 16.2)]), 3.5, 4.1))
    p.append(part(s.box(4.0, 86.0, -2.4, 0.0), 3.4, 3.8))
    # The ground it covers, as OpenStreetMap outlines it.
    o = ring([(0.0, 0.0), (-0.1, 5.7), (-7.2, 5.6), (-7.4, 14.3), (-5.9, 26.5), (-3.0, 37.8), (0.7, 46.9), (7.3, 44.2),
              (9.2, 49.2), (94.9, 16.2), (94.0, 13.6), (99.3, 11.6), (98.8, 9.6), (97.8, 9.5), (97.0, 5.1), (97.9, 4.8),
              (97.4, 2.6), (91.9, 2.5), (91.9, -0.1)])
    # Its mark: the north front, the tower over the lettered block, the lower wings and porches either side.
    mark = ['.....##....',
            '....####...',
            '....####...',
            '..#######..',
            '..#.....#..',
            '..#.....#..',
            '###.....###',
            '###.....###',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#']
    # Seen as in the photographs from the plaza at the north tip: the camera looks south-south-east at the entrance
    # front, with the long river side running away on the right.
    return {'o': [o], 'p': p, 'v': 155, 'g': mark}
