"""Muuratsalo Experimental House, Melalammentie 2, Jyväskylä (Alvar and Elissa Aalto, 1952-54; guest wing 1953).

From Aalto's ground plan "Koetalo, Muuratsalo, pohjapiirros 1/50" (1952-53) and section B-B (20.6.1952), both on
ArchEyes, and photographs on the same page: the view in through the courtyard's open south-west side, the view from the
west corner and an aerial from the hill to the east. The plan gives the main block as 14.27 by 14.41 m, the courtyard
opening as 4.35 m beside a 2.65 m wall stub, the bedroom wing as 7.27 m wide and the guest wing as 7.8 by 3.6 m; the
studio wing's depth (4.6 m) is read off the plan at its scale. OpenStreetMap's outline (way 1341918201) matches the
plan within half a metre, guest wing and link included, so it is kept as the outline and as the frame. Heights are
estimated from the photographs, scaled by the courtyard door (taken as 2.1 m) and the section (studio about 3.9 m
where it is cut): the studio wing's single slope from about 5.6 m at its west end down to 3.5 m, the bedroom wing from
3.9 m at the courtyard down to 3.1 m, the courtyard walls rising to about 6.2 m at the west corner, where the slatted
opening in the north-west wall stands. The guest wing's roof is not seen in any photograph used: drawn flat at 3 m.
The smoke sauna, 90 m north on the shore, is not drawn.
`along` runs from the north corner of the block south-east along the studio wing; `out` runs south-west from it,
across the courtyard toward the lake.
"""


def draw(h):
    s = h.site(121.5, 62.1148842, 25.7449386)   # the block's north corner, as OpenStreetMap maps it
    part = h.part
    SE, NW = 121.5, 301.5                        # bearings along the studio wing
    SW, NE = 211.5, 31.5                         # bearings across it
    W, D = 14.4, 13.9                            # the main block, along by out
    p = []

    def slope(ring, base, hi, lo, falls):
        return [[ring], base, hi, round(hi - lo, 2), 'skillion', falls, 0]

    # The studio wing across the back of the courtyard: one slope, falling to the south-east, brick on the courtyard side.
    p.append(slope(s.box(0, W, 0, 4.6), 0, 5.6, 3.5, SE))
    # The bedroom wing down the south-east side: its roof falls away from the courtyard.
    p.append(slope(s.box(6.9, W, 4.6, D), 0, 3.9, 3.1, SE))
    # The north-west courtyard wall, rising toward the west corner, with the slatted opening in its middle.
    p.append(slope(s.box(0, 0.5, 4.6, 7.6), 0, 5.2, 4.4, NE))
    p.append(part(s.box(0, 0.5, 7.6, 11.0), 0, 1.0))
    for i in range(6):
        o = 7.75 + i * 0.6
        p.append(slope(s.box(0.15, 0.35, o, o + 0.15), 1.0, round(5.2 + (o - 7.6) * 0.17, 2), round(5.2 + (o - 7.6) * 0.17 - 0.1, 2), NE))
    p.append(slope(s.box(0, 0.5, 11.0, D), 0, 6.2, 5.8, NE))
    # The tall stub of the south-west wall at the west corner, its top falling toward the courtyard's open side.
    p.append(slope(s.box(0, 2.65, D - 0.5, D), 0, 6.2, 5.0, SE))
    # The low hearth in the middle of the courtyard.
    p.append(part(s.box(3.2, 4.6, 8.1, 9.5), 0, 0.3))
    # The link from the kitchen to the guest wing, and the timber guest wing on its posts among the rocks.
    p.append(part(s.ring([(14.4, 4.5), (14.4, -1.3), (16.3, -1.3), (16.3, 4.5)]), 0, 2.7))
    p.append(part(s.box(15.5, 22.9, -4.0, 0.4), 0, 3.0))
    # The outline OpenStreetMap maps (way 1341918201), in this frame.
    o = s.ring([(14.4, 4.5), (14.4, 13.9), (0, 13.9), (0, 0), (14.4, 0), (14.4, -1.3), (15.5, -1.3), (15.5, -4.0),
                (22.9, -4.0), (22.9, 0.4), (16.3, 0.4), (16.3, 4.5)])
    # Its mark: the view in through the open side, the tall white stub at the left, the brick studio face behind with
    # its sloping roof and window, the bedroom wing's end at the right.
    mark = ['##.........',
            '###........',
            '###........',
            '###.##.....',
            '###.####.##',
            '###.#######',
            '###.#..####',
            '###.#..####',
            '###.#######',
            '###########']
    # Seen from the lake side, as in the photographs: the camera looks north-east into the courtyard.
    return {'o': [o], 'p': p, 'v': 31, 'g': mark}
