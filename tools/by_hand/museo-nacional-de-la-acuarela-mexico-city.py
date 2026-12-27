"""Museo Nacional de la Acuarela Alfredo Guati Rojo, Salvador Novo 88, Coyoacan, Mexico City.

A white-painted brick house with tiled roofs in a walled garden. Its two-storey wing turns a gable to the forecourt; a
second two-storey wing stands across it, and a one-storey entrance block with a tiled lean-to roof fills the corner.
A balcony runs along the wing's garden side under the wide eave. Photographs seen: the forecourt side
(mexicocity.cdmx.gob.mx and the museum's site); satellite (Esri World Imagery), which shows the roofs.

Plan: OpenStreetMap way 176482030 for the house, whose wings are placed from the satellite picture (shifted about 2.5 m
to meet the map). Three low buildings mapped in the same grounds (ways 517760285, 517760281, 517760283) are left out: no
photograph tells which is which. Estimated from the photograph, by a 2.2 m door: eaves 5.5 m, ridges 7.1 and
6.8 m, entrance block 3 to 3.8 m. Guess: the balcony's length.

`along` runs north-east (bearing 42) along the forecourt side from the house's west corner; `out` runs south-east, away
from the forecourt.
"""


def draw(h):
    s = h.site(42, 19.3486159, -99.1772441)
    P = h.part
    house = s.ring([(0, 0), (8.7, -0.1), (8.7, 1.3), (16.9, 1.2), (17, 5.6), (20.9, 5.6), (21, 11.4), (22.2, 11.4), (22.3, 20.5), (7.7, 20.7), (7.7, 24.2), (0.3, 24.2)])
    p = [
        P(s.box(4.6, 13.2, 0.6, 20.6), 0, 7.1, 1.6, 'gabled'),          # the wing with the gable, ridge along `out`
        P(s.box(9, 22.2, 12.4, 20.5), 0, 6.8, 1.5, 'gabled'),           # the wing across it, ridge along `along`
        P(s.box(13.2, 20.9, 1.6, 7.5), 0, 3.0),                         # entrance block and its lean-to roof
        P(s.box(13.2, 20.9, 2.6, 7.5), 3.0, 3.4),
        P(s.box(13.2, 20.9, 4.6, 7.5), 3.4, 3.8),
        P(s.box(16.8, 22.2, 7.5, 12.4), 0, 3.6),
        P(s.box(2.6, 4.6, 2.5, 14), 2.7, 3.0),                          # balcony on the garden side
        P(s.box(2.6, 2.75, 2.5, 14), 3.0, 3.9),
    ]
    return {
        'o': [house],
        'p': p,
        'v': 155,
        'g': [
            '.......#...',
            '.....#####.',
            '####.#####.',
            '#######.###',
            '#######.###',
            '###########',
            '#..########',
            '#..#..##..#',
            '#..#..##..#',
        ],
    }
