"""Casa Museo Marina Núñez del Prado, Calle Ántero Aspíllaga 300, El Olivar, San Isidro, Lima. Neocolonial house built in 1926 by
Luis Alayza y Paz Soldán (Municipalidad de San Isidro); the sculptor's from 1973.

Measured: the plan, from Esri World Imagery, moved 2.2 m west, which is how far that image lies from OpenStreetMap's buildings
here (OpenStreetMap has one rectangle over house and patio). From photographs (Construcción y Vivienda, Flickr, Municipalidad
de San Isidro: the east front from two angles, and the patio): the long front of one storey under a balustraded roof terrace,
the two-storey pavilion standing forward at its north end with a hipped tile roof, box balcony and carved doorway, the
chimney with its pointed cap, the timber pergola beside it, the gallery, stair and balcony round the patio.
Estimated: all heights, from doors and storeys. The south, west and north sides are known from above only, and so is the
upper floor behind the terrace, whose eave alone shows in the photograph.
`along` runs from west to east (bearing 95), towards the street; `out` runs to its right, south.
"""


def draw(h):
    f = h.site(95, -12.10098, -77.0340)
    lon, lat = f.at(-2.2, .3)
    s = h.site(95, lat, lon)
    part, box = h.part, s.box
    deck = 4.7
    p = [part(box(-7.3, 11.2, 1, 11), 0, deck),                          # the long wing: front and south range
         part(box(7, 11.2, -4.5, 1), 0, deck),
         part(box(-7.3, 6.3, 1.2, 10.8), deck, 7.2),                     # upper floor behind the terrace
         part(box(-7.6, 6.7, .9, 11.1), 7.2, 7.5),
         # the pavilion with the doorway
         part(box(7, 15.6, -10.8, -4.5), 0, 7.4),
         part(box(6.4, 16.2, -11.4, -3.9), 7.4, 7.65),
         part(box(6.5, 16.1, -11.3, -4), 7.65, 9.1, 1.45, 'hipped'),
         part(box(15.6, 16.3, -10.8, -9), 4.2, 6.8),                     # box balcony at its corner
         part(box(15.6, 16.1, -6, -4.9), 4.2, 6.6),                      # window balcony
         part(box(15.6, 15.95, -10, -7.6), 0, 4),                        # stone doorway
         # rooms on the north side of the patio
         part(box(2, 7, -10.6, -4.8), 0, 6.8),
         part(box(1.8, 7, -10.8, -4.6), 6.8, 7.1),
         part(box(5.8, 7, -4.8, -3.7), 3.5, 3.75),                       # patio balcony
         part(box(-7.3, -3, -7.2, -.8), 0, 3.6),                         # low range on the west
         part(box(-7.5, -2.8, -7.4, -.6), 3.6, 3.8),
         # chimney with a pointed cap, in the angle of pavilion and wing
         part(box(10.2, 11.2, -4.5, -3.6), deck, 9.2),
         part(box(10, 11.4, -4.7, -3.4), 9.2, 9.45),
         part(box(10.35, 11.05, -4.35, -3.75), 9.45, 10.4, .95, 'pyramidal'),
         # pergola on the terrace
         part(box(7, 11, -3.5, 1), 7, 7.25)]
    for a, o in ((7.1, .7), (10.7, .7), (7.1, -3.4)):
        p.append(part(box(a, a + .25, o, o + .25), deck, 7))
    # The balustrade: base, rail and posts.
    for a0, a1, o0, o1 in ((11.1, 11.5, -3.4, 11.3), (6.3, 11.5, 10.9, 11.3)):
        p.append(part(box(a0, a1, o0, o1), deck - .3, deck + .15))
        p.append(part(box(a0 + .1, a1 - .1, o0 + .1, o1 - .1), deck + .15, deck + 1))
    for o in (-3.4, .3, 4, 7.6, 10.9):
        p.append(part(box(11.05, 11.5, o, o + .45), deck, deck + 1.15))
    # The patio stair.
    for i in range(5):
        p.append(part(box(6, 7, -3.7 + i * .8, -2.9 + i * .8), 0, 3.5 - i * .7))
    outline = s.ring([(-7.3, -7.2), (-3, -7.2), (-3, 1), (7, 1), (7, -4.8), (2, -4.8), (2, -10.6), (7, -10.8), (15.6, -10.8),
                      (15.6, -4.5), (11.2, -4.5), (11.2, 11), (-7.3, 11)])
    mark = ['......#....',
            '......#....',
            '......#####',
            '.....######',
            '#.#.####.##',
            '######.#.##',
            '###########',
            '#.##.###.##',
            '#.##.###..#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 302, 'g': mark}
