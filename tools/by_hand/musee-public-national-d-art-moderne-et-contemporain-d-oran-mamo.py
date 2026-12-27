"""Musee public national d'art moderne et contemporain d'Oran (MAMO), rue Larbi Ben M'hidi, Oran.

The former department store Galeries de France, of 1922 by the plaque inside; a museum since 2017. A deep block that runs
through from one street to the other, round a galleried hall: a street front of five narrow bays between giant pilasters
with paired scroll brackets, a wider bay at each side, a heavy cornice; on the roof the flat, raised cover of the hall.
Sources: Esri's aerial view (OpenStreetMap does not map the building, only its pin); a photograph of the upper front
(Wikimedia Commons, Mamo3); one of the hall (Mamo2); a press picture of the front lit up in the 1920s (reproduced by
entreprises-coloniales.fr), which shows the shop windows and awning.
Measured, on the aerial view and to about 1 m: the outline (25.6 m on the street, about 40 m deep) and the hall's cover
(11 by 21 m). Estimated: the front, 20.2 m, from its floors, the width of its bays giving the scale; the cover, 3 m above
the roof, from its shadow. The north front was not seen in a photograph and is drawn plain.
`along` runs up the front from west to east; `out` runs from the building to the street, so the block lies at negative `out`.
"""


def draw(h):
    import math
    k = 111320
    e = h.site(90)
    s = h.site(77.8, h.pin[0] - 23.4 / k, h.pin[1] - 4.8 / (k * math.cos(math.radians(h.pin[0]))))
    part = h.part

    def r(pts):
        return e.ring([(x, -y) for x, y in pts])
    L = 25.6
    body = [(-4.8, -23.4), (20.2, -18.0), (16.8, 2.4), (12.6, 4.2), (9.6, 19.8), (-10.2, 13.8), (-7.2, -4.8)]
    p = [part(r(body), 0, 18.6)]
    # The street front: entablature, cornice, parapet.
    p.append(part(s.box(0, L, -0.6, 0.3), 17.6, 19.0))
    p.append(part(s.box(-0.1, L + 0.1, -0.6, 1.1), 19.0, 19.5))
    p.append(part(s.box(0, L, -0.6, 0.2), 19.5, 20.2))
    # Pilasters from the first floor up: two broad ones that frame the middle, thin ones between its five bays, the ends.
    w = 5.0
    b = (L - 2 * w) / 5
    for a in (w, L - w):
        p.append(part(s.box(a - 0.8, a + 0.8, 0, 0.45), 5.6, 17.6))
        p.append(part(s.box(a - 0.9, a + 0.9, 0, 0.8), 16.4, 17.6))
    for i in range(1, 5):
        a = w + i * b
        p.append(part(s.box(a - 0.45, a + 0.45, 0, 0.35), 5.6, 17.6))
        p.append(part(s.box(a - 0.55, a + 0.55, 0, 0.7), 16.4, 17.6))
    for a in (0.45, L - 0.45):
        p.append(part(s.box(a - 0.45, a + 0.45, 0, 0.35), 0, 17.6))
    # The balconies, one row deeper than the others.
    for z, d in ((9.6, 0.8), (13.6, 0.4)):
        for i in range(5):
            a = w + (i + 0.5) * b
            p.append(part(s.box(a - 0.95, a + 0.95, 0, d), z, z + 0.9))
        for a in (2.6, L - 2.6):
            p.append(part(s.box(a - 1.6, a + 1.6, 0, d), z, z + 0.9))
    # The awning over the shop windows.
    p.append(part(s.box(0.9, L - 0.9, 0, 1.4), 5.0, 5.5))
    # The roof: a low wall set back from the front, the parapet, the raised cover of the hall.
    p.append(part(s.box(5.6, 17.0, -8.0, -7.5), 18.6, 19.6))
    for i in range(1, len(body)):
        (x0, y0), (x1, y1) = body[i], body[(i + 1) % len(body)]
        d = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / d * 0.35, (x1 - x0) / d * 0.35
        p.append(part(r([(x0, y0), (x1, y1), (x1 + nx, y1 + ny), (x0 + nx, y0 + ny)]), 18.6, 19.3))
    hall = [(-5.4, 9.0), (5.4, 11.4), (8.6, -9.4), (-1.6, -11.6)]
    p.append(part(r(hall), 18.6, 21.3))
    c = (sum(x for x, _ in hall) / 4, sum(y for _, y in hall) / 4)
    p.append(part(r([(c[0] + (x - c[0]) * 1.06, c[1] + (y - c[1]) * 1.04) for x, y in hall]), 21.3, 21.7))
    mark = ['###########',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#..#...#..#',
            '#..#...#..#']
    return {'o': [r(body)], 'p': p, 'v': 348, 'g': mark}
