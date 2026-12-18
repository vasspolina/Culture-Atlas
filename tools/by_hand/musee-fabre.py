"""Musee Fabre, Montpellier (Jesuit college, late 17th century; Hotel de Massilian, 18th century, museum since 1828;
Galerie des Colonnes, 1875 to 1878; restructured and enlarged 2003 to 2007 by Brochet-Lajus-Pueyo with Emmanuel Nebout).

OpenStreetMap names only part of the museum, the old college, and gives it one height of 23 m; the other buildings
of the museum are mapped without its name. The museum fills the block between the Esplanade Charles-de-Gaulle
(Boulevard Bonne Nouvelle) to the east, the rue du College to the west, the church of Notre-Dame-des-Tables to the
north and the rue Montpellieret to the south. It is drawn from three things: the IGN BD TOPO footprints and heights
(college 21.6 m, Massilian and gallery block 15.7 m, the flat building on the rue du College 13.3 m), the IGN
orthophoto (wings, courts, ridge lines, the atrium's glass roof, the skylights of the galleries), and photographs of
the college's east front across the entrance court (Wikimedia Commons, 2006 to 2025) and of the Galerie des Colonnes
on the Esplanade. The CAUE de l'Herault's account (2010) names the courts: the college stands round the cour Bazille,
the hall lies under it, the entrance court with Buren's mosaic opens to the Esplanade, and the cour Bourdon, west of
the college, roofs the temporary exhibition hall with strips of glass; the old cour de Massilian is now the glazed
atrium.

Published: the footprints and the BD TOPO heights above. Estimated from the photographs: the college's cornice at
19 m (four storeys), its central attic pavilion to 23.5 m and its pediment to 26.5 m, the hipped tile roofs (3 to
4.5 m), the strip of building south of the cour Bourdon (14 m walls). Footprints are in metres east (x) and north (y)
of the pin; the college's front runs 5 degrees east of north, so its own frame has `along` running north up the front
and `out` running east, out of it, towards the Esplanade (the front stands at out = 7).
"""

# BD TOPO footprints, metres east and north of the pin.
COLLEGE = [(-38.8, -21.9), (-42.1, -21.7), (-46.0, -21.2), (-56.5, -20.2), (-59.0, -20.0), (-59.0, -14.5),
           (-70.6, -13.3), (-70.2, -9.7), (-57.4, -10.8), (-45.2, -11.6), (-34.8, -12.3), (-34.3, -4.3), (-33.6, -4.4),
           (-33.1, 2.5), (-32.3, 9.8), (-32.9, 9.9), (-32.3, 18.1), (-26.3, 17.2), (-25.8, 22.0), (-17.9, 21.4),
           (-7.6, 20.5), (8.8, 19.2), (8.5, 15.0), (7.4, 3.4), (5.4, -19.8), (-7.8, -18.9), (-19.3, -18.4),
           (-28.6, -17.7), (-28.8, -20.9), (-31.7, -20.7), (-34.3, -20.5), (-34.4, -22.3)]
COUR_BAZILLE = [(-29.3, -4.7), (-8.2, -6.5), (-6.8, 7.7), (-28.0, 9.3)]
RUE_DU_COLLEGE = [(-70.2, -9.7), (-57.4, -10.8), (-54.9, 17.6), (-66.8, 19.0)]
SOUTH = [(-28.4, -51.2), (-28.1, -42.5), (-27.4, -24.5), (-27.3, -22.9), (-28.9, -23.0), (-28.6, -17.7), (-19.3, -18.4),
         (-7.8, -19.2), (5.4, -19.8), (21.6, -20.7), (34.0, -21.2), (44.6, -21.6), (44.4, -22.9), (45.3, -23.1),
         (43.8, -31.8), (42.7, -31.7), (40.3, -45.5), (41.3, -45.7), (41.0, -48.3), (40.0, -53.9), (39.0, -53.8),
         (38.8, -54.8), (29.7, -55.7), (19.0, -56.8), (6.0, -58.2), (-2.6, -59.0), (-11.7, -60.0), (-18.5, -60.6),
         (-28.9, -61.8)]
COUR_VIEN = [(-1.2, -31.2), (-1.8, -47.9), (12.3, -46.3), (25.1, -44.9), (24.8, -31.7), (3.0, -30.8), (3.0, -28.7),
             (3.4, -28.7), (3.4, -27.0), (-1.1, -26.8)]


def draw(h):
    en = h.site(0)       # along = north, out = east: takes the BD TOPO metres as they are
    s = h.site(5)        # the college's own frame
    part = h.part

    def ring(pts):
        return en.ring([(y, x) for x, y in pts])

    p = []
    # The college: three wings to the cornice under hipped tile roofs, a narrow west range, round the cour Bazille.
    p.append(part(s.box(-19.6, 19.9, -7.5, 7.1), 0, 23.0, 4.0, 'hipped'))        # the front on the entrance court
    p.append(part(s.box(7.4, 19.0, -32.5, -7.5), 0, 22.5, 3.5, 'hipped'))        # north, against the church
    p.append(part(s.box(-20.0, -7.2, -27.5, -7.5), 0, 22.5, 3.5, 'hipped'))      # south
    p.append(part(s.box(-7.2, 7.4, -33.2, -28.8), 0, 19.0))                      # west range
    # The attic pavilion over the three middle bays, its pediment facing the Esplanade, and the bell on top.
    p.append(part(s.box(-6.0, 6.0, -6.5, 7.4), 19.0, 26.5, 3.0, 'gabled'))
    p.append(part(s.box(-0.8, 0.8, 5.0, 6.6), 25.5, 28.3, 1.2, 'pyramidal'))
    # West of the cour Bourdon, on the rue du College: the flat-roofed building (BD TOPO 13.3 m).
    p.append(part(ring(RUE_DU_COLLEGE), 0, 13.3))
    # South of the cour Bourdon: the range that closes it, a tile roof on an east-west ridge.
    p.append(part(ring([(-70.6, -13.3), (-34.8, -12.3), (-34.4, -22.3), (-59.0, -20.0), (-59.0, -14.5)]), 0, 14.0))
    p.append(part(ring([(-70.4, -11.5), (-34.6, -12.3), (-34.4, -21.0), (-70.6, -19.5)]), 14.0, 17.0, 3.0, 'gabled'))

    # The Massilian block and the galleries, round the cour Vien (BD TOPO 15.7 m to the eaves).
    p.append(part(ring([(-1.0, -18.9), (44.6, -21.6), (44.3, -31.6), (-1.1, -31.1)]), 0, 19.0, 3.3, 'hipped'))   # north wing, gallery skylights
    p.append(part(ring([(25.0, -20.9), (44.6, -21.6), (45.3, -23.1), (40.0, -53.9), (25.0, -52.5)]), 0, 20.0, 4.3, 'hipped'))  # Esplanade wing: Galerie des Colonnes
    p.append(part(ring([(-2.0, -46.0), (40.6, -45.6), (39.0, -54.8), (-2.6, -59.0)]), 0, 19.0, 3.3, 'hipped'))   # south wing on the rue Montpellieret
    p.append(part(ring([(-11.0, -18.7), (-1.0, -19.2), (-1.8, -59.1), (-11.7, -60.0)]), 0, 19.5, 3.8, 'gabled'))  # Galerie des Griffons range
    p.append(part(ring([(-28.6, -17.7), (-19.0, -18.4), (-18.5, -60.6), (-28.9, -61.8)]), 0, 19.0, 3.3, 'hipped'))  # Hotel de Massilian, west range
    p.append(part(ring([(-19.0, -18.4), (-11.0, -18.7), (-11.0, -28.0), (-19.0, -28.0)]), 0, 19.0, 3.3, 'hipped'))
    p.append(part(ring([(-19.0, -47.0), (-11.0, -47.0), (-11.7, -60.0), (-18.5, -60.6)]), 0, 19.0, 3.3, 'hipped'))
    p.append(part(ring([(-19.0, -28.0), (-11.0, -28.0), (-11.0, -47.0), (-19.0, -47.0)]), 0, 17.5, 2.0, 'hipped'))  # the atrium's glass roof

    outline = [ring(COLLEGE), ring(COUR_BAZILLE), ring(RUE_DU_COLLEGE), ring(SOUTH), ring(COUR_VIEN)]
    # Its mark: the college front with the pedimented attic and the bell.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from the Esplanade, across the entrance court, looking west at the college front.
    return {'o': outline, 'p': p, 'v': 275, 'g': mark}
