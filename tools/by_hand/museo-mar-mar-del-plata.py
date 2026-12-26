"""Museo MAR (Museo Provincial de Arte Contemporaneo), Mar del Plata: four bare concrete boxes of one height round a hall,
and a tall concrete mast in the stone plaza towards the sea.

By Monoblock (Amedeo, Cynowiec, Granara, Russo, Schachter), finished in 2013 (ArchDaily, which also publishes the plans and
sections used here). The boxes' places and sizes come from the architects' upper-floor plan, laid over OpenStreetMap's four
outlines, which agree with it to about half a metre. Height (17 m to the top of the walls, the links at 8 m) is scaled off the
sections against the plan width. The mast's place and height (14 m) are worked out from one photograph of the plaza by
perspective, so to about 2 m. The glazed corners at ground level lie
flush and are not drawn; how far the hall overhangs its entrance is an estimate. `along` runs south-east, `out` south-west, away from the plaza.
"""


def draw(h):
    s = h.site(123.6, -37.9736, -57.5437)

    def b(x0, x1, y0, y1):                        # pixels of the published plan, 0.1104 m each, to along and out
        return (x0 * 0.1104 - 143.1, x1 * 0.1104 - 143.1, y0 * 0.1104 - 141.0, y1 * 0.1104 - 141.0)

    top = 17.0
    west, north, hall, south = b(850, 1042, 1012, 1270), b(1080, 1265, 870, 1057), b(1108, 1295, 1095, 1282), b(1323, 1535, 1176, 1388)
    p = [h.part(s.box(*q), 0, top) for q in (west, north, south)]
    # The hall's box overhangs the glass of the entrance on the plaza.
    a0, a1, o0, o1 = hall
    p += [h.part(s.box(a0, a1, o0, o1), 4.8, top), h.part(s.box(a0, a1 - 1.2, o0 + 1.2, o1), 0, 4.8)]
    # The low links between them.
    for q in (b(1042, 1108, 1022, 1238), b(1108, 1238, 1057, 1095), b(1295, 1323, 1200, 1255)):
        p.append(h.part(s.box(*q), 0, 8.0))
    # The mast, with its arm at the top.
    a, o = s.of([-57.5437 + 46.7 / s.k, -37.9736 + 32.8 / 111320])
    p.append(h.part(s.box(a - 0.7, a + 0.7, o - 0.7, o + 0.7), 0, 14.0))
    p.append(h.part(s.box(a + 0.7, a + 2.6, o - 0.7, o + 0.7), 12.8, 14.0))
    mark = ['.....##....',
            '.....#.....',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '######.####',
            '######.####',
            '..##.#.##..']
    # Seen from the avenue by the sea, over the plaza.
    return {'o': [s.box(*north), s.box(*west), s.box(*hall), s.box(*south)], 'p': p, 'v': 247, 'g': mark}
