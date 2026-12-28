"""Villa Colloredo Mels, Recanati: the town's Museo Civico and the Museo dell'Emigrazione Marchigiana.

Four ranges round a small arcaded court on the western tip of the hill. The plain two-storey entrance front, with a
big round-arched portal in the middle, closes the lane that comes from the cathedral on the east. The ground falls
away to the west, so the west wing and the western half of the south range, along a curved lane, have lower roofs.

Measured: walls from OpenStreetMap and the Marche region's map, set against aerials; ridges, hips and the step in the
south range's roof from Esri's aerials. Eaves from the shadows on the aerial of 16 August 2025 (sun about 60 degrees
high): about 11.5 m over the court for the east wing, about 7.5 m for the lower western half. The entrance front scaled
from photographs by a person standing at the portal comes to about 11 m; drawn between the two, at 11.2 m. Within about 1.5 m.
Estimated: the roofs' slopes, the link wing north of the court (eaves 8 m) and the fall of the ground to the west, about 5 m, which
sets the west wing's eaves at 7.5 m above the entrance.
Left out: the low annexe running north from the east wing and the houses joined to the south-east corner, which no
source gives to the museum, and the garden.

Frame: `along` runs east, `out` south. Heights from the paving at the entrance.
"""


def draw(h):
    s = h.site(90, 43.40632, 13.5427938)

    def roof(ring, top, rise, way, shape='gabled'):
        return [[s.ring(ring)], 0, top, rise, shape, way, 0]
    p = [
        roof([(8.4, -8), (24.5, -8), (26, 4.9), (27, 15), (27, 20), (9, 20)], 14.2, 3.0, 90),       # east wing, the entrance
        roof([(10.3, -19.9), (22.9, -22.7), (24.5, -8), (12.3, -8)], 13.0, 2.6, 90, 'hipped'),      # its north end
        roof([(3.2, 12.7), (27, 14), (27, 24.6), (13.6, 25.4), (3.2, 24)], 13.4, 2.2, 180),         # south range, higher half
        roof([(-7, 12.9), (3.2, 12.7), (3.2, 24), (-7, 21.8)], 9.5, 2.2, 180),                      # south range, lower half
        roof([(-14.3, -12.2), (-2.7, -9.3), (-5.2, -3.9), (-5.4, 12.9), (-7, 21.8), (-19.1, 19.1), (-19.2, 9.1),
              (-17.2, -2.2)], 10.0, 2.5, 90, 'hipped'),                                             # west wing
        roof([(-5, -8.4), (10, -9.6), (10, 1.3), (-5, 2.1)], 10.0, 2.0, 180),                       # link north of the court
    ]
    o = [s.ring([(-14.3, -12.2), (-2.7, -9.3), (-3.1, -8.5), (12, -9.8), (10.3, -19.9), (22.9, -22.7), (24.5, -8), (26, 4.9),
                 (27, 15), (27, 24.6), (13.6, 25.4), (3.2, 24), (-7, 21.8), (-19.1, 19.1), (-19.2, 9.1), (-17.2, -2.2)]),
         s.ring([(-5.2, 2.1), (8.4, 1.3), (8.4, 12.7), (-5.4, 12.9)])]
    return {'o': o, 'p': p, 'v': 282, 'g': [
        '###########',
        '###########',
        '##..###..##',
        '##..###..##',
        '###########',
        '####...####',
        '###.....###',
        '###.....###',
        '###.....###']}
