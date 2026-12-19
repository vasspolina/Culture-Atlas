"""Palacio Libertad, Buenos Aires (the former Palacio de Correos y Telecomunicaciones, later Centro Cultural Kirchner;
Norbert Maillart, designed 1888 to 1890, built 1911 to 1928 and finished by Jacques Spolsky; turned into a cultural
centre by Bares, Bares, Bares and partners, opened 2010 to 2015).

OpenStreetMap outlines the block well, with the central pavilion on Sarmiento, the pavilions on the side fronts and
the rounded corners on Corrientes. It stands the building as a single 50 m block, so the outline is kept here. The
massing comes from a Esri World Imagery view of the roof and from three Wikimedia Commons photographs: the Sarmiento
front from the plaza (2019), the corner of Alem and Sarmiento from above (2013), and an aerial panorama from the
south. Those show slate mansards on four wings around light courts, an inner block around a central court, squat
pyramid roofs on the corner pavilions, round domes on the middle pavilions of the Alem and Bouchard fronts, and the
square mansard dome over the Sarmiento front. That dome was glazed in the conversion.
Published: the height of about 60 m to the top of the dome (Wikipedia, which also gives eight storeys), and the 18 m
glazed faces of the dome. Estimated from the photographs: the 45 m cornice and 51 m mansards; the 47 m attic of the
central pavilion; the side domes (to 56 m) and corner roofs (to 53 m); the wing depths and the inner block, scaled from
the roof image.
`along` runs east-north-east along the Sarmiento front (bearing 84.5), from Av. Leandro N. Alem (along = -40) to
Bouchard (+40); `out` runs south-south-east, from Av. Corrientes (out = -55) to Sarmiento (out = +58, the central
pavilion to +63).
"""


def draw(h):
    s = h.site(84.5)
    part = h.part
    outline = s.ring([(-32.8, -54.9), (-34.8, -52.7), (-37.0, -51.0), (-37.7, -48.4), (-39.1, -47.0), (-39.0, -36.5),
                      (-38.0, -36.5), (-38.5, -9.2), (-40.0, -9.2), (-39.9, 9.5), (-38.0, 9.5), (-37.9, 36.6),
                      (-39.1, 36.6), (-39.3, 47.3), (-37.8, 47.3), (-38.0, 57.6), (-14.3, 58.1), (-14.4, 62.8),
                      (15.1, 62.7), (15.1, 58.1), (39.4, 57.8), (39.3, 46.8), (40.8, 46.7), (40.2, 35.2), (38.2, 35.3),
                      (38.2, 9.1), (40.0, 9.1), (39.8, -9.5), (37.2, -9.4), (36.5, -36.6), (37.8, -36.7), (37.5, -47.1),
                      (35.9, -47.3), (36.1, -49.3), (35.4, -51.4), (33.6, -53.2), (31.4, -55.0), (20.1, -55.2),
                      (20.2, -53.8), (-21.3, -53.3), (-21.3, -55.0)])
    p = []
    cornice, ridge = 45.0, 51.0

    def wing(ring):
        p.append(part(ring, 0, ridge, ridge - cornice, 'mansard'))
    # The four wings round the block, under slate mansards with dormers.
    wing(s.ring([(-38.0, -40.0), (-25.5, -40.0), (-25.5, 38.0), (-38.0, 38.0)]))                     # Alem
    wing(s.ring([(25.0, -40.0), (37.0, -40.0), (38.2, 38.0), (25.0, 38.0)]))                         # Bouchard
    wing(s.ring([(-21.3, -53.3), (20.2, -53.8), (34.0, -52.5), (36.0, -48.0), (36.5, -38.0),
                 (-37.5, -38.0), (-37.7, -48.4), (-35.0, -52.5)]))                                       # Corrientes
    wing(s.ring([(-38.0, 38.0), (38.6, 38.0), (39.4, 57.8), (-38.0, 57.6)]))                         # Sarmiento
    # Corner pavilions, a little higher, under squat pyramids: two on Corrientes, and those on the side fronts.
    for a0, a1, o0, o1 in ((-33.0, -21.3, -55.0, -42.0), (20.1, 31.8, -55.2, -42.0),
                           (-39.1, -28.0, -47.0, -36.5), (27.5, 37.8, -47.2, -36.6),
                           (-39.3, -28.0, 36.6, 47.3), (28.0, 40.8, 35.2, 46.8)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 53.0, 7.0, 'pyramidal'))
    # The middle pavilions of the Alem and Bouchard fronts, each with a round dome.
    for a0, a1 in ((-40.0, -27.0), (27.0, 40.0)):
        p.append(part(s.box(a0, a1, -9.2, 9.3), 0, 47.0))
        p.append(part(s.box(a0 + 1.5, a1 - 1.5, -7.5, 7.5), 47.0, 56.0, 9.0, 'dome'))
    # The central pavilion on Sarmiento, its attic and the glazed square dome, with the clock gable in front.
    p.append(part(s.box(-14.4, 15.1, 37.0, 62.7), 0, 47.0))
    p.append(part(s.box(-12.0, 12.6, 37.5, 61.5), 47.0, 60.0, 13.0, 'dome'))
    p.append(part(s.box(-4.0, 4.6, 59.0, 62.0), 47.0, 56.0, 3.5, 'round'))
    # The inner block round the central court (the old sorting hall), flat-roofed, joined to the Corrientes wing.
    for a0, a1, o0, o1 in ((-18.2, -8.1, -38.0, 21.4), (11.3, 19.2, -38.0, 21.4),
                           (-8.1, 11.3, -38.0, -29.8), (-8.1, 11.3, 13.7, 21.4)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 44.0))
    # In the court, the raised roof over the halls; between the inner block and the Bouchard wing a glazed strip;
    # between the inner block and the Sarmiento wing, lower blocks across the south courts.
    p.append(part(s.box(-6.0, 9.0, -29.8, -12.0), 0, 40.0))
    p.append(part(s.box(19.2, 25.0, -38.0, -6.0), 0, 40.0))
    for a0, a1, top in ((-13.9, -6.0, 38.0), (1.2, 6.2, 36.0), (11.3, 19.2, 38.0)):
        p.append(part(s.box(a0, a1, 21.4, 37.5), 0, top))
    # Its mark: the Sarmiento front, the square dome over the columned centre, mansards either side.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#']
    # Seen from the plaza on Sarmiento, looking north-north-west at the domed front.
    return {'o': [outline], 'p': p, 'v': 354.5, 'g': mark}
