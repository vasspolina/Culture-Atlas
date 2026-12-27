"""Cave museum of the Sulayman museum complex, on the south face of Sulaiman-Too, Osh (1978).

A concrete shell like an upright scallop closes the mouth of the cave: inside it an arched wall of glass behind tall
fins, below it a long slab with the word MUSEUM, and at the foot a marble terrace with the complex's name on its wall.

The place, the turn and the width of the shell and the plan of the terrace are read from Esri's satellite picture;
OpenStreetMap has a plain quadrilateral on the same spot. Photographs seen: the shell from below in front (three), from
its left side, from far off, and the glass wall from within the cave. Estimated: the shell about 13.5 m wide and 12.5 m
high (the glass measured against the door in it), its depth 7 m, the terrace 4 m high from the people on it, the
shell's floor 6 m above the road. The mountain is not drawn, so a plain block stands under the shell where there is rock.
The cave rooms behind it, and the complex's other houses at the foot of the mountain, are not in the drawing.
`along` runs up the terrace (65 degrees), `out` south-south-east. The shell's own frame runs 26.8 degrees, its `out`
towards the visitor.
"""
import math


def draw(h):
    t = h.site(65, 40.5285, 72.7837)
    part = h.part
    lat, lon = t.at(13, -13)[::-1]
    s = h.site(26.8, lat, lon)
    p = []
    # The terrace and its steps down to the west.
    terrace = [(-12, -0.8), (7.3, -1.0), (10.5, 4.5), (7.3, 6.5), (-12, 5.4)]
    p.append(part(t.ring(terrace), 0, 4.0))
    p.append(part(t.ring([(-12, 4.9), (7.3, 6.0), (7.3, 6.5), (-12, 5.4)]), 4.0, 4.9))
    for a0, a1, o0, o1, z in ((-18, -12, 0.2, 5.0, 3.0), (-24.5, -18, 0, 4.2, 2.0), (-30.5, -24.5, -0.5, 3.0, 1.0)):
        p.append(part(t.box(a0, a1, o0, o1), 0, z))
    # The shell, in level slices: a funnel from its round rim to a low point in the mouth of the cave.
    floor, c, rz, rw, deep, n = 6.0, 11.9, 6.6, 6.75, 7.0, 16
    top, low = c + rz, 7.6
    step = (top - floor) / n

    def half(z, q):
        """Half the funnel's width at level z, q of the way back from the rim."""
        v = (1 - q) ** 2 - ((z - c - (low - c) * q) / rz) ** 2
        return rw * math.sqrt(v) if v > 0 else 0.0

    qs = [j / 14 for j in range(15)]
    for i in range(n):
        z0, z1 = floor + i * step, floor + (i + 1) * step
        f = 1.4 * (top - (z0 + z1) / 2) / (top - floor)              # the rim leans back towards the top
        wide = [max(half(z0, q), half((z0 + z1) / 2, q), half(z1, q)) for q in qs]
        slim = [min(half(z0, q), half(z1, q)) - 0.35 for q in qs]
        back = [(w, f - deep * q) for w, q in zip(wide, qs) if w > 0.25]
        hole = [(w, f - deep * q) for w, q in zip(slim, qs) if w > 0.25]
        ring = [(-w, o) for w, o in back] + [(w, o) for w, o in reversed(back)]
        ring += [(w, o) for w, o in hole] + [(-w, o) for w, o in reversed(hole)]
        if len(back) == 1:
            ring = [(-back[0][0], f - 0.6), (back[0][0], f - 0.6), (back[0][0], f), (-back[0][0], f)]
        p.append(part(s.ring(ring), round(z0, 2), round(z1, 2)))
        g = min(half(z0, 0.42), half(z1, 0.42)) - 0.3                # the glass fills the funnel at this level
        if g > 0.4:
            p.append(part(s.box(-g, g, -2.6, -2.3), round(z0, 2), round(z1, 2)))
    for i in range(7):                                               # the fins
        a = -3.3 + 1.1 * i
        p.append(part(s.box(a - 0.12, a + 0.12, -2.3, -1.2), floor, round(floor + 7.9 * math.sqrt(1 - (a / 4.3) ** 2), 2)))
    # The ledge under it, the floor and the long slab.
    p.append(part(s.ring([(-5.0, 1.5), (-5.0, -3.0), (-3.0, -5.2), (3.0, -5.2), (5.0, -3.0), (5.0, 1.5)]), 0, 5.4))
    p.append(part(s.box(-5.2, 5.2, -3.2, 2.0), 5.4, floor))
    p.append(part(s.box(-4.6, 8.6, 2.0, 3.6), 5.2, 6.7))
    mark = ['...#####...',
            '..#.....#..',
            '.#...#...#.',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '.###.#.###.',
            '..#########',
            '..#########']
    outline = [t.ring([(-30.5, -0.5)] + terrace + [(-12, 5.0), (-30.5, 3.0)]),
               s.ring([(-6.75, 1.0), (-4.5, -3.0), (-2.0, -6.0), (2.0, -6.0), (4.5, -3.0), (6.75, 1.0), (8.6, 2.0), (8.6, 3.6), (-4.6, 3.6)])]
    return {'o': outline, 'p': p, 'v': 310, 'g': mark}
