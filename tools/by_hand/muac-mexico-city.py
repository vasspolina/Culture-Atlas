"""MUAC, Museo Universitario Arte Contemporáneo, Centro Cultural Universitario, UNAM, Mexico City
(Teodoro González de León, opened 2008).

Footprint from OpenStreetMap (way 264036412, "Museo Universitario de Arte Contemporáneo (MUAC)", architect González de
León, start_date 2008), which the pin sits inside: a straight south front of about 68 m on the plaza, curved east and
west sides, small blocks projecting north. Photographs: three views of the south front from the plaza (bluffton.edu,
"University Museum of Contemporary Art (MUAC)", images 3507, 3505, 3488): the great glass plane leaning out over a
planted strip, its top edge rising from near the ground at the west end to the full height at the east, where the
entrance stands under a tall concrete frame with a louvred glass roof, closed on the east by a blind concrete wall.
Published (Spanish Wikipedia, Cultura Colectiva, Chilango): the inclined glass front about 70 m long, leaning at
45 degrees, facing the main plaza to the south; galleries on a 12 m module, 6, 9 or 12 m high, on the plaza level;
blind concrete volumes at varied heights on the west, a curved volume on the east; 13,947 m2 built on two levels (the
lower one below the plaza). No overall height is published: the front's 14 m at the entrance, 4.5 m at its west end
and the 9 and 12 m roofs behind are estimated from the photographs and the 6/9/12 m gallery module.
`along` runs east, about 4 degrees south of east, with the south front; `out` runs south, square to it, from the pin.
The glass plane is drawn as slices stepping up eastwards, each layer reaching further south (45 degrees: a metre
forward for every metre up) so that its top edge stands on the outline.
"""


def draw(h):
    s = h.site(94)
    part = h.part
    R = s.ring
    p = []
    FRONT = 46.0                      # the south front, as the outline draws it (out)
    BACK = 30.0                       # where the roof behind the glass meets the galleries

    # The glass plane: slices from the low west end (a = -27) to the entrance (a = 28).
    a0, a1, n = -27.0, 28.0, 8
    for i in range(n):
        x0 = a0 + (a1 - a0) * i / n
        x1 = a0 + (a1 - a0) * (i + 1) / n
        H = round(4.5 + 9.5 * (i + 0.5) / n, 1)
        layers = max(1, round(H / 3.5))
        for k in range(layers):
            z0, z1 = H * k / layers, H * (k + 1) / layers
            reach = FRONT - (H - z1)          # the glass at the top of this layer
            p.append(part(s.box(x0, x1, BACK - 2.0, reach), round(z0, 2), round(z1, 2)))
    # The low west tip, between the glass and the curved west side.
    p.append(part(R([(-34.0, 30.0), (-27.0, 30.0), (-27.4, 46.0), (-27.7, 39.3), (-30.7, 35.8)]), 0, 3.0))

    # The entrance: the tall concrete frame with its louvred glass roof, the glazed hall set back under it,
    # and the blind wall that closes it on the east.
    p.append(part(s.box(28.0, 41.0, 31.0, 36.0), 0, 14.0))             # glazed entrance hall
    p.append(part(s.box(28.0, 41.0, 31.0, FRONT), 13.0, 15.0))         # the frame's roof over the forecourt
    p.append(part(R([(41.0, 28.0), (49.0, 28.0), (47.0, 35.3), (41.0, 45.6)]), 0, 15.0))   # the east wall

    # The galleries behind: one body at 9 m over the footprint north of the glass.
    body = [(-34.0, 30.0), (49.0, 30.0), (50.8, 23.0), (52.1, 7.5), (49.6, -7.3), (44.4, -17.4), (46.0, -27.1),
            (37.0, -29.7), (36.6, -27.9), (23.9, -37.3), (13.2, -40.9), (13.4, -47.2), (14.7, -51.5), (0.2, -51.4),
            (0.5, -40.6), (-1.2, -40.4), (-1.4, -49.0), (-15.4, -48.4), (-15.2, -38.3), (-26.2, -30.4), (-37.5, -30.2),
            (-37.4, -25.4), (-28.4, -25.7), (-33.2, -18.9), (-36.2, -12.6), (-38.5, -4.9), (-50.4, -5.2), (-50.2, 7.4),
            (-40.1, 7.8), (-39.6, 16.6), (-36.5, 26.8)]
    p.append(part(R(body), 0, 9.0))
    # The 12 m galleries in the middle, on the 12 m module.
    p.append(part(s.box(-24.0, 0.0, -24.0, 18.0), 9.0, 12.0))
    p.append(part(s.box(12.0, 36.0, -24.0, 18.0), 9.0, 12.0))
    # The west side: blind concrete volumes at varied heights, in a north-south row.
    p.append(part(s.box(-50.2, -38.5, -5.0, 7.4), 0, 6.0))
    p.append(part(s.box(-38.0, -28.0, -10.0, 4.0), 9.0, 12.0))
    p.append(part(s.box(-36.0, -26.0, 10.0, 26.0), 0, 9.0))
    # The curved east volume.
    p.append(part(R([(44.4, -17.4), (49.6, -7.3), (52.1, 7.5), (50.8, 23.0), (48.0, 28.0), (40.0, 28.0),
                     (40.0, -17.4)]), 9.0, 12.0))
    # The small blocks projecting north.
    p.append(part(s.box(0.3, 14.0, -51.4, -40.6), 9.0, 10.5))
    p.append(part(s.box(-15.3, -1.3, -48.8, -38.5), 9.0, 10.5))

    o = [s.at(a, b) for a, b in [(-27.4, 46.0), (41.0, 45.6), (47.0, 35.3)] + body[2:] + [(-30.7, 35.8), (-27.7, 39.3)]]
    o.append(o[0])
    mark = ['...........',
            '..........#',
            '........###',
            '.......####',
            '.....######',
            '....#######',
            '..#########',
            '###########']
    return {'o': [o], 'p': p, 'v': 15, 'g': mark}
