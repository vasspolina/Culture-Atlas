"""Museum Oberschoenenfeld, Oberschoenenfeld 4, Gessertshausen, Bavaria.

The museum of Bezirk Schwaben stands in old farm buildings of the Cistercian abbey. Drawn here are the three long
steep-roofed buildings it fills: the former ox and horse stable, its main building since 1990 (VOLKSKUNDEMUSEUM over the
gate); the brewmaster's barn of 1743 at its north-east end, an art gallery since 2003, now the Kunstforum; and the former
sheep barn across the green, where the museum began in 1984, now the visitor centre (dates: the museum's and the
Kunstforum's own pages).

Sources: Bavaria's LoD2 building model (walls, eaves, ridges), checked against the state's 20 cm surface model and aerial.
OpenStreetMap ways 60225107, 373292806 and 60225115, each named. Photographs: the museum's own site (a view from above,
the green, the herb garden), Bezirk Schwaben, museen.de, the Kunstforum's site.
Measured, each above the ground at its own gate: main building eaves 6.8, ridge 14.2; Kunstforum 6.8 and 14; visitor
centre 3.1 and 10.3. The visitor centre really stands 0.8 m lower than the main building.
Left out: the abbey and its church, the inn, the open wood shed behind the main building, the museum's offices, and the long
barn to the south-west, which also holds the nature park's house and a shop. Also the small raised edge of the Kunstforum's
roof over its gate, garden walls, drain pipes.

`along` runs north-east with the main building (bearing 36.9), `out` south-east to the green, from 48.312925, 10.72758.
"""


def draw(h):
    s = h.site(36.9, 48.312925, 10.72758)
    p, o = [], []

    def barn(ring, top, eaves, falls):
        q = h.part(s.ring(ring), 0, top, round(top - eaves, 1), 'gabled')
        q[5] = falls
        p.append(q)
        o.append(s.ring(ring))

    barn([(-24.2, -6.2), (24, -6.2), (24, 6.3), (-24.2, 6.3)], 14.2, 6.8, 126.9)
    barn([(32.3, -17.5), (45.2, -17.5), (45.2, 5.9), (32.3, 5.9)], 14, 6.8, 36.9)
    barn([(2.8, 54.9), (33.2, 36.9), (38.9, 46.7), (8.6, 64.7)], 10.3, 3.1, 96.3)
    return {'o': o, 'p': p, 'v': 250, 'g': [
        '.........#.',
        '########.##',
        '########.##',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#...#.#',
        '#####...###']}
