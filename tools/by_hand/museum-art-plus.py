"""Museum Art.Plus, Museumsweg 1, Donaueschingen: the two-storey house of 1841 built for the Museumsgesellschaft, later a
cinema, renovated in 2008-2009 by gaebele & raufer architekten with an extension of dark exposed concrete, opened in 2009
as Museum Biedermann, Museum Art.Plus since 2015.

Sources seen: photographs of the entrance front straight on, from its two ends and at dusk; Esri's aerial for the roofs
and the glazed middle of the extension. No photograph of the garden side was found.

Measured (state lidar, 1 m heights above ground, LGL Baden-Wuerttemberg; OpenStreetMap outline): the house 36 x 21 m with
two end pavilions 2.4 m forward, eaves 9.4-9.9 m, main ridge 16.8 m, the square roof over the middle 18.1 m, eaves of its
garden side 12.5 m, pavilion ridges 12.8 m; the extension 8.0 m at its two ends and 5.4 m in the middle. Estimated from
the photographs: the portico (3 m wide, 4.4 m high), the terrace and its steps, the two dormers.

`along` runs east (bearing 93.6), `out` runs south to the garden; the entrance front faces north to the Brigach. The pin
stands on the building.
"""


def draw(h):
    s = h.site(93.6, 47.95052778, 8.50202778)
    part, box = h.part, s.box
    a0, a1, w, e, n, front, back = -21.8, 14.0, -12.0, 3.8, -12.2, -14.6, 8.3
    m = -4.1                                                              # the middle of the front
    p = [
        # The house of 1841 with its two pavilions, and the taller hall behind the middle.
        part(box(a0, a1, n, back), 0, 9.6),
        part(box(a0, w, front, n), 0, 9.6),
        part(box(e, a1, front, n), 0, 9.6),
        part(box(-12.5, 3.9, 0, back), 9.6, 12.5),
        # The cornice.
        part(box(a0 - .3, a1 + .3, n - .3, back), 9.2, 9.6),
        part(box(a0 - .3, w + .3, front - .3, n), 9.2, 9.6),
        part(box(e - .3, a1 + .3, front - .3, n), 9.2, 9.6),
        # The slate roofs.
        part(box(a0, a1, n, back), 9.6, 16.8, 7.2, 'hipped'),
        part(box(-12.5, 3.9, -8.6, back), 12.5, 18.1, 5.6, 'pyramidal'),
        part(box(a0, w, front, -4.0), 9.6, 12.8, 3.2, 'hipped'),
        part(box(e, a1, front, -4.0), 9.6, 12.8, 3.2, 'hipped'),
        part(box(m - 3.4, m - 1.9, -11.0, -8.0), 10.2, 12.5),
        part(box(m + 1.9, m + 3.4, -11.0, -8.0), 10.2, 12.5),
        # The terrace, the steps and the portico.
        part(box(w, e, front, n), 0, .5),
        part(box(m - 4.4, m + 4.4, front - .7, front), 0, .3),
        part(box(m - 1.6, m + 1.6, n - 1.0, n), 3.5, 4.2),
        part(box(m - 1.8, m + 1.8, n - 1.2, n), 4.2, 4.4),
        part(s.circle(m - 1.3, n - .7, .22, 12), .5, 3.5),
        part(s.circle(m + 1.3, n - .7, .22, 12), .5, 3.5),
        # The concrete extension on the garden side, glazed in the middle.
        part(box(-21.0, -12.6, back, 15.4), 0, 8.0),
        part(box(4.2, 14.3, back, 15.8), 0, 8.0),
        part(box(-12.6, 4.2, back, 14.8), 0, 5.4),
    ]
    return {
        'o': [s.ring([(a0, front), (w, front), (w, n), (e, n), (e, front), (a1, front), (a1, back), (14.3, back),
                      (14.3, 15.8), (4.2, 15.8), (4.2, 14.8), (-12.6, 14.8), (-12.6, 15.4), (-21.0, 15.4), (-21.0, back),
                      (a0, back)])],
        'p': p,
        'v': 158,
        'g': [
            ".....#.....",
            "...#####...",
            ".#########.",
            "###########",
            "#.#######.#",
            "###.#.#.###",
            "###########",
            "#.##...##.#",
            "####.#.####",
            "####.#.####",
        ],
    }
