"""Tonhalle Zuerich, in the Kongresshaus Zuerich (concert halls Fellner & Helmer, 1895; Kongresshaus Haefeli Moser
Steiger, 1939; restored 2017 to 2021).

The Tonhalle's two concert halls stand in the north corner of the Kongresshaus block, at Claridenstrasse and
Gotthardstrasse; the 1939 Kongresshaus wraps them on the Beethovenstrasse and lake sides, and the whole block is one
building (OpenStreetMap relation 21997088, "Kongresshaus Zuerich", EGID 9011091). The record's pin falls on the roof of
the Grosser Saal. OpenStreetMap has no matched file for this record, so the outline and parts were read from the
OpenStreetMap API (December 2026) and are kept here in metres: the outline, the Grosser Saal under its copper hipped
roof (16.1 to 23.9 m), the 1895 front range on Claridenstrasse (17.4 m, copper hipped roof), the 1939 blocks (19.7 m
at Beethovenstrasse, the Kongresssaal under its rounded roof at 19.5 m, the low garden-hall wing on the quai). Their
heights, to the tenth of a metre, are the mapper's; they agree with the photographs. Left out: some twenty roof lights
under a metre high. Added from photographs (Wikimedia Commons: the corner of Claridenstrasse and Gotthardstrasse, 2011;
the Claridenstrasse entrance under its canopy; aerial view from the lake; views from General-Guisan-Quai): the two
pediments of the 1895 front, over the columned centre on Claridenstrasse and over the middle bay on Gotthardstrasse.
Their widths and heights are estimates (about 16 m and 8 m wide, peaks about 4 m and 3 m above the cornice).

`along` runs south-south-east (152.5 degrees) down Claridenstrasse from the corner at Gotthardstrasse towards
General-Guisan-Quai and the lake (the block ends at along = 111); `out` runs west-south-west along Gotthardstrasse to
Beethovenstrasse (out = 79).
"""

# The outline of the block, as (along, out).
OUTLINE = [(-1.0, 78.8), (34.2, 78.6), (54.8, 78.5), (54.8, 78.7), (55.3, 78.7), (92.2, 78.6), (110.9, 78.6), (110.9, 69.2), (106.6, 69.2), (106.4, 44.2), (94.4, 43.2), (94.3, 36.4), (100.9, 36.4), (100.7, 19.8), (100.7, 13.5), (100.7, 12.8), (100.5, 0.0), (85.4, 0.2), (85.4, -0.4), (81.6, -0.4), (81.6, -0.9), (81.0, -1.1), (76.5, -1.6), (72.0, -1.1), (71.1, -0.8), (71.1, -0.3), (59.8, -0.2), (51.8, -0.1), (49.8, -0.1), (49.8, -0.8), (49.5, -1.0), (37.9, -0.9), (37.6, -0.7), (37.6, -0.2), (36.1, -0.1), (28.1, 0.0), (27.5, -0.3), (26.3, -0.2), (26.3, -0.8), (24.8, -0.8), (24.3, -0.8), (24.2, -1.5), (13.5, -1.4), (13.5, -0.7), (12.4, -0.7), (11.5, -0.7), (11.5, -0.2), (10.2, -0.2), (9.5, 0.0), (0.0, -0.0), (0.2, 9.1), (0.2, 9.1), (0.1, 9.6), (-0.2, 9.6), (-0.2, 12.8), (-0.2, 13.4), (-0.2, 13.9), (-0.1, 18.5), (-0.1, 21.7), (4.9, 21.7), (5.0, 24.7), (4.7, 24.7), (5.0, 48.0), (5.3, 48.0), (5.3, 51.2), (-1.3, 51.2), (-1.1, 64.9)]

# OpenStreetMap's building parts of the block (ways 1578444328 to 1578444364): ring as (along, out), base, top,
# roof height, roof shape, roof direction, across.
PARTS = [
    ([(66.0, 7.6), (68.4, 7.6), (68.4, 11.0), (66.0, 11.1)], 10.2, 11.4, 0, 'flat', None, 0),  # 1578444328
    ([(15.3, 57.4), (16.3, 57.4), (16.8, 57.4), (22.0, 57.3), (22.7, 57.3), (22.8, 57.3), (23.6, 57.3), (23.7, 59.4), (23.7, 60.2), (22.3, 60.2), (22.3, 59.2), (17.8, 59.3), (17.8, 59.3), (17.8, 59.5), (17.8, 60.2), (15.4, 60.2), (15.4, 59.6)], 19.7, 23.9, 0, 'flat', None, 0),  # 1578444329
    ([(49.8, 49.8), (36.8, 49.9), (36.8, 47.5), (36.8, 45.1), (49.8, 45.1), (49.8, 47.5)], 16.1, 17.7, 0.9, 'gabled', None, 0),  # 1578444354
    ([(54.6, 65.6), (54.6, 62.1), (54.6, 62.1), (54.6, 62.0), (54.5, 58.4), (54.5, 58.4), (54.5, 58.3), (54.5, 54.7), (54.5, 54.7), (54.4, 51.0), (54.4, 47.4), (54.3, 43.9), (96.3, 45.2), (96.5, 45.2), (97.0, 45.3), (97.9, 48.2), (98.0, 48.4), (98.6, 51.3), (99.1, 54.6), (99.3, 57.9), (99.2, 61.3), (98.8, 64.6), (98.2, 67.5), (98.2, 67.7), (97.3, 70.7), (96.6, 70.7), (96.4, 70.7), (54.7, 72.8), (54.7, 69.3), (54.6, 65.7), (54.6, 65.7)], 16.1, 19.5, 2.3, 'round', None, 0),  # 1578444355
    ([(30.0, 59.4), (23.7, 59.4), (23.6, 57.3), (22.8, 57.3), (22.7, 57.3), (22.0, 57.3), (16.8, 57.4), (16.3, 57.4), (15.3, 57.4), (15.4, 59.6), (11.9, 59.5), (9.1, 59.5), (9.1, 50.9), (8.9, 13.3), (14.5, 13.2), (18.8, 13.2), (23.0, 13.1), (29.4, 13.0), (30.0, 58.5)], 16.1, 23.9, 3.0, 'hipped', None, 0),  # 1578444356
    ([(28.1, 0.0), (36.1, -0.1), (37.6, -0.2), (37.6, 13.0), (29.4, 13.0), (23.0, 13.1), (18.8, 13.2), (14.5, 13.2), (8.9, 13.3), (0.5, 13.4), (0.2, 9.1), (0.2, 9.1), (0.0, -0.0), (9.5, 0.0), (13.9, 0.0), (18.9, 0.0), (23.8, 0.0)], 0.0, 17.4, 2.1, 'hipped', None, 0),  # 1578444357
    ([(59.8, -0.2), (59.8, 0.6), (60.0, 11.5), (51.9, 11.6), (51.8, 0.6), (51.8, 0.3), (51.8, 0.0), (51.8, -0.1)], 0.0, 8.7, 0, 'flat', None, 0),  # 1578444358
    ([(85.4, -0.4), (85.4, 0.2), (100.5, 0.0), (100.7, 12.8), (100.7, 13.5), (100.7, 19.8), (86.4, 19.9), (86.4, 21.0), (60.1, 21.2), (60.0, 11.5), (59.8, 0.6), (59.8, -0.2), (71.1, -0.3), (71.1, -0.8), (72.0, -1.1), (76.5, -1.6), (81.0, -1.1), (81.6, -0.9), (81.6, -0.4)], 0.0, 10.2, 0, 'flat', None, 0),  # 1578444359
    ([(52.0, 13.9), (51.9, 11.6), (60.0, 11.5), (60.1, 21.2), (86.4, 21.0), (86.4, 19.9), (100.7, 19.8), (100.9, 36.4), (94.3, 36.4), (94.4, 43.2), (91.2, 43.0), (91.1, 43.0), (75.6, 41.9), (52.3, 42.1), (52.2, 32.2), (55.4, 32.2), (55.2, 13.9)], 0.0, 5.9, 0, 'flat', None, 0),  # 1578444360
    ([(106.7, 71.8), (106.6, 69.2), (110.9, 69.2), (110.9, 78.6), (92.2, 78.6), (55.3, 78.7), (55.3, 78.6), (55.3, 74.7), (77.8, 74.5)], 0.0, 12.0, 0, 'flat', None, 0),  # 1578444361
    ([(11.9, 59.5), (15.4, 59.6), (15.3, 57.4), (16.3, 57.4), (16.8, 57.4), (22.0, 57.3), (22.7, 57.3), (22.8, 57.3), (23.6, 57.3), (23.7, 59.4), (30.0, 59.4), (30.0, 58.5), (34.1, 58.5), (34.2, 78.6), (-1.0, 78.8), (-1.1, 64.9), (-1.3, 51.2), (5.3, 51.2), (9.1, 50.9), (9.1, 59.5)], 0.0, 19.7, 0, 'flat', None, 0),  # 1578444362
    ([(11.5, -0.2), (11.5, -0.7), (12.4, -0.7), (13.5, -0.7), (13.5, -1.4), (24.2, -1.5), (24.3, -0.8), (24.8, -0.8), (26.3, -0.8), (26.3, -0.2), (27.5, -0.3), (28.1, 0.0), (23.8, 0.0), (18.9, 0.0), (13.9, 0.0), (9.5, 0.0), (10.2, -0.2)], 0.0, 16.1, 0, 'flat', None, 0),  # 1578444363
    ([(34.1, 58.5), (30.0, 58.5), (30.0, 59.4), (23.7, 59.4), (23.6, 57.3), (22.8, 57.3), (22.7, 57.3), (22.0, 57.3), (16.8, 57.4), (16.3, 57.4), (15.3, 57.4), (15.4, 59.6), (11.9, 59.5), (9.1, 59.5), (9.1, 50.9), (5.3, 51.2), (5.3, 48.0), (5.0, 48.0), (4.7, 24.7), (5.0, 24.7), (4.9, 21.7), (-0.1, 21.7), (-0.1, 18.5), (-0.2, 13.9), (-0.2, 13.4), (-0.2, 12.8), (-0.2, 9.6), (0.1, 9.6), (0.2, 9.1), (0.5, 13.4), (8.9, 13.3), (14.5, 13.2), (18.8, 13.2), (23.0, 13.1), (29.4, 13.0), (37.6, 13.0), (37.6, -0.2), (37.6, -0.7), (37.9, -0.9), (49.5, -1.0), (49.8, -0.8), (49.8, -0.1), (51.8, -0.1), (51.8, 0.0), (51.8, 0.3), (51.8, 0.6), (51.9, 11.6), (52.0, 13.9), (50.2, 14.0), (50.3, 32.2), (52.2, 32.2), (52.3, 42.1), (75.6, 41.9), (91.1, 43.0), (91.2, 43.0), (94.4, 43.2), (106.4, 44.2), (106.6, 69.2), (106.7, 71.8), (77.8, 74.5), (55.3, 74.7), (55.3, 78.6), (55.3, 78.7), (54.8, 78.7), (54.8, 78.5), (34.2, 78.6)], 0.0, 16.1, 0, 'flat', None, 0),  # 1578444364
]


def draw(h):
    s = h.site(152.5, 47.3663127, 8.5379424)
    p = []
    for ring, base, top, roof, shape, direction, across in PARTS:
        p.append([[s.ring(ring)], base, top, roof, shape if roof > 0 else '', direction, across])
    # The pediment over the four columns of the Claridenstrasse entrance, its gable to the street.
    p.append(h.part(s.box(11, 27, 0, 18), 15.3, 19.5, 4.2, 'gabled'))
    # The smaller pediment over the middle bay of the Gotthardstrasse front.
    p.append(h.part(s.box(0, 10, 28.5, 36.5), 15.3, 18.3, 3.0, 'gabled'))
    # Its mark: the Claridenstrasse front, the pediment on its columns between the two brick corner bays.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    # Seen from the corner of Claridenstrasse and Gotthardstrasse: the entrance front with the Gotthardstrasse side.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 222, 'g': mark}
