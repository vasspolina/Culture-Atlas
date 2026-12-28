"""K. H. Renlund Museum, Kokkola: Roosin talo, Pitkansillankatu 39, where the museum's main exhibition is. A plastered two-storey house of 1813
under a tiled roof with a break in its slope and straight gables, with a stone landing and two flights of steps at the door on the court.

The museum also has the Museum Quarter at Pitkansillankatu 26-28 (Pedagogio, Lassander house, exhibition hall), about 90 m west; those are
other houses and are not drawn. Nor is the low house across the court, which OpenStreetMap labels with the museum's name.

Measured: the roof, from the National Land Survey of Finland's open laser scan (2021), above the court and the street (8.2 m above sea):
eaves 9.9 m, break 13.3, ridge 15.3. The plan is OpenStreetMap's, which agrees with the scan. The ground climbs about 1 m at the south
gable; that is not drawn. Estimated: the landing (1.7 m) and its steps, from a photograph. Left out: chimneys, garden walls and gate.
Year from OpenStreetMap; architect not found.

`along` runs north (bearing 353.9), `out` east, away from the court with the door.
"""
B = 353.9


def draw(h):
    s = h.site(B, 63.837252, 23.130157)
    p = [h.part(s.box(-22.1, 4.3, 16.2, 30), 0, 9.9)]
    # the steep lower slopes, the attic they enclose, the flatter roof above
    for o0, o1, turn in ((15.3, 18.7, 270), (27.4, 30.8, 90)):
        q = h.part(s.box(-22.6, 4.6, o0, o1), 9.7, 13.3, 3.5, 'skillion')
        q[5] = round((B + turn) % 360, 1)
        p.append(q)
    p.append(h.part(s.box(-22.6, 4.6, 18.7, 27.4), 9.7, 13.3))
    q = h.part(s.box(-22.6, 4.6, 18.7, 27.4), 13.3, 15.3, 2, 'gabled')
    q[5] = round((B + 90) % 360, 1)
    p.append(q)
    # the landing at the door and the steps up to it from both sides
    p.append(h.part(s.box(-10.8, -7.5, 13.7, 16.2), 0, 1.7))
    for k in range(3):
        for a0, a1 in ((-10.8 - .8 * (k + 1), -10.8 - .8 * k), (-7.5 + .8 * k, -7.5 + .8 * (k + 1))):
            p.append(h.part(s.box(a0, a1, 14.2, 16.2), 0, round(1.3 - .42 * k, 2)))
    o = [(-22.1, 16.2), (-10.8, 16.2), (-10.8, 13.7), (-7.5, 13.7), (-7.5, 16.2), (4.3, 16.2), (4.3, 30), (-22.1, 30)]
    return {'o': [s.ring(o)], 'p': p, 'v': 112,
            'g': ['.#########.',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '####...####',
                  '###.....###']}
