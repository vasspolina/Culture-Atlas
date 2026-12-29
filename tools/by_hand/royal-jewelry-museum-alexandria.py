"""Royal Jewelry Museum, the palace of Princess Fatma al-Zahra, 27 Ahmed Yehia Pasha street, Zizinia, Alexandria.

A white palace of three pieces in a row: a square villa with two bowed bays, a round porch between them and a
flight of steps; a long low gallery with arched windows; and a tall pavilion with a columned porch and an open
veranda over it. From three photographs of the garden front and dated satellite pictures.

Measured on OpenStreetMap's outline, which fits the satellite pictures: every plan, the raised stair box and the
tiled roof on the villa. Estimated from the photographs, against the width of the villa's front (18.6 m): its porch
and all heights (main floor 3.2 m, villa eaves 13.5 m, gallery 9.3 m, pavilion 13.4 m). The back is known only from
above, so its heights are guesses. The curved ramps in the garden are left out.

`along` runs with the garden front from the villa to the pavilion (north-east), `out` comes towards the garden.
"""
import math


def draw(h):
    s = h.site(46, 31.2407, 29.963)
    part = h.part
    p = []

    def bow(a, o, half, deep, n=8):
        """A shallow bow on the line `o`, `half` wide to each side, as corners from left to right."""
        return [(a - half + 2 * half * i / n, o + deep * math.sin(math.pi * i / n)) for i in range(n + 1)]

    left, right = bow(-8.0, 10.6, 2.9, 1.8), bow(4.4, 10.6, 2.9, 1.8)

    def villa(g=0.0):
        front = [(a, o + g) for a, o in left + right]
        side = [(-11.2 - g, 5.2), (-12.8 - g, 4.2), (-13.4 - g, 2.2), (-12.8 - g, 0.2), (-11.2 - g, -0.8)]
        return [(-11.2 - g, -7.6 - g), (7.5 + g, -7.6 - g), (7.5 + g, 10.6 + g)] + front[::-1] + [(-11.2 - g, 10.6 + g)] + side

    # The villa: base, walls, the overhanging eaves and the parapet behind them.
    p.append(part(s.ring(villa(0.25)), 0, 3.2))
    p.append(part(s.ring([(-11.2, -7.6), (7.5, -7.6), (7.5, 8.0), (-11.2, 8.0)] + [(-11.2, 5.2), (-12.8, 4.2), (-13.4, 2.2), (-12.8, 0.2), (-11.2, -0.8)]), 3.2, 13.0))
    for b in (left, right):
        p.append(part(s.ring([(b[0][0], 8.0)] + b + [(b[-1][0], 8.0)]), 3.2, 13.0))
    p.append(part(s.box(-11.2, -10.9, 8.0, 10.6), 3.2, 13.0))
    p.append(part(s.box(7.3, 7.5, 8.0, 10.6), 3.2, 13.0))
    p.append(part(s.ring(villa(0.8)), 13.0, 13.5))
    for b in (left, right):
        p.append(part(s.ring([(b[0][0], 9.4)] + b + [(b[-1][0], 9.4)]), 13.5, 14.3))
    # Over the loggia, the raised canopy with its curved top.
    p.append(part(s.box(-4.3, -3.4, 9.0, 10.8), 13.5, 14.6))
    p.append(part(s.box(-0.2, 0.7, 9.0, 10.8), 13.5, 14.6))
    p.append(part(s.box(-4.7, 1.1, 8.8, 11.1), 14.6, 14.95))
    p.append(part(s.box(-3.3, -0.3, 8.8, 11.1), 14.95, 15.3))
    # The round porch: floor, columns, entablature, balcony wall.
    c = -1.8
    disc = lambda r: s.ring([(c - r, 9.0)] + [(c - r * math.cos(math.pi * i / 12), 11.0 + r * 0.95 * math.sin(math.pi * i / 12)) for i in range(13)] + [(c + r, 9.0)])
    p.append(part(disc(3.6), 0, 3.2))
    for d in (12, 32, 60, 120, 148, 168):
        x = math.radians(d)
        p.append(part(s.circle(c + 3.1 * math.cos(x), 11.0 + 2.9 * math.sin(x), 0.3, 8), 3.2, 8.2))
    p.append(part(disc(3.6), 8.2, 9.1))
    p.append(part(s.arc(c, 11.0, 3.1, 3.5, 0, 180, 12), 9.1, 10.0))
    # The steps and their side walls.
    for i in range(6):
        p.append(part(s.box(c - 2.0, c + 2.0, 14.2 + 0.9 * i, 15.1 + 0.9 * i), 0, round(2.75 - 0.45 * i, 2)))
    for a in (c - 2.6, c + 2.0):
        p.append(part(s.box(a, a + 0.6, 13.6, 16.6), 0, 3.4))
        p.append(part(s.box(a, a + 0.6, 16.6, 19.6), 0, 1.8))
    # The raised stair box at the back of the villa and the tiled roof beside it.
    p.append(part(s.box(-4.8, 4.0, -9.8, -7.6), 0, 13.5))
    p.append(part(s.box(-4.8, 1.6, -9.6, -1.6), 13.5, 16.2))
    p.append(part(s.box(1.8, 7.2, -6.0, 2.6), 13.5, 14.9, 1.4, 'hipped'))
    # The gallery: ground floor, main floor with piers between the arched windows, cornice, parapet with its gables.
    p.append(part(s.box(7.5, 32.6, -3.0, 4.6), 0, 3.4))
    p.append(part(s.box(7.5, 32.6, -3.0, 4.0), 3.4, 8.2))
    for i in range(8):
        a = 8.4 + i * 2.8
        p.append(part(s.box(a, a + 0.7, 4.0, 4.6), 3.4, 8.2))
    p.append(part(s.box(7.5, 32.6, -3.3, 4.9), 8.2, 8.7))
    p.append(part(s.box(8.4, 28.6, 4.2, 4.6), 8.7, 9.4))
    p.append(part(s.box(16.4, 20.2, 4.1, 4.8), 8.7, 10.0))
    for a in (10.4, 26.2):
        p.append(part(s.box(a - 1.8, a + 1.8, 4.1, 4.8), 8.7, 9.8, 0.9, 'gabled'))
    # The corner block, then the pavilion: walls, the open porch, the veranda over it, the wide roof.
    p.append(part(s.box(28.5, 32.6, -3.0, 8.1), 0, 9.4))
    p.append(part(s.box(32.6, 41.7, -5.2, 8.1), 0, 12.6))
    p.append(part(s.box(32.6, 41.4, 8.1, 14.1), 0, 1.6))
    for a in (33.1, 35.2, 38.8, 40.9):
        p.append(part(s.circle(a, 13.6, 0.4, 8), 1.6, 7.9))
        p.append(part(s.circle(a, 13.6, 0.22, 8), 9.7, 12.6))
    for a in (33.1, 40.9):
        p.append(part(s.circle(a, 10.8, 0.4, 8), 1.6, 7.9))
        p.append(part(s.circle(a, 10.8, 0.22, 8), 9.7, 12.6))
    p.append(part(s.box(32.4, 41.6, 8.1, 14.3), 7.9, 8.8))
    p.append(part(s.box(32.6, 41.4, 13.8, 14.1), 8.8, 9.7))
    for a in (32.6, 41.1):
        p.append(part(s.box(a, a + 0.3, 8.1, 13.8), 8.8, 9.7))
    p.append(part(s.box(31.8, 42.4, -5.9, 14.9), 12.6, 13.1))
    p.append(part(s.box(32.6, 41.6, -5.2, 14.1), 13.1, 13.6))
    p.append(part(s.box(41.7, 46.0, -0.5, 4.4), 0, 8.8))
    o = [s.ring([(-11.2, -7.6), (-4.8, -7.6), (-4.8, -9.8), (4.0, -9.8), (4.0, -7.6), (7.5, -7.6), (7.5, -3.0), (32.6, -3.0),
                 (32.6, -5.2), (41.7, -5.2), (41.7, -0.5), (46.0, -0.5), (46.0, 4.4), (41.7, 4.4), (41.4, 14.1), (32.6, 14.1),
                 (32.6, 8.1), (28.5, 8.1), (28.5, 4.6), (7.5, 4.6), (7.5, 10.6)] + right[::-1] + left[::-1] + [(-11.2, 10.6)])]
    # Its mark: the villa's front, two bays and the arched porch over the steps.
    mark = ['....###....',
            '###########',
            '.#########.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#.#...#.#.',
            '.###...###.',
            '.###...###.',
            '.#########.']
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
