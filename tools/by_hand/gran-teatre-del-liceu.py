"""Gran Teatre del Liceu, Barcelona (Miquel Garriga i Roca and Josep Oriol Mestres, 1845 to 1847; rebuilt by Mestres
after the fire of 1861; rebuilt and enlarged after the fire of 1994 by Ignasi de Sola-Morales with Xavier Fabre and
Lluis Dilme, reopened 1999).

The theatre fills the north end of the triangular block between La Rambla, the Carrer de Sant Pau and the Carrer de
l'Unio. OpenStreetMap splits it in three: the 1999 theatre (way 10426929, named), the old Rambla front at La Rambla 63
(tagged retail) and the Cercle del Liceu at the Sant Pau corner (Wikidata Q11913536); its own model stood the whole
theatre at 6.4 to 19.2 m with no fly tower. Here the three are one outline, taken from those OpenStreetMap corners, and
the volumes come from Esri aerial imagery, the architects' wooden model of 2000 (two photographs on Wikimedia Commons,
from the Rambla and from the Unio corner) and street photographs of the Rambla facade, the Sant Pau corner and the new
building on the Unio corner (Commons). The model shows the arrangement drawn here: a five- and six-storey perimeter
block along the streets, a stepped podium inside it, the horseshoe hall with three roof bands stepping up to the fly
tower, and the fly tower at the Unio end.

Published: hall 33 m long and 27 m wide inside (Viquipedia); fly tower 33 m to the grid and 7 m more to its roof
(Metalocus), so about 41 m above the street here; the old building has a ground floor and four storeys (Arquitectura
Catalana). Estimated from the photographs: the cornices at 21 m, the slate attic of the new building to 25 m, the
podium steps 24 and 26 m, the hall drum 30 m and its roof bands 32.5 to 37.5 m, the clock pediment to 25.5 m.
The hall and fly tower are placed where OpenStreetMap's inner parts put them.

Two frames, both at the pin: `s` runs along La Rambla, `along` from the Sant Pau corner (along = -66) south-east to the
Unio corner (along = 37), `out` south-west into the block from the Rambla front (out = -30). `t` runs with the axis of
the hall, 24 degrees off the Rambla: `along` from the round back of the hall (along = -28) to the back wall of the fly
tower (along = 33), `out` square to it, south-west.
"""
import math


def draw(h):
    s = h.site(146)
    t = h.site(122)
    part = h.part
    p = []

    # The whole block: the old Rambla front and the Cercle to the north, the 1999 building to the south.
    outline = s.ring([(-65.6, -30.5), (-53.6, -30.5), (-31.1, -30.1), (-18.9, -29.9), (36.8, -29.2), (53.3, 22.0),
                      (45.3, 24.4), (30.6, 28.9), (25.2, 30.7), (24.4, 29.2), (6.0, 38.6), (2.0, 40.6),
                      (-3.3, 43.6), (-8.2, 45.9), (-33.6, 12.5), (-37.1, 7.9), (-65.8, -29.5)])
    p.append(part(outline, 0, 21.0))

    # The new building on the Rambla and the Unio: a slate attic set back above the cornice.
    p.append(part(s.ring([(-19, -29.9), (36.8, -29.2), (38.5, -24), (-17, -24)]), 21.0, 25.0, 4.0, 'mansard'))
    p.append(part(s.ring([(36.8, -29.2), (53.3, 22.0), (46.5, 24.0), (31.5, -24)]), 21.0, 25.0, 4.0, 'mansard'))

    # The old front: the clock pediment over the three great arches, and the tiled roof of the foyer behind it.
    p.append(part(s.box(-45.5, -32.5, -30.3, -28.0), 21.0, 25.5, 4.5, 'round'))
    p.append(part(s.box(-47.0, -31.0, -27.0, -13.0), 21.0, 25.0, 4.0, 'hipped'))

    # The stepped podium round the hall and stage.
    # (cut back where the Rambla and the Carrer de Sant Pau cross the hall's axis at a slant)
    p.append(part(t.ring([(-32, -14), (28, -14), (42, -8), (40, 26), (-27, 26), (-32, 5)]), 21.0, 24.0))
    p.append(part(t.ring([(-29.5, -11.5), (28, -11.5), (39, -6), (38, 23.5), (-25, 23.5), (-29.5, 5)]), 24.0, 26.0))

    # The horseshoe hall: a half-round back and straight sides to the proscenium.
    c, r = 5.5, 14.6
    back = [(-13 + r * math.cos(math.radians(a)), c + r * math.sin(math.radians(a))) for a in range(90, 271, 10)]
    hall = t.ring(back + [(6.0, c - r), (6.0, c + r)])
    p.append(part(hall, 0, 30.0))
    # Its roof in three bands, stepping up towards the fly tower.
    p.append(part(t.box(-20, -11, -7.0, 18.0), 30.0, 32.5))
    p.append(part(t.box(-11, -2, -8.0, 19.0), 32.5, 35.0))
    p.append(part(t.box(-2, 6, -8.5, 19.5), 35.0, 37.5))

    # The fly tower over the stage.
    p.append(part(t.box(6.0, 33.4, -7.5, 18.3), 0, 41.0))

    # Its mark: the Rambla front, with the clock pediment, the arcade, the three great windows and the porch arches.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '###########',
            '#..#...#..#',
            '#..#...#..#']
    # The Rambla front faces north-east: the camera looks south-west across the Rambla.
    return {'o': [outline], 'p': p, 'v': 236, 'g': mark}
