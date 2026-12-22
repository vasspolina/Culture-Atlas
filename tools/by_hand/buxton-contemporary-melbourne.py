"""Buxton Contemporary, University of Melbourne Southbank campus, 156 Southbank Boulevard, Melbourne.

The record is a museum run by the University of Melbourne (organisation rule: drawn as the building the museum
occupies, OpenStreetMap relation 17140476 'Buxton Contemporary (868)', ref:unimelb 868). Fender Katsalidis, opened
2018: a single-storey red-brick heritage shed (about 1916; its old entrance is the main entry again, with a video art
screen box above it) wrapped around and in front of a new two-storey gallery clad in folded zinc. GFA 1,770 m2
(published, Fender Katsalidis).

Sources: OpenStreetMap outline (relation 17140476, outer way 33542409), taken as right: it matches Esri aerial
imagery; the aerial shows a band of low hipped roof along the west side, the pointed north end and the east side,
and a flat roof with solar panels and plant over the middle and south (the new block). Photographs from Fender
Katsalidis's project page: the brick shed and screen box from the street, and the zinc block's south face over the
forecourt. Heights are estimates from those photographs: brick eave 5.5 m, shed ridge about 8 m (OpenStreetMap gives
6 m for the whole), screen box 9.5 m, zinc block 12 m. Where the shed band ends and the zinc block begins is read
off the aerial, to a few metres.

Frame: h.site(13.4) at the pin; `along` runs north-north-east with the long west wall, `out` runs east-south-east.
"""


def draw(h):
    s = h.site(13.4)
    P = h.part
    eave, ridge = 5.5, 8.0
    outline = s.ring([(31.2, -1.0), (5.5, 16.1), (2.6, 18.0), (2.1, 18.9), (-2.0, 13.2), (-27.6, 13.2), (-27.6, -6.7),
                      (-26.6, -6.7), (-26.6, -17.0), (16.7, -17.0), (22.8, -13.6)])
    parts = [
        # the heritage brick shed, a band of hipped roof around the new block
        P(s.ring([(-12, -17), (16.7, -17), (14, -9), (-12, -9)]), 0, ridge, ridge - eave, 'hipped'),             # west
        P(s.ring([(16.7, -17), (22.8, -13.6), (31.2, -1), (22, -2), (14, -9)]), 0, ridge, ridge - eave, 'hipped'),  # north end
        P(s.ring([(31.2, -1), (5.5, 16.1), (2.1, 18.9), (-2, 13.2), (8, 7), (22, -2)]), 0, ridge, ridge - eave, 'hipped'),  # north-east
        P(s.ring([(-2, 13.2), (-25, 13.2), (-25, 7), (8, 7)]), 0, ridge, ridge - eave, 'hipped'),                 # east
        # the screen box over the old entrance, in the corner of the shed
        P(s.box(-4.5, 1.5, 8.5, 14.0), 0, 9.5),
        # the new zinc gallery: two storeys inside the shed and out to the forecourt on the south
        P(s.ring([(-26.6, -17), (-26.6, -6.7), (-27.6, -6.7), (-27.6, 7), (-12, 7), (8, 7), (22, -2), (14, -9),
                  (-12, -9), (-12, -17)]), 0, 12.0),
        # its upper storey, folded zinc, standing a little proud of the lower one on the forecourt side
        P(s.box(-28.4, -20, -17, 7), 5.5, 12.0),
        # plant on the roof at the south end
        P(s.box(-24, -19, -8, 2), 12.0, 13.8),
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 290,
        'g': [
            '...........',
            '....#######',
            '.####.#.#.#',
            '.#..#.#.#.#',
            '.####.....#',
            '####.######',
            '#..#.#....#',
            '#..#.#....#',
            '#..#.#....#',
            '#..#.#....#',
            '###########',
        ],
    }
