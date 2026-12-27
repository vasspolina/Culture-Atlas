"""The house of Sharif Hussein bin Ali, Aqaba (1917), beside the castle: one storey of rough stone in four wings round a
long court, with the gate in the west front towards the sea and the flagpole square.

The outer walls are OpenStreetMap's (43.2 x 19.1 m); Esri's satellite picture agrees with their size and gives the wings
and the court. The west end is under a tree there, so the depth of the west wing is estimated. The heights are estimated
from the gate and the doors on the photographs of Bitar Consultants, who made the present museum: walls about 4.5 m,
the timber shades over both ends of the court just above them, and a porch with steps let into the north wing. The
number of slats is not the real one. The ground is drawn level, though the lane on the north side climbs inland.
`along` runs inland, east-north-east with the long sides (75.7 degrees); `out` runs south-south-east.
"""


def draw(h):
    s = h.site(75.7, 29.52163, 35.00144)
    part, box = h.part, s.box
    a0, a1, o0, o1 = -16.8, 26.4, -7.3, 11.7      # outer walls
    c0, c1, d0, d1 = -12.2, 21.6, -2.9, 4.4       # court
    roof, top = 4.1, 4.5
    p = [
        part(box(a0, c0, o0, o1), 0, roof),                    # west wing, with the gate
        part(box(c1, a1, o0, o1), 0, roof),                    # east wing
        part(box(c0, c1, d1, o1), 0, roof),                    # south wing, the deeper one
        part(box(c0, 13.2, o0, d0), 0, roof),                  # north wing
        part(box(19.2, c1, o0, d0), 0, roof),
        part(box(13.2, 19.2, o0, d0 - 2), 0, roof),            # the porch let into it, its roof carried across
        part(box(13.2, 19.2, d0 - 2, d0), 0, 0.6),
        part(box(13.2, 19.2, d0 - 2, d0), 3.4, roof),
        part(box(13.6, 18.8, d0, d0 + 0.5), 0, 0.4),
        part(box(13.6, 18.8, d0 + 0.5, d0 + 1), 0, 0.2),
        # Parapets on the outer walls.
        part(box(a0, a0 + 0.5, o0, o1), roof, top),
        part(box(a1 - 0.5, a1, o0, o1), roof, top),
        part(box(a0 + 0.5, a1 - 0.5, o0, o0 + 0.5), roof, top),
        part(box(a0 + 0.5, a1 - 0.5, o1 - 0.5, o1), roof, top),
    ]
    # Timber shades across the court: slats on two beams, one shade behind the gate, one at the inland end.
    for x0, x1 in ((c0, -6.8), (11, 20)):
        for o in (d0 - 0.2, d1 - 0.1):
            p.append(part(box(x0, x1, o, o + 0.3), roof, 4.6))
        n = round((x1 - x0) / 0.9)
        for i in range(n):
            x = x0 + (i + 0.5) * (x1 - x0) / n
            p.append(part(box(x - 0.18, x + 0.18, d0 - 0.5, d1 + 0.5), 4.6, 4.8))
    # The gate leaf's arch and the window in a low stone front, with the tree beside the gate.
    mark = ['.......##..',
            '......####.',
            '......####.',
            '.......##..',
            '###########',
            '###########',
            '#.##..#####',
            '#.##..###.#',
            '####..#####']
    return {'o': [box(a0, a1, o0, o1)], 'p': p, 'v': 105, 'g': mark}
