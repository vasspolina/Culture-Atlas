"""The Broadway, Barking: the former assembly hall of Barking Town Hall, designed in 1936 by Herbert Jackson and Reginald
Edmonds and finished about 1960, with the glazed foyer added to its front for the reopening of 2004 (dates: Rooff, the
builders). It stands clear of the town hall behind it, joined only by low links, which are left out with the town hall.

Measured: heights from the Environment Agency's open 1 m laser survey, above the pavement in front (7.6 m above sea
level): foyer 11.4, its set-back roof strip 12.1, hall 13.6, stage end 14.2, lower back 8.5, corner block 10.8, annex on
the south side 4.8, the raised terrace 1.6. The survey lies 3.5 m north of the map, corrected here. Plan: the foyer's
from OpenStreetMap (way 414653547, which draws theatre and town hall as one); the hall's from the survey and the aerial,
because the map takes in paved ground on both its long sides.
Not seen: the back and the north side at ground level. The theatre has been shut since 2024 for the removal of weak
concrete panels (RAAC): the drawing shows it as surveyed and photographed before that work.

`along` runs from the Broadway through the foyer to the stage (bearing 52); `out` runs towards the leisure centre.
"""


def draw(h):
    s = h.site(52, 51.5354, 0.0779)
    part, box, ring = h.part, s.box, s.ring
    p = [
        part(ring([(-6.7, -28.6), (2.7, -28.6), (2.7, -25.8), (4, -25.8), (4, -8.1), (.8, -8.1), (.8, -4.8), (-6.7, -4.8)]), 0, 11.4),
        part(box(1.2, 4, -25.8, -8.1), 11.4, 12.1),                     # set-back strip on the foyer's roof
        part(box(4, 10, -28.6, -4.6), 0, 11.5),                         # front of the old hall
        part(box(10, 31, -28.8, -4.4), 0, 13.6),                        # hall
        part(box(31, 38.6, -28.8, -4.4), 0, 14.2),                      # stage
        part(box(38.6, 42.4, -28.4, -9), 0, 8.5),
        part(box(38.6, 43.6, -9, -4.4), 0, 10.8),
        part(box(14.2, 29, -4.4, -.4), 0, 4.8),                         # annex
        part(box(-9, -6.7, -21.5, -4.8), 0, 1.6),                       # terrace in front of the foyer
    ]
    # The foyer's front: a framed box, a row of small windows, the great glazed wall, terrace and doors.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.........#',
            '###########',
            '#.........#',
            '###########',
            '#.........#',
            '#...#######',
            '#...#######']
    o = [ring([(-9, -21.5), (-6.7, -21.5), (-6.7, -28.6), (2.7, -28.6), (2.7, -25.8), (4, -25.8), (4, -28.6), (10, -28.8),
               (38.6, -28.8), (42.4, -28.4), (42.4, -9), (43.6, -9), (43.6, -4.4), (29, -4.4), (29, -.4), (14.2, -.4),
               (14.2, -4.4), (4, -4.6), (4, -8.1), (.8, -8.1), (.8, -4.8), (-9, -4.8)])]
    return {'o': o, 'p': p, 'v': 75, 'g': mark}
