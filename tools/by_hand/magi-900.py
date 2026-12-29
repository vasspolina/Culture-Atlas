"""MAGI '900, Pieve di Cento: a grain silo of 1933 turned into a museum, with a tall windowless hall and a long wing added.

The silo stands to the north: a gabled block with a raised strip along its ridge and a taller gabled tower at its north end.
A dark glazed block with a glass lift tower joins it to the big grey hall; a long three-storey wing with blue panels closes
the east side, tied to the silo by a lower link (the museum's own history pages, Venturi Ingegneria, Finestre sull'Arte).

Plan: silo and hall from OpenStreetMap; both agree with Esri's aerial picture of 14 June 2025 once its lean is taken out. The
wing and the link are not mapped: their plan is the roof in that picture, moved back by the lean. Heights: the hall 23 m, the
silo's halves about 16 and 18 m (mean) and its tower 23 m are the regional map's volumes as passed on by EUBUCCO; the hall's
shadow in the picture gives 24 m and the lean of the silo's roofs agrees with the rest. The wing (14 m) is worked out from the
lean only. Estimated: the slope of the silo's roof, the height of its raised strip, the glazed block, the link and the entrance.
Left out: the sculptures, the pool, the plant on the roofs and the low blue wall on the street.

`along` runs south-east (126 degrees), away from the street; `out` runs south-west, from the silo to the hall.
"""


def draw(h):
    s = h.site(126, 44.7110, 11.3038)
    part, box = h.part, s.box
    p = [
        # The silo: gabled, ridge running north-east to south-west.
        [[box(-26.4, -3.3, -23.4, -5.8)], 0, 18.3, 3.8, 'gabled', 126, 0],
        # The raised strip on the ridge and the tower at the north end.
        part(box(-17.8, -11.2, -23.4, -5.8), 14, 21),
        [[box(-18.2, -10.8, -28.0, -21.6)], 0, 23.5, 1.8, 'gabled', 126, 0],
        # The glazed block between silo and hall, and the lift tower in front of it.
        part(box(-19.5, 7.3, -5.8, 5.4), 0, 19),
        part(box(-19.5, -6.5, -0.5, 5.4), 19, 21),
        part(box(-23.0, -19.5, 1.4, 5.4), 0, 22),
        # The entrance.
        part(box(-33.0, -19.5, -4.5, 5.4), 0, 4.5),
        # The hall.
        part(box(-31.7, 7.3, 5.4, 20.6), 0, 23),
        # The link and the long wing.
        part(box(-3.3, 11.5, -10.6, -5.8), 0, 12.5),
        part(box(7.3, 11.5, -5.8, 7.5), 0, 12.5),
        part(box(11.5, 24.8, -31.0, 22.0), 0, 14),
    ]
    ring = s.ring([(-26.4, -23.4), (-18.2, -23.4), (-18.2, -28), (-10.8, -28), (-10.8, -23.4), (-3.3, -23.4), (-3.3, -10.6),
                   (11.5, -10.6), (11.5, -31), (24.8, -31), (24.8, 22), (11.5, 22), (11.5, 7.5), (7.3, 7.5), (7.3, 20.6),
                   (-31.7, 20.6), (-31.7, 5.4), (-33, 5.4), (-33, -4.5), (-26.4, -4.5)])
    # Its mark: the tower and gable of the silo on the left, the dark recess, the blank hall on the right.
    mark = ['..#........',
            '.###...####',
            '.#.#.#.####',
            '.#.#.#.####',
            '#######.###',
            '##.##.#####',
            '#######.###',
            '##.##.#####',
            '###########',
            '##.##..####']
    return {'o': [ring], 'p': p, 'v': 150, 'g': mark}
