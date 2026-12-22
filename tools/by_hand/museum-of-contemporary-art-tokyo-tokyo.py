"""Museum of Contemporary Art Tokyo (MOT), 4-1-1 Miyoshi, Koto, on the north edge of Kiba Park (Takahiko Yanagisawa /
TAK Architecture & Urban Planning, completed 1994, opened March 1995; renovated 2016-2019).

Sources: OpenStreetMap's multipolygon for the museum (relation 12077221: the eastern boxes, the entrance hall and the
courtyard cut into them) and the building beside it (way 777212778, the west box, mapped too far east); the GSI aerial
photograph (seamlessphoto, zoom 18), from which the west box, the lower roofs and the drum were placed; and photographs
on Wikimedia Commons (category "Museum of Contemporary Art Tokyo": the open steel frame at the west end of the hall seen
from the south-west, the glazed hall from the park side, the stone-clad gallery boxes with stepped parapets).
Published: three storeys above ground and three below, 33,515 m2; the entrance hall 10 m wide, 140 m long, with an
8 m ceiling (museum venue guide). Estimated from the photographs: the hall 12.5 m to the roof, the gallery boxes about
21 m with a clerestory stage to 25 m, the north block 16 m, the west box 12 m, the lower roofs 5-8 m.
Three boxes (west: library and services; middle: the collection galleries; east: the exhibition galleries) stand behind
the long glass hall that faces the park; the hall ends at Miyoshi street in an open canopy on V-shaped legs.

`along` runs east down the hall (bearing 86.5, the hall's axis); `out` runs to the south, toward the park; the pin is
the origin. The hall lies at out 24.3 to 34.8, from along -161.5 to 14.7.
"""


def draw(h):
    s = h.site(86.5)
    part = h.part
    box = s.box
    p = []
    # The entrance hall: glazed, a little wider at the roof than at the floor; the last 11 m at the west end are open,
    # the roof carried on legs.
    p.append(part(box(-150, 14.7, 25.3, 33.8), 0, 6.0))
    p.append(part(box(-150, 14.7, 24.8, 34.3), 6.0, 10.5))
    p.append(part(box(-161.5, 14.7, 24.3, 34.8), 10.5, 12.5))
    # The canopy's legs at the open end.
    for a in (-160.5, -151.5):
        for o0, o1 in ((24.8, 26.0), (33.1, 34.3)):
            p.append(part(box(a, a + 1.2, o0, o1), 0, 10.5))
    p.append(part(box(-156.5, -155.3, 28.9, 30.2), 0, 10.5))
    # The east end of the hall, a step out to the south.
    p.append(part(box(-8.1, 7.7, 23.3, 26.3), 0, 12.5))
    # The collection galleries (middle box), stepped on its west side as mapped, with a clerestory stage on top.
    p.append(part(s.ring([(-67.3, 24.3), (-80.6, 24.3), (-80.6, 21.0), (-87.9, 21.0), (-87.9, 18.9), (-90.7, 18.9),
                          (-90.7, -11.5), (-88.1, -11.5), (-88.1, -17.9), (-82.3, -17.9), (-82.3, -21.2), (-75.4, -21.2),
                          (-75.4, -22.7), (-68.5, -22.7), (-68.4, -24.0), (-44.5, -24.0), (-44.5, 24.3)]), 0, 21.0))
    p.append(part(box(-86, -48, -15, 16), 21.0, 25.0))
    # The exhibition galleries (east box), the same way.
    p.append(part(s.ring([(-17.0, -24.0), (7.7, -24.0), (7.7, -22.2), (14.9, -22.2), (14.9, -21.1), (22.1, -21.1),
                          (22.1, -18.0), (28.1, -18.0), (28.0, 21.6), (5.3, 21.6), (5.3, 23.3), (-17.0, 23.3)]), 0, 21.0))
    p.append(part(box(-14, 25, -15, 16), 21.0, 25.0))
    # Between them: the lower block east of the courtyard, and the drum in the courtyard.
    p.append(part(box(-24.0, -17.0, -24.0, 23.3), 0, 14.0))
    p.append(part(s.circle(-31.0, 12.3, 8.7), 0, 18.0))
    # North of the galleries: a plant strip and the long north block, with a glazed bay toward the street.
    p.append(part(box(-67.3, 6.5, -26.3, -24.0), 0, 18.0))
    p.append(part(box(-67.3, 6.5, -41.7, -26.3), 0, 16.0))
    p.append(part(box(-30.0, -15.5, -50.0, -41.7), 0, 8.0))
    # The west box (library and services) beside the hall's open end, its green lower roof on the west, and the low
    # roof between it and the collection galleries.
    p.append(part(box(-138, -114.6, -53, 24.3), 0, 12.0))
    p.append(part(box(-153.4, -138, -53, 24.3), 0, 5.0))
    p.append(part(box(-114.6, -90.7, -30, 18.9), 0, 6.0))

    o = [s.ring([(-161.5, 34.7), (-161.5, 24.3), (-153.4, 24.3), (-153.4, -53), (-114.6, -53), (-114.6, -30),
                 (-90.7, -30), (-90.7, -11.5), (-88.1, -11.5), (-88.1, -17.9), (-82.3, -17.9), (-82.3, -21.2),
                 (-75.4, -21.2), (-75.4, -22.7), (-68.5, -22.7), (-68.4, -24.0), (-52.8, -24.0), (-52.8, -26.0),
                 (-67.3, -26.0), (-67.3, -41.7), (-30.1, -41.7), (-30.0, -50.1), (-15.5, -50.0), (-15.6, -41.8),
                 (6.5, -41.8), (6.5, -26.3), (-8.1, -26.3), (-8.1, -23.3), (7.7, -23.3), (7.7, -22.2), (14.9, -22.2),
                 (14.9, -21.1), (22.1, -21.1), (22.1, -18.0), (28.1, -18.0), (28.0, 21.6), (5.3, 21.6), (5.3, 26.2),
                 (14.7, 26.2), (14.7, 34.8)])]
    # The mark: the hall's open end as seen from Miyoshi street, a wide roof on leaning legs over the steps.
    mark = ['###########',
            '.#########.',
            '.#.......#.',
            '..#.....#..',
            '..#.#.#.#..',
            '...##.##...',
            '...#...#...',
            '###########']
    # From the park to the south-west, as in the photographs: the glass hall and its open end, the boxes behind.
    return {'o': o, 'p': p, 'v': 40, 'g': mark}
