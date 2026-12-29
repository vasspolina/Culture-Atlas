"""The History Museum of Bosnia and Herzegovina, Sarajevo: built as the Museum of the Revolution to the design of Boris
Magaš, Edo Šmidihen and Radovan Horvat, 1959 to 1963.

A windowless stone-clad block held up on thin steel columns over a glass hall, on a stone plinth beside the main road. A
long low glass wing runs south from under the block, with a closed pavilion on its west side, round a sunken garden.

Measured: the outline of the block, wing and pavilion from OpenStreetMap; the plinth and the skylights from Esri's aerial
picture, set against that outline. Seen in photographs: the block from the street, from the east and from the
south-east when new, and the hall under it (architectuul.com, oris.hr, the museum's own site, Flickr).
Estimated: every height, scaled from the photographs against the block's mapped width of 29.6 m; the places of the
columns and of the glass hall. The pavilion is known from above only.

`along` runs east along the road; `out` runs south, away from it. The origin is the pin.
"""


def draw(h):
    s = h.site(86.3, 43.8549367, 18.4009044)
    part = h.part
    T, B, C = 2.6, 6.9, 15.0     # the plinth, the block's underside, its top
    p = [
        # The plinth: under the block, the terrace on the east, the strip on the west, and under the wing.
        part(s.box(-21.5, 23.6, -42.2, -13.0), 0, T),
        part(s.box(5.2, 23.6, -13.0, 12.0), 0, T),
        part(s.box(-22.2, -20.0, -13.0, 12.7), 0, T),
        part(s.box(-5.3, 5.2, -13.0, 33.8), 0, T),
        # The block, and the ring of skylights round the middle of its roof.
        part(s.box(-15.0, 14.6, -41.6, -14.1), B, C),
        part(s.box(-10.4, 7.9, -37.4, -18.4), C, C + 0.35),
        part(s.box(-6.8, 5.0, -34.4, -22.0), C + 0.35, C + 0.8),
        # The glass hall beneath it, and the closed core in the hall.
        part(s.box(-6.5, 6.5, -34.0, -13.0), T, B),
        part(s.box(-9.5, -6.5, -30.0, -22.0), T, B),
        # The glass wing, and the thin roof that runs past its walls.
        part(s.box(-4.9, 4.7, -14.0, 33.4), T, 5.7),
        part(s.box(-5.4, 5.2, -14.0, 33.8), 5.7, 6.3),
        # The pavilion, and the flue on its roof.
        part(s.box(-20.2, -5.3, 12.7, 23.2), 0, 7.2),
        part(s.box(-18.6, -17.0, 16.0, 17.3), 7.2, 8.4),
        # The steps up from the park side, and those from the terrace into the wing.
        part(s.box(23.6, 24.8, -30.0, -21.0), 0, 2.0),
        part(s.box(24.8, 26.0, -30.0, -21.0), 0, 1.3),
        part(s.box(26.0, 27.2, -30.0, -21.0), 0, 0.6),
        part(s.box(5.2, 7.6, 6.0, 11.0), T, T + 0.6),
    ]
    # The steel columns, set in from the block's edge.
    for a in (-10.4, -0.2, 10.0):
        for o in (-37.0, -27.8, -18.6):
            if (a, o) != (-0.2, -27.8):
                p.append(part(s.box(a - 0.25, a + 0.25, o - 0.25, o + 0.25), T, B))
    outline = s.ring([(-21.5, -42.2), (23.6, -42.2), (23.6, 12.0), (5.2, 12.0), (5.2, 33.8), (-5.4, 33.8), (-5.4, 23.2), (-20.2, 23.2),
                      (-20.2, 12.7), (-22.2, 12.7), (-22.2, -13.0), (-21.5, -13.0)])
    # Its mark: the blind block floating over its columns, on the plinth.
    mark = ['###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '..#..#..#..',
            '..#..#..#..',
            '..#..#..#..',
            '###########',
            '###########']
    # From the park side at the road, looking south-west.
    return {'o': [outline], 'p': p, 'v': 238, 'g': mark}
