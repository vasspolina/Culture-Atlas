"""Hospitalfield House, Arbroath (a 17th- and 18th-century Fraser house, remodelled and enlarged in red sandstone by the
painter Patrick Allan-Fraser and local craftsmen from about 1850 into the 1880s; an arts centre since his bequest of 1890).

The record stands for the house itself. Allan-Fraser's work turned the old house into a Scots Baronial and Gothic pile:
on the garden front (south-east) two round towers with slated cone roofs and a crenellated square tower; on the
entrance front (south-west, over the gravel court) the projecting picture-gallery block with an oriel and two corbelled
cone turrets, a tall square stair tower in the re-entrant angle behind it, and a long two-storey range with a
crenellated parapet. A lower slated service range runs north-east from the garden front, and a narrower range with a
skylit roof and a carriage arch runs north-west from the entrance court. Caruso St John's new studio building and the
glazed fernery (2021 onwards) stand apart in the grounds and are not drawn.

Sources: OpenStreetMap way 643066096 "Hospitalfield House" (building=manor, Wikidata Q5908809), which matches the
roofs on the Esri World Imagery aerial to a metre or two; its outline is kept as `o` and every part below is laid out
from its corners. Photographs seen: Wikimedia Commons "Hospitalfield house" and "Hospitalfield House - view from SE"
(garden front), "Hospitalfields Arbroath-1" and geograph 4137912 / 4137918 (entrance front and court), "view of tower
in re-entrant angle" (the stair tower). Published: Wikipedia names a five-storey tower and a large added wing; no
dimensions are published. Estimated: every height, from storeys and window courses in the photographs (about 3.5 m a
storey): the garden-front block about 11 m to the eaves and 16 m to the ridge, its towers 21 to 22 m, the stair tower
about 24 m, the entrance range 10 m to the parapet, the gallery block 13 m with turret tips near 19 m, the side ranges
8 to 11 m.

Frame: h.site(52) at the pin: `along` runs north-east along the garden front, `out` runs south-east (toward the lawn),
in metres; the entrance front faces along = -8 (main range) and -23 (gallery block).
"""

LAT, LON = 56.554357, -2.610274

# OpenStreetMap way 643066096 in the frame (along, out).
OUTLINE = [(-7.9, 10.1), (-7.9, -14.1), (-19.9, -14.1), (-22.8, -14.0), (-22.9, -23.9), (-17.9, -23.9),
           (-11.1, -23.9), (-11.1, -34.5), (-9.1, -34.5), (-9.1, -42.0), (-9.2, -53.8), (-3.0, -53.8),
           (-3.0, -45.5), (-3.0, -34.3), (-1.4, -34.3), (-1.4, -25.0), (-3.2, -24.0), (-3.3, -22.2),
           (4.7, -21.9), (4.6, -20.3), (5.9, -19.3), (5.7, -13.8), (8.0, -13.7), (9.2, -12.0), (9.2, -5.9),
           (7.6, -5.9), (7.6, -3.6), (10.2, -3.6), (10.3, 0.6), (11.6, 0.6), (11.7, 2.5), (15.8, 2.5),
           (15.8, -14.8), (21.0, -14.8), (21.1, 2.4), (24.4, 2.4), (24.5, 4.6), (36.7, 4.6), (36.8, 16.0),
           (31.8, 16.0), (31.7, 8.5), (19.5, 8.5), (17.9, 10.0)]


def draw(h):
    s = h.site(52, LAT, LON)
    part = h.part
    box, circle = s.box, s.circle
    p = [
        # The old house as remodelled: garden front and entrance range under one slated roof.
        part(box(-7.9, 9.5, -14.0, 10.0), 0, 16, 5, 'gabled'),
        # Its back block toward the north-west.
        part(box(-3.2, 9.2, -22.0, -14.0), 0, 12, 3.5, 'gabled'),
        # Garden front: round tower at the south corner, round tower and crenellated tower toward the east.
        part(circle(-5.4, 7.6, 2.7), 0, 22, 6, 'cone'),
        part(circle(5.4, 7.8, 2.4), 0, 21, 5, 'cone'),
        part(box(10.0, 16.5, 3.5, 10.0), 0, 22),
        # Crow-stepped gable in the middle of the garden front.
        part(box(-1.5, 4.0, 4.0, 10.0), 11, 18, 4, 'gabled'),
        # Middle block between the house and the north-east wing.
        part(box(9.2, 15.8, -13.8, 2.5), 0, 11, 3.5, 'gabled'),
        # Service range running north-east from the garden front, its end block and its north-west wing.
        part(box(16.5, 31.7, 2.4, 8.5), 0, 10.5, 3.5, 'gabled'),
        part(box(24.5, 36.7, 4.6, 8.5), 0, 10.5, 3.5, 'gabled'),
        part(box(31.8, 36.8, 8.5, 16.0), 0, 6),
        part(box(15.8, 21.0, -14.8, 2.4), 0, 10, 3, 'gabled'),
        # Entrance front: the picture-gallery block with its corbelled cone turrets and the gable behind.
        part(box(-22.9, -7.9, -23.9, -14.0), 0, 13),
        part(box(-19.0, -7.9, -22.0, -16.0), 13, 17.5, 4.5, 'gabled'),
        part(circle(-21.0, -22.0, 2.2), 4, 19, 5, 'cone'),
        part(circle(-21.0, -15.9, 2.2), 4, 19, 5, 'cone'),
        # The tall stair tower in the re-entrant angle, with its round stair turret.
        part(box(-7.9, -1.5, -16.0, -9.5), 0, 24, 2.5, 'gabled'),
        part(circle(-8.6, -10.5, 2.0), 0, 17, 1.5, 'cone'),
        # The range north-west of the court: carriage arch and skylit block, then the long low range beyond.
        part(box(-11.1, -1.4, -34.5, -23.9), 0, 10, 3.5, 'gabled'),
        part(box(-9.2, -3.0, -53.8, -34.5), 0, 8, 3, 'gabled'),
    ]
    mark = ['.#.......#.',
            '.#...#.####',
            '###.###.##.',
            '###.###.###',
            '###########',
            '###########',
            '###########',
            '###########']
    # From the lawn to the south, looking north-north-west at the garden front, the entrance front at the left.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 345, 'g': mark}
