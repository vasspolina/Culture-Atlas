"""St George's Guildhall, 29 King Street, King's Lynn: the fifteenth-century brick guildhall, now a theatre: one long hall under a
single steep roof with its gable to the street, a lower roofed part behind it and a small wing on the yard side.

Measured: plan, ridges and eaves, from the Environment Agency's open 1 m laser survey (first return), moved 2 m north to fit
OpenStreetMap's buildings (the Guildhall is way 493914423). Heights are above the King Street pavement (5.4 m above sea level).
Estimated: the eaves of the parts behind the hall, read where the survey's roof slopes meet the walls.
Seen: the street gable, part of the yard side, and the roofs from the air, all before the present works.
The hall has been closed since the end of November 2025 for repair and refurbishment, and is due to reopen in 2028 (the
borough council's newsletter of August 2026); the roof is being mended, not altered. This is the hall as it stood before.
Left out: the gateway building beside the front (another owner's in the published plans, though OpenStreetMap takes it in),
the long row of warehouses towards the river, the barns on the north side, and the hall's buttresses, whose places are not sure.

`along` runs from the river side towards King Street (bearing 97.8), `out` runs south to the yard, metres from h.site's point.
"""


def draw(h):
    s = h.site(97.8, 52.7555, 0.393409)
    box = s.box
    def roof(r, top, rise, falls): return [[r], 0, top, rise, 'gabled', falls, 0]
    p = [
        roof(box(-14, 20.4, -4.4, 6.4), 13.3, 4.8, 187.8),        # the hall
        roof(box(-18.7, -14, -4, 5.6), 9.7, 3.2, 187.8),          # lower part behind
        roof(box(-27.2, -14.3, 5.6, 10.9), 6.8, 1.6, 187.8),      # wing on the yard
        h.part(box(-7.9, 1, 6.4, 9.2), 0, 2.8),                   # single-storey room on the yard
    ]
    outline = s.ring([(-18.7, -4), (-14, -4), (-14, -4.4), (20.4, -4.4), (20.4, 6.4), (1, 6.4), (1, 9.2), (-7.9, 9.2), (-7.9, 6.4), (-14.3, 6.4), (-14.3, 10.9), (-27.2, 10.9), (-27.2, 5.6), (-18.7, 5.6)])
    # The street gable: the great window over two arched doors and the notice window between them.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.###...###.',
            '###.....###',
            '###.....###',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#####..#']
    return {'o': [outline], 'p': p, 'v': 305, 'g': mark}
