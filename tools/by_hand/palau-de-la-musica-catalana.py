"""Palau de la Musica Catalana, Barcelona (Lluis Domenech i Montaner, 1905 to 1908; extension Oscar Tusquets with
Lluis Clotet and Carles Diaz, 1982 to 2004).

The hall fills the corner of Carrer de Sant Pere Mes Alt and Carrer d'Amadeu Vives: street fronts that end in a terrace
behind a parapet, with the domed mosaic pediment over Sant Pere and the lantern turret on the prow, and the flat roof of
the hall set back and higher, with a raised box over the stained-glass skylight. Tusquets's parts: the long tiled roof
over the glass side toward the square, the Petit Palau block with its rounded brick corner (the Tree of Life) on Sant
Pere Mes Alt, the low glass hall in the square, and the services building with its round tower, whose brick drum hangs
clear of the ground and carries a glass lantern.

Heights and roof shapes: the Catalan laser survey (ICGC, LiDAR territorial v3, tile 431582, flown 2021 to 2023), read
above the street at 10.0 m: street-front terraces 20.6 m, hall roof 24.2 m, stage end 24.6 m, skylight box and the small
D-shaped box behind it 27.7 m, plant strip at the far end 27.6 m, pediment 26 m and its dome 27.2 m, turret 30 m, tiled
roof 26.1 m, Petit Palau 20.5 m with its corner at 25.8 m, glass hall 6.2 m rising to 8.9 m, services building 27.9 and
28.9 m, its tower 24.4 m with the lantern at 28 m. The survey does not catch the thin iron finials.
Footprint: OpenStreetMap (ways 671830491, 671830480 and 671830503) for the prow, the two street fronts and the far end.
The survey and the ICGC aerial of 2020 (10 cm) correct it on the square: OpenStreetMap leaves out the 4 m deep glass
side under the tiled roof, and sets the services building about 2 m too far into the square.
Checked against photographs on Wikimedia Commons: the Sant Pere front ("Palau de la Musica Catalana, general view 1"),
the prow ("Palau musica catalana exterior", "ES-BCN-palau-cat-mus-01"), the Amadeu Vives front ("esterno, 03") and
Tusquets's tower ("Palau de la Musica Catalana (new facade) 01").
Estimated: the height at which the tower's drum begins (6 m), the turret's drum below its lantern, the parapets.

`along` runs south-east along Carrer d'Amadeu Vives and is 0 at the prow, so the hall lies at negative values, to -58;
`out` runs south-west from the Amadeu Vives front (out = 0), so the Sant Pere Mes Alt front is along = 0, from out = 0
to 41, and the square lies between along = -12 and -50, beyond out = 28.
"""


def draw(h):
    s = h.site(136.5, 41.3875139, 2.1756354)    # the prow, at the corner of the two streets
    part = h.part
    prow = [(-1.6, -0.8), (-0.8, -0.7), (-0.2, -0.3), (0.0, 0.0), (0.2, 0.4), (0.2, 0.9), (0.5, 8.6), (0.2, 17.5)]
    inner = [(-1.0, 24.9), (-6.0, 24.3), (-12.0, 23.7), (-18.0, 23.2), (-24.0, 22.6), (-30.0, 22.0), (-36.0, 21.5),
             (-42.0, 21.0), (-46.5, 20.6), (-46.5, 18.0), (-50.0, 18.0)]       # where the hall meets the tiled roof
    hall = s.ring([(-57.9, 19.0), (-57.9, -0.8)] + prow + inner + [(-50.0, 19.3)])
    tiled = s.ring(inner + [(-50.0, 24.6), (-42.0, 25.3), (-24.0, 26.9), (-12.0, 28.0), (-1.0, 28.9)])
    petit = s.ring([(-12.0, 28.0), (-1.0, 28.9), (-1.6, 34.0), (-1.9, 39.2), (-2.4, 40.2), (-3.4, 40.7), (-10.6, 40.4),
                    (-11.6, 39.9), (-12.0, 38.8)])
    services = s.ring([(-60.2, 19.2), (-57.9, 19.0), (-50.0, 19.3), (-49.9, 34.0), (-55.0, 36.2), (-62.6, 36.4),
                       (-62.4, 31.5), (-60.9, 25.0)])
    p = []
    # The hall: the street fronts up to their terraces, then the roof set back from them, round at the stage end.
    p.append(part(hall, 0, 20.6))
    p.append(part(s.ring([(-41.0, 1.4), (-3.2, 1.4), (-3.2, 24.6)] + inner[1:9] + [(-41.0, 20.9)]), 20.6, 24.2))
    p.append(part(s.ring([(-41.0, 1.4), (-45.0, 1.9), (-48.0, 3.0), (-50.5, 4.2), (-52.0, 6.5), (-53.5, 9.0),
                          (-53.5, 18.6), (-50.0, 18.6), (-50.0, 18.0), (-46.5, 18.0), (-46.5, 20.6), (-41.0, 20.9)]),
                  20.6, 24.6))
    p.append(part(s.box(-41.0, -14.0, 1.4, 2.3), 24.2, 25.1))                  # the wall behind the Vives terrace
    p.append(part(s.box(-57.9, -53.5, 1.5, 18.9), 20.6, 27.6))                 # the plant strip at the far end
    p.append(part(s.box(-37.9, -25.6, 7.2, 14.5), 24.2, 27.7))                 # over the skylight
    p.append(part(s.ring([(-43.7, 7.7), (-46.4, 7.7), (-48.0, 8.7), (-48.6, 10.2), (-48.0, 11.8), (-46.4, 12.8),
                          (-43.7, 12.8)]), 24.6, 27.7))
    # The parapets of the two street fronts.
    p.append(part(s.ring([(-52.0, -0.8), (-1.6, -0.8), (-1.6, -0.3), (-52.0, -0.3)]), 20.6, 21.6))
    p.append(part(s.ring([(0.2, 0.9), (0.5, 8.6), (0.2, 17.5), (-0.3, 17.5), (0.0, 8.6), (-0.3, 0.9)]), 20.6, 21.6))
    # The mosaic pediment over the Sant Pere front, rounded at the top, and the tiled dome that crowns it.
    q = part(s.box(-2.6, 0.2, 5.7, 10.5), 20.6, 26.0, 2.4, 'round')
    q[5] = 46.5                                                                # the crown runs back from the street
    p.append(q)
    p.append(part(s.circle(-1.5, 8.1, 1.3, 24), 25.0, 27.2, 1.3, 'dome'))
    # The prow turret: a brick drum above the cornice, and the glass lantern on top.
    p.append(part(s.circle(-1.15, 0.4, 1.5, 24), 20.6, 26.0))
    p.append(part(s.circle(-1.15, 0.4, 1.8, 24), 26.0, 26.4))
    p.append(part(s.circle(-1.15, 0.4, 1.05, 24), 26.4, 30.0, 1.1, 'dome'))
    # Tusquets: the tiled roof over the glass side, from the services building to the street.
    p.append(part(tiled, 0, 26.1))
    # The Petit Palau block, with the rounded brick corner.
    p.append(part(petit, 0, 20.5))
    p.append(part(s.ring([(-11.0, 33.5), (-2.6, 33.5), (-1.8, 34.3), (-1.9, 39.2), (-2.4, 40.2), (-3.4, 40.7),
                          (-10.6, 40.4), (-11.6, 39.9), (-12.0, 38.8), (-11.9, 34.4)]), 20.5, 25.8))
    # The low glass hall in the square, its roof rising toward the Petit Palau.
    p.append(part(s.box(-23.0, -17.0, 27.6, 39.2), 0, 6.2))
    q = part(s.box(-17.0, -12.0, 28.1, 39.2), 0, 8.9, 2.6, 'skillion')
    q[5] = 316.5
    p.append(q)
    # The services building, and its round tower with the glass lantern.
    p.append(part(services, 0, 27.9))
    p.append(part(s.box(-55.5, -51.3, 24.0, 34.0), 27.9, 28.9))
    p.append(part(s.circle(-51.2, 36.0, 3.5, 24), 6.0, 24.4))
    p.append(part(s.circle(-51.0, 36.0, 2.4, 24), 24.4, 28.0))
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
    return {'o': [hall, tiled, petit, services], 'p': p, 'v': 295, 'g': mark}
