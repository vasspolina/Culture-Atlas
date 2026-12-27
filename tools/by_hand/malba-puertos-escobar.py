"""Malba Puertos, Escobar (Estudio Herreros with Torrado Arquitectos, opened September 2024).

Three glazed pavilions set apart under one open steel lattice: the exhibition hall toward the lake, the archive with the
cafe at the north, and a tall concrete-clad box for a single work at the south-east. The lattice covers the plazas
between them and has square openings where trees grow through.

Measured: the plan, from the architects' general plan laid on OpenStreetMap's outline (way 1326418829); canopy 57 by 37 m
in both. Heights are read off the architects' east and west elevations at the same scale: underside of the lattice 4.9 m,
top 6.1 m, pavilions 4.9 m, tall box 10.8 m (drawings on ArchDaily).
Simplified: the lattice is drawn on the plan's 2.85 m grid; its finer mesh, seen from the air, is left out, as are the
open-air rooms in the wood to the east (Salas del Bosque), which are separate.
Seen: the lake side twice, the south-east corner, the plazas under the lattice, Esri's aerial view.

`along` runs south with the long edge, `out` runs west to the lake; the origin is the canopy's north-west corner.
"""


def draw(h):
    s = h.site(174.05, -34.34335 + 33.6 / 111320, -58.7227965 - 19.5 / 91918)
    part, k = h.part, .1268

    def at(x, y):
        return (x - 211) * k, (y - 511) * k

    def box(x0, x1, y0, y1, z0, z1, grow=0):
        a0, o0 = at(x0, y0)
        a1, o1 = at(x1, y1)
        return part(s.box(a0 - grow, a1 + grow, o0 - grow, o1 + grow), z0, z1)
    p = []
    # The pavilions.
    halls = [(390, 571, 376, 555), (211, 346, 128, 353), (525, 660, 218, 308)]
    for q in halls[:2]:
        p.append(box(*q, 0, 4.5))
        p.append(box(*q, 4.5, 4.9, .15))
    p.append(box(*halls[2], 0, 4.9))
    p.append(box(*halls[2], 4.9, 10.8, .1))
    # The lattice: its beams, cut where they meet a pavilion or an opening for a tree.
    holes = [(368, 413, 239, 285), (570, 615, 353, 398), (234, 279, 420, 465)]
    m = 22.45

    def spans(line, lo, hi, across, over):
        """The stretches of a beam between lo and hi that are clear of halls and openings; every other beam runs on
        over the two low halls."""
        cut = []
        for x0, x1, y0, y1 in (halls[2:] if over else halls) + holes:
            c0, c1, r0, r1 = (y0, y1, x0, x1) if across else (x0, x1, y0, y1)
            if c0 + 4 < line < c1 - 4:
                cut.append((max(lo, r0), min(hi, r1)))
        out, x = [], lo
        for a, b in sorted(cut):
            if a - x > 6:
                out.append((x, a))
            x = max(x, b)
        if hi - x > 6:
            out.append((x, hi))
        return out
    for i in range(14):
        y = 218 + i * m * 293 / 291.9
        for a, b in spans(y, 211, 660, True, i % 2 == 1 or i == 0):
            p.append(box(a, b, y - .8, y + .8, 5.2 if 0 < i < 13 else 4.9, 6.1))
    for i in range(21):
        x = 211 + i * m
        for a, b in spans(x, 218, 511, False, i % 2 == 0):
            p.append(box(x - .8, x + .8, a, b, 5.2 if 0 < i < 20 else 4.9, 6.1))
    # The two free posts by the lake.
    for x in (234, 637):
        p.append(box(x - 1.2, x + 1.2, 486.8, 489.2, 0, 5.2))

    outline = s.ring([at(*q) for q in ((211, 128), (346, 128), (346, 218), (660, 218), (660, 511), (571, 511), (571, 555), (390, 555), (390, 511), (211, 511))])
    # From the lake: the long flat roof, glass under it, the tall box at the right.
    mark = ['.......###.',
            '.......###.',
            '.......###.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 60, 'g': mark}
