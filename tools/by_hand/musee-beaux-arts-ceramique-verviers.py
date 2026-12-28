"""Musee des Beaux-Arts et de la Ceramique, Rue Renier 17, Verviers: a hospital of 1661 (whichmuseum.com, paysdevesdre.be).

One long house with a very steep roof, its broad gable on the street; a narrow entrance block on the left of the gable and
a lean-to with a tiled roof on its right.
Sources: front line and address from OpenStreetMap; the latest Walloon aerial; street photographs on visitwallonia.com and
cirkwi.com.
Measured (Walloon 0.5 m lidar of 2021-22): ridge 18.5 m, eaves about 8.8 m, entrance block 8.6 m, lean-to 8.7 to 12.2 m, and the
house's length and back corners, which OpenStreetMap cuts off at a slant.
Left out: the school that touches it on the north and west, dormers, the carved stones set in the front.
`along` runs north beside the street, `out` runs east to it, from a point in the house: the record's pin is about 55 m south.
"""


def draw(h):
    s = h.site(0, 50.5954, 5.8671)
    P = h.part
    house = [(-6.7, 2.4), (9.8, 2.4), (10.6, -37), (-4.9, -37.2)]
    lean = P(s.ring([(9.8, 2.3), (12.5, 2.3), (12.5, -10.4), (10.1, -10.4)]), 0, 12.2, 3.5, 'skillion')
    lean[5] = 180
    p = [P(s.ring(house), 0, 18.5, 9.7, 'gabled'), P(s.box(-9.3, -6.5, -7, 2.3), 0, 8.6), lean]
    # The great gable: three oval openings, two rows of windows; the entrance block on its left.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..##.#.##..',
            '.#########.',
            '.#.##.##.##',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########']
    whole = [(-9.3, 2.3), (12.5, 2.3), (12.5, -10.4), (10.1, -10.4), (10.6, -37), (-4.9, -37.2), (-6.4, -7), (-9.3, -7)]
    return {'o': [s.ring(whole)], 'p': p, 'v': 290, 'g': mark}
