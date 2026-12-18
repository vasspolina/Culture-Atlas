"""Palau de la Musica Catalana, Barcelona (Lluis Domenech i Montaner, 1905 to 1908; extension Oscar Tusquets with
Lluis Clotet and Carles Diaz, 1982 to 2004).

OpenStreetMap outlines the hall well, from the prow at the corner of Carrer de Sant Pere Mes Alt and Carrer d'Amadeu
Vives back to the stage end. It also maps Tusquets's buildings: the Petit Palau block on Sant Pere Mes Alt, and the
services building with its round tower on the far side of the square. But it gives the hall one flat height. The
footprints here are OpenStreetMap's (ways 671830491, 671830480 and 671830503), and they match the Esri aerial image.
The heights come from photographs on Wikimedia Commons: the Sant Pere facade face-on ("Palau de la Musica Catalana,
general view 1.jpg", "Palau de la Musica Catalana - Barcelona 01.jpg"), the prow from the street corner ("Palau musica
catalana exterior.jpg"), Tusquets's tower ("Palau de la Musica Catalana (new facade) 01.JPG"), the square
("004 Palau de la Musica, ampliacio d'Oscar Tusquets.jpg") and the Tree of Life corner on Sant Pere Mes Alt.
No source publishes an overall height. Every height here is an estimate from storeys and people in those photographs:
- the street facades: cornice at about 24 m;
- the mosaic pediment: about 28 m, with its tiled dome at about 31.5 m;
- the prow turret's lantern: about 33.5 m;
- the hall's roof: 22 m, with the skylight's low hump to 25 m. This fits the published hall height of 13.2 m above
  a first-floor stalls level.
- Tusquets's buildings: about 26 m (six storeys over a tall ground floor), with the tower's glass lantern at about 31 m.
The vestibule that juts into the square (12 m) was not seen clearly in any photograph; that height is a guess.
`along` runs north-west from the prow along Carrer d'Amadeu Vives (the Amadeu Vives front is at out = 0, and the hall
ends at along = -58). `out` runs south-west from it: the Sant Pere Mes Alt front is at along = 0, from out = 0 to 40,
and the square lies between along = -17 and -47, beyond out = 21.
"""


def draw(h):
    s = h.site(136.5, 41.3875139, 2.1756354)    # the prow, at the corner of the two streets
    part = h.part
    hall = s.ring([(-42.8, 24.5), (-46.4, 24.1), (-47.5, 24.0), (-47.0, 19.5), (-55.2, 19.4), (-55.2, 19.1),
                   (-57.9, 18.7), (-57.9, -0.3), (-31.3, -0.4), (-1.6, -0.6), (-0.8, -0.5), (-0.5, -0.4),
                   (-0.2, -0.2), (0.0, 0.0), (0.2, 0.4), (0.2, 0.9), (0.7, 8.6), (0.2, 17.5), (-9.1, 16.8),
                   (-10.1, 27.9), (-16.7, 27.2), (-16.4, 24.0), (-42.4, 21.3)])
    petit = s.ring([(-11.6, 38.8), (-10.1, 27.9), (-9.1, 16.8), (0.2, 17.5), (-1.0, 39.7), (-3.3, 40.3), (-10.8, 39.7)])
    tusquets = s.ring([(-62.6, 32.8), (-62.4, 31.3), (-62.2, 30.3), (-60.8, 24.2), (-59.8, 20.2), (-59.4, 18.7),
                       (-57.9, 18.7), (-55.2, 19.1), (-55.2, 19.4), (-47.0, 19.5), (-47.5, 24.0), (-46.4, 24.1),
                       (-46.6, 25.7), (-47.7, 25.7), (-48.5, 33.0), (-47.4, 33.3), (-46.5, 33.8), (-45.8, 34.8),
                       (-45.5, 35.8), (-45.7, 36.9), (-46.2, 37.9), (-47.0, 38.6), (-48.0, 39.0), (-49.1, 38.9),
                       (-50.1, 38.5), (-50.9, 37.8), (-51.4, 36.8), (-51.5, 35.7), (-55.2, 35.5), (-55.3, 36.8),
                       (-62.6, 36.4), (-62.7, 33.9)])
    p = []
    # The hall, to its roof, with the low hump over the stained-glass skylight.
    p.append(part(hall, 0, 22.0))
    p.append(part(s.box(-46, -16, 4, 17), 22.0, 25.0, 2.5, 'hipped'))
    # The street fronts stand higher than the roof: the long Amadeu Vives front, and the entrance block on Sant Pere.
    p.append(part(s.ring([(-57.9, -0.3), (-1.6, -0.6), (-1.0, 4.5), (-57.9, 4.5)]), 22.0, 24.0))
    p.append(part(s.ring([(-14, 0), (-1.6, -0.6), (-0.8, -0.5), (-0.2, -0.2), (0.0, 0.0), (0.2, 0.9), (0.7, 8.6),
                          (0.2, 17.5), (-14, 17.0)]), 22.0, 24.0))
    # The mosaic pediment over the Sant Pere front, rounded at the top, and the tiled dome that crowns it.
    p.append(part(s.box(-2.2, 0.4, 4.0, 14.0), 24.0, 28.0, 2.2, 'round'))
    p.append(part(s.circle(-2.0, 9.0, 2.3, 24), 26.0, 31.5, 2.6, 'dome'))
    # The prow turret: a brick drum above the cornice, its balcony and the iron lantern on top.
    p.append(part(s.circle(-2.4, 2.4, 2.2, 24), 0, 28.5))
    p.append(part(s.circle(-2.4, 2.4, 2.6, 24), 28.5, 29.2))
    p.append(part(s.circle(-2.4, 2.4, 1.5, 24), 29.2, 33.5, 1.8, 'dome'))
    # Tusquets's vestibule jutting into the square.
    p.append(part(s.ring([(-9.1, 16.8), (-10.1, 27.9), (-16.7, 27.2), (-16.4, 21.5)]), 0, 12.0))
    # The Petit Palau block on Sant Pere Mes Alt, with the Tree of Life corner and the glass box on its roof.
    p.append(part(petit, 0, 25.0))
    p.append(part(s.box(-7.5, -2.0, 19.5, 25.5), 25.0, 28.0))
    # The services building across the square, and its round tower with the glass lantern.
    p.append(part(tusquets, 0, 26.0))
    p.append(part(s.circle(-48.5, 36.0, 3.0, 24), 26.0, 27.5))
    p.append(part(s.circle(-48.5, 36.0, 2.4, 24), 27.5, 31.0))
    # Its mark: the Sant Pere front, with the domed pediment, the prow's lantern and the two great arches.
    mark = ['.........#.',
            '....#...###',
            '...###..###',
            '..#####..#.',
            '.#######.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##..###..##',
            '#....#....#',
            '#....#....#']
    # Looking west-north-west at the prow, so that the Sant Pere front and the Amadeu Vives front both show.
    return {'o': [hall, petit, tusquets], 'p': p, 'v': 295, 'g': mark}
