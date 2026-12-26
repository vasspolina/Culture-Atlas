"""Ghibli Museum, 1-1-83 Shimorenjaku, Mitaka, Tokyo, in the south-west corner of Inokashira Park (Hayao Miyazaki with
Nihon Sekkei, opened October 2001): a coloured concrete block with a roof garden and a glass dome over its hall, the
rounded ivy-clad room and the iron cage of the spiral stair at its south-west corner, the glazed stair bay on the
south front, the covered way down from the entrance pavilion, and the Straw Hat cafe across the courtyard.

Sources: OpenStreetMap (relation 21391957 with its parts, and way 1558848755, the entrance pavilion; both surveyed
plans from the MLIT PLATEAU model). The mapped heights (17.9 to 25.3 m) are laser heights of the tree crowns over the
roof and are not used. Wikimedia Commons photographs: "Ghibli-museum-mitaka.jpg" and "panoramio (2)" (the south-west
corner with the cage), "Ghibli Museum 2024.JPG" (the south front), "panoramio (5)" and "Tokyo-37-2" (the entrance and
the stair bay from the roof), "Ghibli Museum Courtyard 2024.jpg"; Esri and GSI aerial pictures (dome, roof strip).

Measured: the plan of the block, the stair bay, the north wing, the cafe and the entrance pavilion. Estimated, scaled
by people in the photographs and set out from the sunken garden: block 12 m, stair bay 12.4 m, ivy-clad room 8 m, cage
to 17.5 m with a finial to 19 m, entrance 6.6 m, covered way 4.5 m, cafe 6 m with a gable to 7.5 m, north wing 8 m
(seen only from above, under trees). The plan of the ivy-clad room is not mapped and is judged from the aerials. The
street lies about a storey above the garden; the model stands on one level.

`along` is metres east of the pin, `out` metres south; the plan points below are (east, north).
"""

BLOCK = [(19.3, 12.2), (1.8, 14.2), (-10.7, 15.6), (-10.8, 13.3), (-14.5, 13.6), (-16.8, -4.9), (-11.0, -5.6),
         (-10.5, -4.3), (-5.3, -4.9), (-4.7, -3.7), (7.4, -5.0), (7.5, -5.8), (12.2, -6.1), (18.7, -6.4), (19.8, 5.1)]
STAIR = [(12.2, -6.0), (11.3, -13.0), (13.0, -15.2), (16.0, -15.3), (18.0, -13.8), (18.8, -6.0)]
IVY = [(-20.6, -5.5), (-21.2, -8.5), (-20.6, -11.3), (-18.8, -13.4), (-16.0, -14.4), (-13.0, -14.3), (-10.5, -13.0),
       (-9.0, -10.8), (-8.6, -8.0), (-8.9, -4.6), (-16.8, -4.6)]
NORTH = [(1.8, 14.2), (19.3, 12.2), (19.8, 19.0), (2.5, 21.1)]
CAFE = [(26.2, -0.4), (35.3, -1.2), (36.1, 7.5), (27.0, 8.3)]
LINK = [(19.8, 5.1), (26.7, 4.6), (27.0, 8.3), (28.1, 8.2), (28.4, 11.5), (19.3, 12.2)]
WAY = [(5.3, -11.8), (6.5, -10.9), (8.2, -10.9), (9.2, -11.4), (9.6, -12.7), (9.0, -17.8), (7.8, -22.6), (4.0, -21.6),
       (5.1, -16.6)]
ENTRY = [(6.5, -26.5), (7.3, -26.3), (8.0, -25.9), (8.6, -24.6), (8.5, -23.3), (7.8, -22.2), (6.4, -21.4), (4.0, -21.3),
         (2.6, -21.6), (1.4, -21.9), (0.7, -22.5), (0.0, -23.5), (0.1, -24.6), (0.5, -25.2), (1.3, -25.9), (2.3, -26.2)]
CAGE = (-18.0, -7.2)


def draw(h):
    s = h.site(90)
    R = lambda pts: s.ring([(e, -n) for e, n in pts])
    C = lambda c, r, n=16: s.circle(c[0], -c[1], r, n)
    part = h.part
    p = [
        part(R(BLOCK), 0, 12),
        part(R([(-13.8, 12.6), (18.4, 9.2), (18.0, 5.6), (-14.3, 9.0)]), 12, 12.9),      # the strip of roof plant
        part(C((0.6, 2.2), 4.0, 16), 12, 14.0, 1.2, 'dome'),                          # glass dome over the hall
        part(R(STAIR), 0, 11.2),                                                         # glazed stair bay
        part(R([(11.6, -5.7), (10.7, -13.2), (12.7, -15.8), (16.2, -15.9), (18.6, -14.1), (19.4, -5.7)]), 11.2, 12.4),
        part(R(IVY), 0, 5),                                                              # its walls lean in
        part(R([(e + (-14.8 - e) * 0.13, n + (-8.5 - n) * 0.13 if n < -8 else n) for e, n in IVY]), 5, 8),
        part(R([(-16.8, -4.6), (-9.6, -5.4), (-9.7, -7.4), (-16.6, -7.2)]), 8, 10.6),      # the long window over it
        part(R([(-17.0, -4.6), (-9.2, -5.4), (-9.3, -8.2), (-16.8, -8.0)]), 10.6, 11.0),   # its awning
        part(C(CAGE, 1.8), 0, 17.5, 1.9, 'dome'),                                        # the cage of the spiral stair
        part(C(CAGE, 0.15, 6), 17.4, 19.0),
        part(C((-10.2, -2.0), 0.7, 8), 12, 15.6),                                       # the robot soldier
        part(R(NORTH), 0, 8),
        part(R(LINK), 0, 4),
        part(R(CAFE), 0, 6),
        part(R([(34.6, -1.14), (35.3, -1.2), (36.1, 7.5), (35.4, 7.56)]), 6, 7.5, 1.0, 'round'),   # its curved gable
        part(R(WAY), 0, 4.5),
        part(C((7.0, -17.0), 1.0, 10), 4.5, 5.1, 0.6, 'dome'),
        part(C((6.4, -19.6), 1.0, 10), 4.5, 5.1, 0.6, 'dome'),
        part(R(ENTRY), 0, 6.6),
        part(R([(2.2, -26.0), (6.6, -26.2), (6.2, -27.8), (2.8, -27.6)]), 3.2, 3.8),       # canopy over the door
    ]
    return {
        'o': [R(BLOCK), R(STAIR), R(IVY), R(NORTH), R(LINK), R(CAFE), R(WAY), R(ENTRY)],
        'p': p,
        'v': 25,   # looking north-north-east: the cage and the ivy-clad room on the left, the entrance on the right
        'g': [
            '..#........',
            '.###.......',
            '#.#.#......',
            '#.#.#..#...',
            '#########..',
            '###########',
            '######.#.##',
            '###########',
            '####.##.###',
            '####.##.###',
        ],
    }
