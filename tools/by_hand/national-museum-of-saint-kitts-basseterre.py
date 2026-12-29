"""National Museum of Saint Kitts: the Old Treasury Building, Bay Road, Basseterre.

A long two-storey range of dark stone with pale dressings, an arched passage running through the middle under a pediment on
each side, and a small white dome with a lantern over it. From Flickr photographs of the south front across the square, of
that front from an angle, of the north front with its iron gallery, and from the street to the side; from Esri World
Imagery for the roofs. The outline is OpenStreetMap's (36.8 by 12.5 m), which fits the imagery. Heights are measured off
the photographs, scaled by that length: cornice about 9.4 m, pediments 12.3 m, dome 15.2 m, lantern 17.4 m. How far the
middle and the gallery step out or in (about 1.4 m each) and the low roofs behind the parapet are estimates.
The museum moved out in 2023 for the restoration of this building; it is drawn as it stands.
`along` runs west to east; `out` runs south, to the square and the sea. The middle of the frame is the building's.
"""


def draw(h):
    s = h.site(83.6, 17.2945525, -62.7236882)
    p = []
    L, D, B, F = 18.4, 6.25, 5.2, 7.6

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    def drum(r, z0, z1, roof=0, shape='', n=24):
        p.append(h.part(s.circle(0, 0, r, n), z0, z1, roof, shape))

    for n in (-1, 1):
        def side(a0, a1, *rest):
            box(min(n * a0, n * a1), max(n * a0, n * a1), *rest)
        # The wings: a full-depth end pavilion, and between it and the middle a wall set back behind the north gallery.
        side(11.6, L, -D, D, 0, 9.0)
        side(B, 11.6, -4.8, D, 0, 9.0)
        side(11.5, L + 0.2, -D - 0.2, D + 0.2, 9.0, 9.4)
        side(B, 11.6, -4.9, D + 0.2, 9.0, 9.4)
        side(B + 0.3, L - 0.8, -4.0, D - 0.8, 9.4, 10.1, 0.7, 'hipped')
        # the string course on the square
        side(B, L + 0.12, D, D + 0.12, 4.5, 4.8)
        # The iron gallery on the north side: floor, posts, awning.
        side(B, 11.6, -D, -4.8, 4.3, 4.5)
        side(B, 11.6, -D, -D + 0.08, 4.5, 5.4)
        side(B, 11.6, -D - 0.1, -4.8, 8.4, 8.6)
        for a in (7.3, 9.4):
            side(a, a + 0.12, -D, -D + 0.12, 0, 8.4)
        # The middle: the piers either side of the passage, its arch stepped.
        side(1.85, B, -F, F, 0, 3.6)
        side(1.45, 1.85, -F, F, 2.6, 3.6)
        side(0.9, 1.45, -F, F, 3.15, 3.6)
    box(-B, B, -F, F, 3.6, 9.4)
    # The pedimented roof over it, a gable to each side.
    box(-B - 0.25, B + 0.25, -F - 0.25, F + 0.25, 9.4, 12.3, 2.6, 'gabled')
    # The dome on its red ring, the lantern, the finial.
    drum(2.7, 10.5, 12.7)
    drum(2.45, 12.7, 15.2, 2.4, 'dome')
    drum(0.65, 15.0, 16.7, n=10)
    drum(0.85, 16.7, 17.4, 0.6, 'dome', 12)
    drum(0.08, 17.3, 18.4, n=6)
    # The chimneys that show over the parapet.
    for a in (-13.0, -7.8, 15.4):
        box(a - 0.45, a + 0.45, -1.4, -0.6, 9.4, 10.9)
    # The south front: dome, pediment, arch.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.###.###.#',
            '####...####',
            '####...####']
    o = [s.ring([(-L, -D), (-B, -D), (-B, -F), (B, -F), (B, -D), (L, -D), (L, D), (B, D), (B, F), (-B, F), (-B, D), (-L, D)])]
    return {'o': o, 'p': p, 'v': 354, 'g': mark}
