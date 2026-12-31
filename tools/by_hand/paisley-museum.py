"""Paisley Museum, High Street: the sandstone museum and library of the nineteenth century with their later galleries, and the
west wing by AL_A, whose building work ended in February 2026 (reopening announced for early 2027).

To the street stands a low temple front with a columned porch, a round-ended west side and, on the right, the gabled wing of the
former library, now part of the museum. Behind rises a long gallery with a glazed ridge, then the upper galleries, a cluster of
slated ranges climbing the hill. The new wing curves up the slope on the west, clad in steel and glass, and meets the old front
in a red glass drum, the new entrance.
Measured: every old roof and the plan (Scottish Government open lidar, phase 5, 50 cm cells, flown before the new wing was built,
above the High Street pavement, 20.4 m above sea): front range 11.8 to 14.5, porch 13.6, round end 11.9, long gallery 14.6,
upper galleries 17.7, 18.9 and 20.2, library wing 13.6. The aerial photograph of the finished roofs was moved 2 m to fit them.
Seen: the finished west side from the street and the terrace (council and architects' pictures of 2025 and 2026), the whole from
the air on the finished roofs, the front with porch and library in older photographs.
Read off the photographs: the new wing's plan (aerial), its top at 13.6 (two readings that agree, from the people in a site
photograph and from the terrace doors) and the drum's at 12.1; the porch's columns, floor and steps. Estimated: the rebuilt
range on the east side, its height taken from the old one, and the flat roofs round it.
The hill rises about 9 m from the street to the terrace; heights are all from the street, so the back stands less high in truth.
Left out: Coats Observatory, a separate building up the hill, windows, urns, roof plant, solar panels, engaged columns.

`along` runs east with the front and `out` south towards the High Street, in metres.
"""


def draw(h):
    s = h.site(67, 55.8453, -4.43034)

    def poly(pts, base, top, roof=0, shape='', falls=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = falls
        return q

    def box(a0, a1, o0, o1, *more):
        return poly([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], *more)

    E, S = 67, 157
    p = [
        # The front range, its round west end, the long gallery behind and the low link to the library.
        box(-10.2, 24.0, 26.3, 38.2, 0, 14.5, 2.6, 'gabled', S),
        poly([(-10.2, 28.0), (-11.8, 28.3), (-13.2, 29.3), (-14.1, 30.8), (-14.4, 32.3), (-14.1, 33.8), (-13.2, 35.3),
              (-11.8, 36.3), (-10.2, 36.6)], 0, 11.9),
        box(-10.0, 23.8, 17.4, 26.3, 0, 14.6, 2.3, 'gabled', S),
        # The porch: its roof on four columns, the raised floor and the steps.
        box(3.0, 12.6, 32.0, 41.8, 10.2, 13.6, 1.8, 'gabled', E),
        box(3.2, 12.4, 38.2, 39.6, 0, 3.1), box(3.2, 12.4, 39.6, 40.3, 0, 2.5), box(3.2, 12.4, 40.3, 41.0, 0, 1.9),
        box(3.2, 12.4, 41.0, 41.8, 0, 1.3), box(3.2, 12.4, 41.8, 42.8, 0, .7),
    ]
    for a in (3.9, 6.4, 9.2, 11.7):
        p += [box(a - .6, a + .6, 40.3, 41.7, 0, 3.1), h.part(s.circle(a, 41.0, .45, 12), 3.1, 10.2)]
    p += [
        # The former library: two ranges along the street behind, the gabled wing to the street, the flat part beside it.
        box(24.0, 44.3, 14.6, 24.4, 0, 11.7, 2.3, 'gabled', S), box(24.0, 44.3, 24.4, 30.0, 0, 10.6, 1.3, 'gabled', S),
        box(24.0, 27.2, 30.0, 37.3, 0, 11.9),
        box(27.0, 36.9, 30.0, 47.4, 0, 13.7, 2.1, 'gabled', E), box(36.9, 45.6, 30.0, 43.4, 0, 11.7),
    ]
    # The upper galleries. Two ranges side by side, their gable ends over the long gallery.
    p += [
        poly([(-14.7, -12.2), (-6.4, -12.2), (-5.3, 17.5), (-13.3, 17.5)], 0, 17.7, 3.8, 'gabled', E),
        poly([(-6.4, -12.2), (1.2, -12.2), (2.7, 17.5), (-5.3, 17.5)], 0, 17.6, 3.3, 'gabled', E),
    ]
    # The highest range, turned 21 degrees, with three cross ranges on its east side: x along its ridge, y square to it.

    def up(x, y):
        return (-8.4 + .37 * x + .929 * y, -35.3 + .929 * x - .37 * y)

    p.append(poly([up(0, -4.9), up(0, 4.9), up(23.8, 4.9), up(23.8, -4.9)], 0, 20.2, 3.7, 'gabled', 67 - 21.7))
    for x in (0, 7.8, 15.6):
        p.append(poly([up(x, 4.9), up(x, 16.6), up(x + 7.8, 16.6), up(x + 7.8, 4.9)], 0, 17.5, 2.3, 'gabled', 157 - 21.7))
    p += [
        # The lantern block with its pyramid, the hipped room behind it, the low roofs in front and beside.
        box(1.4, 10.5, 0, 8.3, 0, 18.9, 2.7, 'pyramidal'),
        box(1.4, 8.8, -12.0, 0, 0, 16.3, 1.7, 'hipped'),
        box(2.6, 11.2, 8.3, 17.5, 0, 12.4), box(3.0, 10.8, 9.0, 17.3, 12.4, 13.7, 1.3, 'hipped'),
        poly([(.8, -13.5), (9.2, -17.0), (11.2, 7.3), (1.4, 7.3)], 0, 12.4),
        # The east range, rebuilt and carried forward.
        poly([(9.2, -17.0), (16.0, -19.4), (19.0, 7.3), (11.2, 7.3)], 0, 16.9, 2.5, 'gabled', E),
        poly([(17.2, -10.0), (18.4, -10.0), (20.6, 7.3), (19.0, 7.3)], 0, 12.5), box(11.2, 20.6, 7.3, 17.4, 0, 12.4),
    ]
    # The new west wing on its curve, and the red glass drum.
    wing = [(-12.5, -32.4), (-30.0, -23.3), (-28.0, -18.9), (-26.2, -14.0), (-24.9, -9.0), (-23.8, -3.8), (-23.0, 1.5),
            (-22.5, 7.0), (-22.0, 12.6), (-21.6, 18.0), (-13.3, 18.0), (-14.7, -12.2), (-4.5, -12.2)]
    p.append(poly(wing, 0, 13.6))
    drum = [(-10.2, 18.0), (-15.6, 18.0), (-17.8, 18.6), (-19.5, 20.2), (-20.3, 22.6), (-19.7, 25.0), (-18.1, 26.8),
            (-15.8, 27.5), (-13.6, 27.0), (-12.0, 28.3), (-10.2, 28.0)]
    p.append(poly(drum, 0, 12.1))
    outline = [up(0, -4.9), up(0, 16.6), up(23.4, 16.6), (20.6, 7.3), (20.6, 14.6), (44.3, 14.6), (44.3, 30.0), (45.6, 30.0),
               (45.6, 43.4), (36.9, 43.4), (36.9, 47.4), (27.0, 47.4), (27.0, 38.2), (12.6, 38.2), (12.6, 42.8), (3.0, 42.8),
               (3.0, 38.2), (-10.2, 38.2), (-10.2, 36.6), (-13.2, 35.3), (-14.4, 32.3), (-13.2, 29.3), (-12.6, 27.6),
               (-15.8, 27.5), (-19.7, 25.0), (-20.3, 22.6), (-19.5, 20.2), (-17.8, 18.6)] + wing[9:0:-1]
    mark = ['.......#...',
            '.....#####.',
            '#...#######',
            '##.########',
            '###########',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###.#######',
            '###########']
    # From the High Street on the south-west: the curved wing, the drum, the round end and the porch.
    return {'o': [s.ring(outline)], 'p': p, 'v': 15, 'g': mark}
