"""Comedie-Francaise, Salle Richelieu, Place Colette, Paris (Victor Louis, 1786 to 1790; enlarged by Prosper Chabrol,
1860 to 1864, who added the south wing on the rue Saint-Honore side; rebuilt inside by Julien Guadet after the fire of
1900).

OpenStreetMap maps the theatre only as an area inside the Palais-Royal (way 54053052, "Salle Richelieu", from the
cadastre) with no height, so it would not stand at all. Here that cadastral outline is kept: a block of about 46 by
43 m between the rue de Richelieu and the Cour d'Honneur of the Palais-Royal, with Chabrol's colonnaded front pushed
forward about 8 m onto Place Colette. On it, from photographs on Wikimedia Commons (the south front seen from above
Place Colette, "Place Colette.jpg"; the corner seen from the Louvre, "Rue de Rohan from the Palais du Louvre, Paris
September 2017.jpg"; the colonnade, "Comedie-Francaise - west facade.JPG") and the satellite view: the wings, a
ground-floor colonnade and three storeys to a balustraded cornice at about 20 m under slate mansards to about 24.5 m;
the corner pavilion on the rue de Richelieu set back behind the colonnade, under its own roof; and behind them the
auditorium and stage under one big slate roof with rounded corners and a flat top, its eaves at about 28 m on a plain
attic wall, its top at about 34 m, with a small square lantern west of its middle. No published heights were found:
every height is estimated from storeys and from the photographs; the plan is the cadastre's.

`along` runs east-south-east along the Place Colette front, from its west end (0) to its east end (29.9); `d` (out
reversed) runs north-north-east from that front into the block, along the rue de Richelieu, which is the building's
west side at along = -6.5. The north side, on the Palais-Royal, is at d = 43.
"""


def draw(h):
    # The west end of the Place Colette front, a corner of the cadastral outline.
    s = h.site(109.4, 48.863391, 2.335866)
    part = h.part

    def box(a0, a1, d0, d1):
        return s.box(a0, a1, -d0, -d1)

    def octagon(a0, a1, d0, d1, c):
        return s.ring([(a0 + c, -d0), (a1 - c, -d0), (a1, -d0 - c), (a1, -d1 + c),
                       (a1 - c, -d1), (a0 + c, -d1), (a0, -d1 + c), (a0, -d0 - c)])

    outline = s.ring([(0, 0), (29.9, 0), (29.9, -8.7), (39.3, -8.8), (39.3, -23.0), (39.4, -43.1), (-6.5, -42.6),
                      (-6.5, -7.7), (0, -7.4)])
    p = []
    # The whole block to the cornice.
    p.append([[outline], 0, 20.0, 0, '', None, 0])
    # Chabrol's south wing on Place Colette: the colonnaded front, under a mansard with dormers.
    p.append(part(box(0, 29.9, 0, 12.5), 20.0, 24.5, 4.5, 'mansard'))
    # The corner pavilion on the rue de Richelieu, set back behind the colonnade, with its own lower roof.
    p.append(part(box(-6.5, 3.0, 7.7, 17.0), 20.0, 24.0, 4.0, 'hipped'))
    # The wings round the theatre: on the rue de Richelieu, on the Cour d'Honneur, and on the north.
    p.append(part(box(-6.5, 1.5, 17.0, 42.6), 20.0, 24.5, 4.5, 'mansard'))
    p.append(part(box(31.0, 39.3, 8.8, 43.0), 20.0, 24.0, 4.0, 'mansard'))
    p.append(part(box(1.5, 31.0, 36.0, 42.8), 20.0, 24.0, 4.0, 'mansard'))
    # The auditorium and stage: a plain attic wall above the mansards, then the big slate roof with rounded corners
    # and a flat top.
    p.append(part(octagon(2.0, 31.0, 13.0, 36.0, 3.5), 20.0, 28.0))
    p.append(part(octagon(2.0, 31.0, 13.0, 36.0, 3.5), 28.0, 34.0, 6.0, 'mansard'))
    # On the roof: the square lantern west of the middle, and the low plant housing to the east.
    p.append(part(box(7.5, 10.5, 21.5, 24.5), 34.0, 36.5, 1.0, 'pyramidal'))
    p.append(part(box(20.0, 26.0, 22.0, 26.0), 34.0, 35.5))
    # Its mark: the big roof with its lantern over the mansard, the storeys and the colonnade on Place Colette.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from Place Colette: the camera looks north-north-east at the colonnaded south front.
    return {'o': [outline], 'p': p, 'v': 19, 'g': mark}
