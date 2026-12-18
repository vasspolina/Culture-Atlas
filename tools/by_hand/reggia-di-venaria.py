"""Reggia di Venaria, Venaria Reale (Amedeo di Castellamonte, Reggia di Diana, 1658 to 1679; Michelangelo Garove,
pavilions and gallery, 1699 to 1713; Filippo Juvarra, Galleria Grande, Sant'Uberto, Scuderia Grande and Citroniera,
1716 to 1729; Benedetto Alfieri, the Belvedere tower and the wing to the chapel, 1739 to 1760s).

OpenStreetMap outlines the palace well (way 245298433 and its parts, and the multipolygon "Scuderie e Citroniera") but
stands most of it as flat blocks of 21 m. Here the outlines are kept, taken from those ways into this frame, and the
heights and roofs come from photographs on Wikimedia Commons: the Corte d'Onore towards the white Reggia di Diana
("Reggia di Venaria Reale (Italy).jpg"), the garden front of Diana ("Venaria reale.JPG"), the Belvedere tower and the
south-east Garove pavilion ("2951VenariaRealeReggia.jpg", "Reggia di Venaria Reale - Belvedere e Padiglione
Garove.jpg"), and Esri aerial imagery for the roofs. Published: the Citroniera, 148 x 14 x 16 m, and the Scuderia
Grande, 148 x 12 x 15 m (inside; Wikipedia). Estimated from the photographs: the Garove pavilions, 27 m to the cornice
under 7 m mansards (34 m, as OpenStreetMap has them); the gallery wing, 21 m; Diana's central body, 25 m to the cornice
and 29 m to the ridge, its wings 21 m and 15 m; the Belvedere tower, 35 m; the clock tower, 24 m; Sant'Uberto, whose
dome was never built, 26 m with an octagonal lantern roof to 35 m; the stables' outer ranges, 19 m.

`along` runs east-south-east along the garden front of the Galleria Grande, from Diana towards the chapel; `out` runs
square to it, south-south-west towards the gardens. The Corte d'Onore lies at out < 29, between Diana (along -19 to 24)
and the clock tower (along 148 to 156); the pin is on Diana.
"""


def draw(h):
    s = h.site(113)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The palace as OpenStreetMap outlines it: Diana, the gallery wing, the pavilions and the wings round Sant'Uberto.
    palace = [(43.3, 29.5), (114.9, 29.6), (114.9, 26.6), (136.4, 26.9), (136.4, 23.3), (148.4, 23.5), (148.3, 32.6),
              (173.1, 30.4), (183.3, 30.2), (183.7, 42.1), (180.0, 42.2), (180.0, 47.8), (180.8, 102.1), (228.5, 101.1),
              (228.5, 75.7), (233.3, 75.6), (232.9, 49.5), (237.9, 49.4), (238.9, 103.5), (258.4, 103.1),
              (258.5, 112.4), (189.3, 113.8), (189.5, 120.9), (185.1, 121.0), (185.7, 153.1), (173.5, 153.3),
              (172.4, 48.0), (148.1, 48.7), (114.7, 48.3), (114.7, 45.3), (109.5, 45.3), (109.5, 43.7), (43.4, 43.4),
              (43.4, 44.9), (39.0, 45.0), (39.0, 48.5), (6.0, 48.7), (5.8, 21.1), (-9.5, 21.2), (-9.5, 25.2),
              (-18.0, 25.4), (-18.1, -2.0), (-8.8, -2.1), (-9.0, -20.1), (-18.6, -20.0), (-18.8, -49.5), (-3.0, -49.6),
              (-3.0, -43.2), (-7.2, -43.2), (-7.1, -27.7), (9.7, -27.8), (9.6, -44.2), (5.7, -44.1), (5.7, -50.3),
              (18.7, -50.4), (18.9, -20.2), (18.0, -20.1), (18.2, -2.0), (19.4, -2.0), (19.5, 13.1), (24.2, 13.1),
              (24.4, 27.1), (38.8, 26.9), (38.9, 29.7)]
    diana = [(-18.0, 25.4), (-18.1, -2.0), (-8.8, -2.1), (-9.0, -20.1), (-18.6, -20.0), (-18.6, -27.4), (18.9, -27.8),
             (18.9, -20.2), (18.0, -20.1), (18.2, -2.0), (19.4, -2.0), (19.5, 13.1), (24.2, 13.1), (24.4, 27.1),
             (5.8, 27.2), (5.8, 21.1), (-9.5, 21.2), (-9.5, 25.2)]
    stables = [(329.4, 208.0), (315.7, 208.0), (316.1, 192.3), (177.2, 193.2), (177.0, 160.4), (258.8, 159.9),
               (258.5, 55.9), (278.7, 59.9), (329.8, 59.2)]

    # Reggia di Diana: the whole block to its lowest cornice, the two small wings to the north, and above them the
    # north wing, the central body (four storeys, the tallest roof) and the brick south part by the pavilion.
    p.append(part(s.ring(diana), 0, 15.0))
    box(-18.8, -3.0, -49.6, -27.7, 18.0, 3.0, 'hipped')
    box(5.7, 18.7, -50.4, -27.8, 18.0, 3.0, 'hipped')
    box(-18.6, 18.9, -27.7, -12.0, 25.0, 4.0, 'hipped')
    box(-18.1, 18.2, -12.0, 13.0, 29.0, 4.0, 'hipped')
    box(-18.0, 24.3, 13.0, 25.0, 26.0, 4.0, 'hipped')
    # The two Garove pavilions at the ends of the Galleria Grande, under tall mansards, and the gallery wing between.
    box(6.0, 39.0, 27.0, 48.6, 34.0, 7.0, 'mansard')
    box(39.0, 114.8, 29.6, 44.9, 21.0)
    box(114.8, 148.3, 23.4, 48.5, 34.0, 7.0, 'mansard')
    # Alfieri's link to the chapel: a lower wing, the Belvedere tower at its corner, and the wing that runs to Sant'Uberto.
    box(148.3, 173.3, 32.6, 48.3, 19.0)
    box(173.2, 183.6, 30.3, 42.2, 25.0)
    box(173.9, 182.9, 31.0, 41.5, 35.0, 4.0, 'pyramidal', 25.0)
    box(172.5, 180.8, 42.2, 109.0, 21.0, 4.0, 'gabled')
    # Sant'Uberto: the Greek cross and its octagonal lantern roof (the dome Juvarra drew was never built).
    p.append(part(s.ring([(198.1, 51.7), (211.2, 51.6), (211.3, 66.9), (224.3, 66.9), (224.3, 80.1), (211.4, 80.1),
                          (211.4, 87.5), (198.2, 87.5), (198.2, 80.1), (185.6, 80.1), (185.7, 66.8), (198.1, 66.8)]),
                  0, 26.0))
    p.append(part(s.ring([(200.6, 64.1), (208.7, 64.1), (214.1, 69.5), (214.1, 77.3), (208.8, 82.7), (200.6, 82.7),
                          (195.3, 77.3), (195.3, 69.5)]), 26.0, 35.0, 4.0, 'pyramidal'))
    # The wings round the chapel's court, and the block that carries the route on to the Citroniera.
    box(180.8, 258.5, 101.5, 113.0, 21.0, 4.0, 'gabled')
    box(228.5, 238.6, 49.4, 101.5, 21.0, 4.0, 'gabled')
    box(172.9, 189.4, 109.0, 121.0, 21.0, 4.0, 'gabled')
    box(173.5, 185.7, 121.0, 153.2, 21.0, 4.0, 'gabled')
    # The court's entrance side: the clock tower on the axis of the town, its low wings, and the block to the north.
    box(148.4, 155.4, -12.3, -3.0, 16.0)
    box(149.2, 154.6, -11.5, -3.8, 24.0, 4.0, 'pyramidal', 16.0)
    box(148.4, 155.4, -27.7, -12.3, 7.0)
    box(148.4, 155.4, -3.0, 13.5, 7.0)
    p.append(part(s.ring([(156.5, -28.0), (126.0, -27.9), (126.0, -25.2), (114.9, -25.5), (114.9, -49.3),
                          (125.4, -49.3), (125.3, -43.1), (146.3, -43.2), (146.3, -48.8), (156.4, -48.8)]),
                  0, 12.0, 3.0, 'hipped'))
    # Juvarra's stables: the Citroniera on the garden side and the Scuderia Grande behind it, back to back, then the
    # ranges round the stable court.
    box(177.1, 316.0, 176.5, 193.0, 22.0, 5.0, 'gabled')
    box(177.0, 316.0, 160.2, 176.5, 21.0, 5.0, 'gabled')
    box(258.6, 277.0, 56.5, 160.2, 19.0, 4.5, 'gabled')
    box(277.0, 329.8, 59.4, 84.2, 19.0, 4.5, 'gabled')
    box(312.0, 329.8, 84.2, 192.3, 19.0, 4.5, 'gabled')
    box(316.0, 329.5, 192.3, 208.0, 19.0, 4.5, 'hipped')

    outline = [s.ring(palace), s.ring(stables),
               s.ring([(198.1, 51.7), (211.2, 51.6), (211.3, 66.9), (224.3, 66.9), (224.3, 80.1), (211.4, 80.1),
                       (211.4, 87.5), (198.2, 87.5), (198.2, 80.1), (185.6, 80.1), (185.7, 66.8), (198.1, 66.8)]),
               s.box(148.4, 155.4, -27.7, 13.5),
               s.ring([(156.5, -28.0), (126.0, -27.9), (126.0, -25.2), (114.9, -25.5), (114.9, -49.3),
                       (125.4, -49.3), (125.3, -43.1), (146.3, -43.2), (146.3, -48.8), (156.4, -48.8)])]
    # Its mark: the garden front, Diana's tall central body to the left, the long gallery, the pavilion and the tower.
    mark = ['..#......#.',
            '.###.....#.',
            '#####...###',
            '#####...###',
            '#####...###',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the gardens, looking east-north-east at Diana's garden front and along the Galleria Grande.
    return {'o': outline, 'p': p, 'v': 60, 'g': mark}
