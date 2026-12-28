"""Morohashi Museum of Modern Art, Kitashiobara, below Mount Bandai: a long hall on a pond, two square towers and a gable between them.

No source with the building's measurements was found, and no measured heights are open for the village. The outline starts from
OpenStreetMap; the two towers are moved about 4 m east of it, where the aerial of Japan's mapping agency and the count of arches in the
photographs (five on one side of the gable, four on the other) put them. Heights are read from two photographs of the pond front (Wikimedia
Commons, ppap.kinto-jp.com), scaled by the gable's width on the plan: stone base 5 m,
long wall 7.3 m, towers 11.3 m to the eaves and 13.2 m to the top, gable 13.4 m. Expect them within about a metre. The west end with
its curbed roof and vaulted porch follows bridalnews.co.jp and deco-roo.com. The north side is known from the aerial alone. Left out: a low
piece mapped at the far north-east corner, which no photograph shows.
`along` runs south-east (126.7 degrees) with the hall, `out` runs south-west, to the pond.
"""

def draw(h):
    s = h.site(126.7, 37.65389, 140.09641)
    p = []
    def slopes(a0, a1, line, base):
        for (o0, z0), (o1, z1) in zip(line, line[1:]):
            q = h.part(s.box(a0, a1, o0, o1), base, max(z0, z1), round(abs(z1 - z0), 2), 'skillion' if z0 != z1 else '')
            q[5] = 216.7 if z1 < z0 else 36.7
            p.append(q)
    # The hall, its stone base standing a little proud, and the hipped roof.
    p.append(h.part(s.box(-26, 53.8, -11.4, 6.9), 0, 5))
    p.append(h.part(s.box(-26, 53.4, -11, 6.5), 5, 10.3, 3.1, 'hipped'))
    # The gable over the middle and the two towers on the pond; a third tower at the back.
    p.append(h.part(s.box(9.3, 18.9, 2, 12.4), 0, 5))
    p.append(h.part(s.box(9.6, 18.6, -2.2, 12.1), 5, 13.4, 4.8, 'gabled'))
    for a0, a1, o0, o1 in ((-24.7, -16.8, 3.2, 11.5), (40.4, 48.3, 3.2, 11.3), (-24.7, -16.8, -17, -8.8)):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, 5))
        p.append(h.part(s.box(a0 + .3, a1 - .3, o0 + .3, o1 - .3), 5, 13.2, 1.9, 'mansard'))
    # The west end: a curbed roof over the entrance hall, a lower wing on each side, the vaulted porch.
    p.append(h.part(s.box(-35.6, -24, -8.9, 2.4), 0, 5))
    slopes(-35.3, -22, [(-8.6, 7.6), (-6.9, 10.3), (-3.2, 11.2), (.4, 10.3), (2.1, 7.6)], 5)
    for o0, o1 in ((2.1, 6.9), (-13.4, -8.6)):
        p.append(h.part(s.box(-31.6, -24.4, o0, o1), 0, 5))
        p.append(h.part(s.box(-31.3, -24.4, o0, o1 - .3) if o0 > 0 else s.box(-31.3, -24.4, o0 + .3, o1), 5, 8.8, 1.7, 'hipped'))
    for o0, o1 in ((-7.9, -6.9), (.1, 1.1)):
        p.append(h.part(s.box(-40, -35.6, o0, o1), 0, 4.2))
    slopes(-40, -35.6, [(-7.9, 4.4), (-7, 5.4), (-5.4, 6.2), (-3.4, 6.5), (-1.4, 6.2), (.2, 5.4), (1.1, 4.4)], 4.2)
    o = [(-40, -7.9), (-35.6, -7.9), (-35.6, -8.9), (-31.6, -8.9), (-31.6, -13.4), (-24.7, -13.4), (-24.7, -17), (-16.8, -17), (-16.8, -11.4), (53.8, -11.4), (53.8, 6.9), (48.3, 6.9), (48.3, 11.3), (40.4, 11.3),
         (40.4, 6.9), (18.9, 6.9), (18.9, 12.4), (9.3, 12.4), (9.3, 6.9), (-16.8, 6.9), (-16.8, 11.5), (-24.7, 11.5), (-24.7, 6.9), (-31.6, 6.9), (-31.6, 2.4), (-35.6, 2.4), (-35.6, 1.1), (-40, 1.1)]
    mark = ['.....#.....',
            '##..###..##',
            '##..###..##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 62, 'g': mark}
