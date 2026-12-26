"""Museu Imperial, Rua da Imperatriz 220, Petropolis: the summer palace of Emperor Pedro II, built from 1845 to 1862: a two-storey
middle block with a pediment and a stone porch of arches, between two long single-storey wings, each ending in a
columned portico; the roofs lie low behind parapets.

The outline is OpenStreetMap's (95 m from end to end), and satellite imagery lies on it and gives the hipped roofs. No height is
published: they are scaled from a photograph of the front by the mapped 28.6 m width of the middle block and the 11.9 m
porch, allowing for perspective: about 8.3 m to the wings' cornice, 15.8 m to the middle block's and 17.5 m to its
parapet, to within about 1.5 m. The rise of the roofs behind the parapets, the depth of the end porticoes (3.6 m) and
the number of their columns are estimates.

along runs south-south-east down the front; out runs west-south-west, towards the garden and the street.
"""


def draw(h):
    s = h.site(152.6)
    part = h.part

    def ring(a0, a1, o0, o1, z0, z1, w=0.6):
        return [[s.box(a0, a1, o0, o1), s.box(a0 + w, a1 - w, o0 + w, o1 - w)], z0, z1, 0, '', None, 0]

    p = []
    # The wings: a stone plinth, the storey, the cornice, the parapet and the roof behind it.
    for a0, a1, o0, o1 in ((-44.5, -12.0, -9.4, 9.9), (13.0, 46.0, -8.3, 11.1)):
        p.append(part(s.box(a0 - 0.25, a1, o0 - 0.25, o1 + 0.25), 0, 1.7))
        p.append(part(s.box(a0, a1, o0, o1), 1.7, 7.7))
        p.append(part(s.box(a0 - 0.45, a1, o0 - 0.45, o1 + 0.45), 7.7, 8.3))
        p.append(ring(a0 + 0.1, a1, o0 + 0.1, o1 - 0.1, 8.3, 9.5))
        p.append([[s.box(a0 + 0.8, a1, o0 + 0.8, o1 - 0.8)], 8.3, 10.6, 2.2, 'hipped', 62.6, 0])
    # The middle block.
    a0, a1, o0, o1 = -13.0, 14.6, -13.7, 13.2
    p.append(part(s.box(a0 - 0.25, a1 + 0.25, o0 - 0.25, o1 + 0.25), 0, 1.7))
    p.append(part(s.box(a0, a1, o0, o1), 1.7, 15.0))
    p.append(part(s.box(a0 - 0.5, a1 + 0.5, o0 - 0.5, o1 + 0.5), 7.7, 8.3))
    p.append(part(s.box(a0 - 0.6, a1 + 0.6, o0 - 0.6, o1 + 0.6), 15.0, 15.8))
    p.append(ring(a0 + 0.1, a1 - 0.1, o0 + 0.1, o1 - 0.1, 15.8, 17.5))
    p.append([[s.box(a0 + 0.9, a1 - 0.9, o0 + 0.9, o1 - 0.9)], 15.8, 18.4, 2.4, 'hipped', 62.6, 0])
    # The pediment over its middle bays.
    c = 0.95
    p.append(part(s.box(c - 6.6, c + 6.6, o1, o1 + 0.7), 8.3, 15.0))
    p.append([[s.box(c - 7.1, c + 7.1, o1 - 1.0, o1 + 1.3)], 15.0, 18.4, 2.6, 'gabled', 152.6, 0])
    # The stone porch: arches on piers, a terrace with a balustrade on top, steps in front.
    b0, b1, d1 = -5.0, 6.9, 19.0
    p.append(part(s.box(b0, b1, o1, d1), 0, 1.7))
    for i in range(4):
        x = b0 + 0.65 + i * (b1 - b0 - 1.3) / 3
        p.append(part(s.box(x - 0.65, x + 0.65, d1 - 1.3, d1), 1.7, 7.0))
    p.append(part(s.box(b0, b1, o1, d1), 6.6, 8.3))
    p.append([[s.ring([(b0, o1), (b0, d1), (b1, d1), (b1, o1), (b1 - 0.5, o1), (b1 - 0.5, d1 - 0.5), (b0 + 0.5, d1 - 0.5), (b0 + 0.5, o1)])],
              8.3, 9.4, 0, '', None, 0])
    p.append(part(s.box(b0 + 1.5, b1 - 1.5, d1, d1 + 1.2), 0, 1.1))
    p.append(part(s.box(b0 + 1.0, b1 - 1.0, d1 + 1.2, d1 + 2.4), 0, 0.5))
    # The porticoes at the two ends.
    for a, d, u0, u1 in ((-44.5, -1, -5.2, 6.0), (46.0, 1, -4.1, 7.1)):
        e = a + d * 3.6
        lo, hi = min(a, e), max(a, e)
        p.append(part(s.box(lo, hi, u0, u1), 0, 1.7))
        p.append(part(s.box(lo, hi, u0, u1), 7.0, 8.9))
        for i in range(4):
            p.append(part(s.circle(e - d * 0.55, u0 + 0.55 + i * (u1 - u0 - 1.1) / 3, 0.42, 10), 1.7, 7.0))
    outline = [s.ring([(-44.5, -9.6), (-13.3, -9.4), (-13.3, -13.9), (14.6, -13.9), (14.6, -8.3), (46.0, -8.3), (46.0, -4.1), (49.6, -4.1),
                       (49.6, 7.1), (46.0, 7.1), (46.0, 11.1), (14.6, 11.1), (14.6, 13.2), (6.9, 13.2), (6.9, 19.0), (-5.0, 19.0),
                       (-5.0, 13.2), (-13.0, 13.2), (-13.0, 9.9), (-44.5, 9.9), (-44.5, 6.0), (-48.1, 6.0), (-48.1, -5.2), (-44.5, -5.2)])]
    # The pediment and porch, the long low wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 35, 'g': mark}
