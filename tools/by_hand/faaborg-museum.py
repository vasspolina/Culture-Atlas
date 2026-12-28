"""Faaborg Museum: Carl Petersen's museum of 1915 for the Funen painters, on a plot 9 m wide behind a narrow front on Groennegade
(faaborgmuseum.dk). A small pavilion with a steep hipped roof and one arched door on the street; behind it, under one tall tiled roof,
the first room, the domed octagon and the great hall; then a low narrow row of cabinets. Later rooms carry the line on to the east,
and the half-timbered factory wings round the court, now with the entrance, belong to it too.

Measured: the plan, from OpenStreetMap, which maps all of these as the museum; it agrees with Petersen's own plan and with Esri's aerial.
From Petersen's drawings (section, plan, street elevation), scaled by the mapped length of the tall part: eaves 4.4 m, ridge 10,
low side roofs, cabinets 3.4 to 4.9.
Seen in photographs: the street front from both sides, the court through the gate, the garden side with the tall studio window.
Estimated: heights of the court wings, the studio and the long east gallery; the lean-to toward the court, read from the aerial.
Left out: the white house on Oestergade with the gate (mapped apart, not a museum room), the chimney of the factory, skylights.

`along` runs east (bearing 90), away from the street; `out` runs south.
"""


def draw(h):
    s = h.site(90, 55.0945, 10.2476)
    r, b, part = s.ring, s.box, h.part

    def slope(pts, base, low, top, fall):
        q = part(r(pts), base, top, top - low, 'skillion')
        q[5] = fall
        return q

    EAVE, TOP = 4.4, 10.0
    p = [  # the pavilion and the tall part: one roof, hipped to the street
         part(r([(-47.1, -14.4), (-12.7, -13.7), (-13.0, -4.6), (-47.3, -5.3)]), 0, EAVE),
         slope([(-47.1, -14.4), (-42.6, -9.75), (-47.3, -5.3)], EAVE, EAVE, TOP, 270),
         slope([(-47.1, -14.4), (-12.7, -13.7), (-12.85, -9.15), (-42.6, -9.75)], EAVE, EAVE, TOP, 1.2),
         slope([(-47.3, -5.3), (-13.0, -4.6), (-12.85, -9.15), (-42.6, -9.75)], EAVE, EAVE, TOP, 181.2),
         # the low piece beside the pavilion on the street, and the lean-to to the court
         slope([(-47.3, -5.3), (-47.6, -1.4), (-42.0, -0.7), (-42.0, -5.2)], 0, 3.4, 6.2, 270),
         slope([(-42.0, -5.2), (-13.0, -4.6), (-12.0, 1.0), (-19.5, 1.0), (-42.0, -0.7)], 0, 3.0, EAVE, 181.2),
         # the cabinets
         part(r([(-12.9, -10.1), (22.0, -7.9), (21.7, -3.2), (-13.0, -5.2)]), 0, 4.9, 1.5, 'gabled'),
         # the factory wings round the court: east wing, south wing
         part(r([(-19.5, 1.0), (-12.0, 1.0), (-13.1, 10.5), (-16.8, 25.9), (-25.2, 23.9), (-23.5, 17.8), (-21.3, 8.8)]), 0, 5.4),
         part(r([(-19.3, 0.6), (-11.8, 1.4), (-16.8, 25.9), (-25.2, 23.9)]), 5.4, 9.2, 3.8, 'gabled'),
         part(r([(-42.6, 12.9), (-23.5, 17.8), (-25.1, 24.1), (-44.2, 19.2)]), 0, 8.0, 3.4, 'gabled'),
         slope([(-44.2, 19.2), (-32.8, 22.1), (-33.9, 26.5), (-47.7, 23.2)], 0, 3.2, 4.6, 194.4),
         # between the court and the garden, along the cabinets
         part(r([(-13.0, -5.2), (8.5, -4.0), (8.3, 4.2), (-11.4, 3.4)]), 0, 7.0, 2.6, 'gabled'),
         # the studio: a tall wall to the garden under an uneven roof, steep to the south, slight to the north
         part(r([(8.5, -8.8), (22.2, -7.9), (20.0, 4.8), (8.3, 4.2)]), 0, 5.6),
         slope([(8.3, 4.2), (20.0, 4.8), (20.8, 0.2), (8.4, -0.4)], 5.6, 5.6, 8.6, 177),
         slope([(8.5, -8.8), (22.2, -7.9), (20.8, 0.2), (8.4, -0.4)], 5.6, 6.4, 8.6, 357),
         # its veranda
         part(r([(10.2, 4.3), (16.0, 4.5), (15.8, 7.9), (14.2, 9.5), (11.8, 9.6), (10.0, 7.6)]), 0, 2.9),
         part(r([(10.2, 4.3), (16.0, 4.5), (15.8, 7.9), (14.2, 9.5), (11.8, 9.6), (10.0, 7.6)]), 2.9, 4.0, 1.1, 'pyramidal'),
         # the flat link and the long east gallery
         part(r([(12.2, -16.4), (21.9, -16.0), (21.6, -10.1), (22.2, -7.9), (11.8, -8.5)]), 0, 3.6),
         part(r([(22.0, -18.7), (75.8, -16.5), (75.4, -7.9), (21.6, -10.1)]), 0, 6.6, 3.0, 'gabled')]
    # The door on the street: its two short columns and the steps.
    p += [part(s.circle(-47.4, -9.85 + x, .35, 12), 0, 2.4) for x in (-1.15, 1.15)] + [part(b(-48.2, -47.2, -11.3, -8.4), 0, .3)]
    outline = r([(-47.1, -14.4), (-12.7, -13.7), (-12.9, -10.1), (11.8, -8.4), (12.2, -16.4), (21.9, -16.0), (22.0, -18.7), (75.8, -16.5), (75.4, -7.9),
                 (21.9, -10.1), (22.2, -7.9), (20.0, 4.8), (16.0, 4.5), (15.8, 7.9), (14.2, 9.5), (11.8, 9.6), (10.0, 7.6), (10.2, 4.3), (-11.4, 3.4),
                 (-13.1, 10.5), (-16.8, 25.9), (-32.8, 22.1), (-33.9, 26.5), (-47.7, 23.2), (-42.6, 12.9), (-23.5, 17.8), (-21.3, 8.8), (-19.5, 1.0),
                 (-42.0, -0.7), (-47.6, -1.4)])
    # Its mark: the pavilion on the street, the steep roof over the arched door with its two columns.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.####.####.',
            '.###...###.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.#########.']
    # From the street, a little south of the axis.
    return {'o': [outline], 'p': p, 'v': 75, 'g': mark}
