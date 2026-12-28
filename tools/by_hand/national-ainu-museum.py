"""The National Ainu Museum in Upopoy, Shiraoi: a long faceted slate-clad body set over a smaller stone ground floor.

By Kume Sekkei, opened in July 2020; the architects liken it to a storehouse raised on stilts
(Japan Institute of Architects, best architecture 2022).
Plan measured: the published ground-floor plan, scaled to OpenStreetMap's 119 by 30.5 m footprint, carries the outline of
the floor above, 130 m long with bent sides. The flat roof was traced on the aerial of Japan's mapping agency. No height is
published: from the square-on photograph across the lawn, scaled to those 130 m, the soffit is about 5.5 m, the fold where
the walls turn inward 10.3 m, the roof 17 m. Those three can be a metre or so out. The slope above the fold is drawn in thin steps.
Left out: the long window's recess, the covered way to the entrance buildings, which are separate.
`along` runs south-east (bearing 140.2) from the middle of the ground floor, `out` runs south-west to the entrance end.
"""


def draw(h):
    s = h.site(140.2, 42.559665, 141.365935)
    # The widest line of the body, going round from the lake side of the entrance end; then the edge of the flat roof.
    fold = [(-15.7, 66.7), (-22.6, 36.5), (-20.4, 14.5), (-20.4, -4.3), (-22.2, -17.4), (-21.4, -63.6), (18.7, -63.6), (17.6, -33.7), (19.2, 43), (16, 66.7)]
    roof = [(-10, 58.5), (-15, 33), (-15.5, 14.5), (-15.5, -4.3), (-16, -22), (-18.5, -61.5), (12.7, -61.5), (12.7, -33.7), (12.7, 43), (12.7, 58.5)]
    foot = [(a + (1.2 if a < 0 else -1.2), o - (1.2 if o > 60 else -1.2 if o < -60 else 0)) for a, o in fold]

    def mix(a, b, t):
        return s.ring([(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t) for (x0, y0), (x1, y1) in zip(a, b)])
    ground = [(-16.2, -58.5), (14.4, -58.5), (14.4, 60.7), (-8.7, 60.7), (-8.7, 58.4), (-14.4, 58.4), (-14.4, 50.5), (-16.2, 50.5)]
    p = [
        h.part(s.ring(ground), 0, 5.5),
        h.part(mix(foot, fold, 0.3), 5.5, 8),
        h.part(mix(foot, fold, 1), 8, 10.3),
    ]
    n = 10
    for i in range(n):
        p.append(h.part(mix(fold, roof, (i + 0.7) / n), round(10.3 + 6.7 * i / n, 2), round(10.3 + 6.7 * (i + 1) / n, 2)))
    p.append(h.part(s.box(-15, 6, -44, -29.5), 17, 18))      # the plant on the roof
    # The entrance end and the lake side: the body jutting over the ground floor.
    mark = ['.......#...',
            '....######.',
            '.##########',
            '##......###',
            '##......###',
            '.##########',
            '...######..',
            '..##.##.#..',
            '..##.##.#..']
    return {'o': [s.ring(fold)], 'p': p, 'v': 85, 'g': mark}
