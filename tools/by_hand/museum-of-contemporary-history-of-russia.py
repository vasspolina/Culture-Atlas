"""Museum of Contemporary History of Russia, Tverskaya 21, Moscow: the former English Club (Kheraskov's town house of
about 1780, rebuilt after the fire of 1812; the Moscow English Club met here from 1831 to 1917).

A palace at the back of a cour d'honneur, with two wings that run forward to Tverskaya and stone gate posts with lions.
The wings were cut back by half when the street was widened in the 1930s. Sources: the night view straight across
Tverskaya ("Ночной фасад Музея современной истории России.jpg", Wikimedia Commons) and the view across the court from the
north-west wing ("Moscow English Club building asv2019-06 img16.jpg"), and the outline OpenStreetMap maps for the museum
(relation 16685841, three levels). The mapped file beside the record (assets/buildings/<id>.json) is a different block
across the street (Tverskaya 18) and is not used.

From the photographs: the main front is three storeys, an arcaded ground floor under a portico of eight columns that rise
through the two upper storeys to a pediment; two narrow end risalits with hipped roofs; quarter-round links to the wings,
which are two storeys. Heights are estimates scaled from the night view against the 21 m wide portico (taken from the
outline): cornice 13.2 m, pediment top 16.5 m, the main roof's ridge 15.5 m, wings' cornice 9.5 m. The rear wings and
the north-west block in the garden are not seen in any photograph used; they are drawn at estimated heights.

`along` runs south-east down Tverskaya, `out` runs away from the street into the plot; the origin is the street corner of
the south-east wing, so the street line is out = 0 and the palace front out = 19.4 to 23.7.
"""

RING = [[37.602398, 55.765913], [37.602393, 55.765911], [37.602305, 55.765916], [37.602133, 55.765818], [37.602093, 55.765797],
        [37.601898, 55.765906], [37.601825, 55.765865], [37.601833, 55.765861], [37.601414, 55.765624], [37.601207, 55.765743],
        [37.601379, 55.765841], [37.601353, 55.765855], [37.601504, 55.76594], [37.60153, 55.765926], [37.601614, 55.765974],
        [37.601256, 55.766169], [37.601165, 55.766115], [37.601187, 55.766103], [37.60105, 55.766022], [37.601028, 55.766034],
        [37.600857, 55.765932], [37.600699, 55.766021], [37.600645, 55.766051], [37.600929, 55.766214], [37.600694, 55.766345],
        [37.600913, 55.76647], [37.60114, 55.766343], [37.601284, 55.766424], [37.601283, 55.766465], [37.60112, 55.766554],
        [37.601351, 55.766688], [37.601546, 55.766582], [37.601398, 55.766497], [37.601421, 55.766407], [37.601548, 55.766338],
        [37.6015, 55.76631], [37.60159, 55.766261], [37.601619, 55.766277], [37.601723, 55.76622], [37.601856, 55.766147],
        [37.601827, 55.76613], [37.601911, 55.766084], [37.601959, 55.766112], [37.602101, 55.766034], [37.602236, 55.766036],
        [37.602384, 55.766122], [37.602572, 55.766015], [37.602398, 55.765913]]


def draw(h):
    s = h.site(134.3, 55.766123, 37.602383)
    part, box = h.part, s.box
    p = []
    # The palace: the body behind the front, three storeys under a hipped roof.
    p.append(part(box(-65, -6, 23.7, 45.5), 0, 15.5, 2.3, 'hipped'))
    # The front between the risalits and the portico, set back.
    p.append(part(box(-54.2, -46.3, 23.0, 26), 0, 13.2))
    p.append(part(box(-25.5, -18.1, 23.0, 26), 0, 13.2))
    # The two end risalits, standing forward with hipped roofs of their own.
    p.append(part(box(-65.3, -54.2, 19.4, 30), 0, 15.6, 2.4, 'hipped'))
    p.append(part(box(-18.1, -5.8, 19.4, 30), 0, 15.6, 2.4, 'hipped'))
    # The portico: the arcaded ground floor, the eight columns and the pediment over them, its ridge running back
    # into the plot (the block is deeper than wide, so the gable faces the street).
    p.append(part(box(-46.3, -25.5, 21.1, 24.5), 0, 4.6))
    for i in range(8):
        a = -45.6 + i * (19.4 / 7)
        p.append(part(s.circle(a, 22.0, 0.55, 12), 4.6, 12.0))
    p.append(part(box(-46.3, -25.5, 21.1, 23.7), 12.0, 13.2))
    p.append(part(box(-46.3, -25.5, 21.1, 45.5), 13.2, 16.5, 3.3, 'gabled'))
    p.append(part(box(-46.3, -25.5, 23.7, 45.5), 0, 13.2))
    # The quarter-round links from the front to the wings, two storeys (each a few chamfered steps).
    p.append(part(s.ring([(-73.2, 13.3), (-65.3, 19.4), (-65.3, 30), (-73.2, 30)]), 0, 11.8, 2.0, 'hipped'))
    p.append(part(s.ring([(0.1, 13.4), (0.1, 30), (-5.8, 30), (-5.8, 19.4)]), 0, 11.8, 2.0, 'hipped'))
    # The wings that run forward to Tverskaya, two storeys, their cut ends on the street.
    p.append(part(box(-90.2, -73.2, 0, 21), 0, 12.0, 2.5, 'hipped'))
    p.append(part(box(0, 16.9, 0, 16.2), 0, 12.0, 2.5, 'hipped'))
    p.append(part(box(-6, 12.5, 16.2, 38.6), 0, 12.0, 2.5, 'hipped'))
    # The north-west wing's continuation and the block behind it in the garden (heights estimated).
    p.append(part(box(-75.9, -72.7, 20.9, 36.8), 0, 11.0))
    p.append(part(box(-93, -72.5, 36.7, 56.2), 0, 11.5, 2.2, 'hipped'))
    # The two rear wings that run back into the garden from the ends of the palace.
    p.append(part(box(-72.3, -53.7, 45.5, 81.8), 0, 12.0, 2.4, 'hipped'))
    p.append(part(box(-23.1, -4.5, 38.5, 82.0), 0, 12.0, 2.4, 'hipped'))
    p.append(part(box(-72.3, -65, 30, 45.5), 0, 12.0))
    # The stone gate posts with their lions on the street line, at both ends of the court.
    for a in (-71.6, -1.6):
        p.append(part(box(a - 1.3, a + 1.3, 0.3, 2.9), 0, 3.6))
        p.append(part(box(a - 0.6, a + 0.6, 0.9, 2.3), 3.6, 4.8))
    # Its mark: the portico's pediment over eight columns and the arcade, between the two wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###.#.#.###',
            '###########']
    # Seen from Tverskaya: the front faces north-east, so the camera looks south-west.
    return {'o': [RING], 'p': p, 'v': 224, 'g': mark}
