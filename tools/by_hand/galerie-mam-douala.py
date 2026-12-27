"""Galerie MAM, rue Tobie Kuoh, Bonanjo, Douala.

A long low wing in white tiles beside a lawn, on the corner of the street. Its garden front bends in and out: a square block with
a big corner window, a hollow curve of glass behind palms, a bulging hall under an overhanging roof, and a low flat shelter
at the street end. (300 m2: the gallery's page.)

Measured: the winding garden front from OpenStreetMap (the east side of way 299550542), which fits the gallery's own photograph
of it bend for bend. The line where the gallery ends and the taller house behind it begins is taken from Esri's aerial view.
Estimated from one photograph: block 4.7 m, glass 4.4 m, hall 5.3 m, shelter 3.1 m.
Seen: the garden front from its south end, the rooms, the aerial view. Not seen: the street front. Left out: the higher house
with a pool behind, which the map joins to this wing and no source gives to the gallery.

`along` runs east and `out` runs south (bearing 90); the origin is the pin.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):                      # (east, north)
        return s.ring([(x, -y) for x, y in pts])
    south = [(-7.1, -23.4), (3.4, -24.4), (5.3, -20.8), (4.5, -20.7), (3.8, -20.3), (3.3, -19.6), (3.0, -18.7), (1.9, -18.6), (2.0, -17.7),
             (2.6, -17.8), (2.9, -13.9), (1.1, -13.7), (0.9, -12.7), (0.4, -12.0), (-0.6, -11.5), (-1.4, -11.7), (-6.9, -11.7), (-7.8, -18.3)]
    glass = [(-6.9, -11.7), (-1.4, -11.7), (-0.7, -6.3), (-0.2, -5.1), (0.4, -4.4), (1.5, -3.8), (-5.8, -3.8)]
    hall = [(-5.8, -3.8), (1.5, -3.8), (3.8, -4.1), (4.2, 1.1), (3.7, 4.3), (3.1, 7.0), (2.3, 7.3), (-5.0, 7.3), (-5.4, -0.7)]
    roof = [(-5.8, -4.0), (1.5, -4.6), (4.5, -5.0), (5.1, 1.1), (4.6, 4.6), (3.8, 7.6), (-5.0, 7.9), (-5.4, -0.7)]
    link = [(-5.0, 7.3), (2.3, 7.3), (2.1, 8.5), (2.5, 9.5), (3.1, 10.2), (4.0, 10.6), (-4.4, 10.6)]
    shelter = [(-4.4, 10.6), (4.8, 10.6), (5.4, 16.1), (-3.6, 17.3)]
    p = [
        part(ring(south), 0, 4.7),
        # The parapet's rim and the step below the corner window.
        part(ring([(2.0, -17.7), (2.6, -17.8), (2.9, -13.9), (1.1, -13.7), (0.9, -12.7), (-6.9, -12.4), (-7.6, -17.7)]), 4.7, 5.0),
        part(ring([(2.7, -17.4), (3.5, -17.4), (3.7, -13.3), (1.2, -13.0), (1.1, -13.7), (2.9, -13.9)]), 0, 0.3),
        part(ring(glass), 0, 4.2),
        part(ring([(-6.9, -11.7), (-1.0, -12.0), (-0.3, -6.4), (0.2, -5.4), (1.6, -4.3), (-5.8, -3.8)]), 4.2, 4.5),
        part(ring(hall), 0, 5.0),
        part(ring(roof), 5.0, 5.35),
        part(ring(link), 0, 3.6),
        part(ring(shelter), 2.8, 3.15),
        part(ring([(-4.4, 10.6), (1.4, 10.6), (1.9, 15.4), (-3.8, 16.2)]), 0, 2.8),
    ]
    # The mullions of the curved glass, and the shelter's two posts.
    for x, y in ((-1.2, -10.3), (-1.0, -8.9), (-0.8, -7.5), (-0.5, -6.1), (0.1, -4.9)):
        p.append(part(ring([(x, y), (x + 0.2, y), (x + 0.2, y + 0.2), (x, y + 0.2)]), 0, 4.2))
    for x, y in ((4.4, 11.0), (4.9, 15.5)):
        p.append(part(ring([(x, y), (x + 0.25, y), (x + 0.25, y + 0.25), (x, y + 0.25)]), 0, 2.8))
    outline = ring([(-7.1, -23.4), (3.4, -24.4), (5.3, -20.8), (3.3, -19.6), (2.0, -17.7), (2.6, -17.8), (2.9, -13.9), (1.1, -13.7), (0.4, -12.0),
                    (-1.4, -11.7), (-0.7, -6.3), (1.5, -3.8), (3.8, -4.1), (4.2, 1.1), (3.1, 7.0), (2.1, 8.5), (3.1, 10.2), (4.8, 10.6),
                    (5.4, 16.1), (-3.6, 17.3), (-5.0, 7.3), (-5.4, -0.7), (-7.8, -18.3)])
    # Its mark: the tiled block with its window, the palm-hidden glass, the hall under its roof.
    mark = ['#####......',
            '#.#.#.#####',
            '#####..###.',
            '#...##.#.#.',
            '#.#.##.###.',
            '#...##.#.#.',
            '###########']
    # From across the side street: the camera looks north-west along the garden front.
    return {'o': [outline], 'p': p, 'v': 318, 'g': mark}
