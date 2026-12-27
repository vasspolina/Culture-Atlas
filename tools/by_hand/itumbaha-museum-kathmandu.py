"""Itumbaha (Itum Bahal), Kathmandu: the Buddhist monastery whose rooms hold the museum. Four two-storey brick wings
with overhanging tiled roofs close round one court, which has a small shrine pavilion under a metal roof and a gilt spire.

From a view over the roofs from the square (Nepali Times; the print is reversed left to right, as the photographs taken
on the ground show), photographs of the court and of the wall to the square (The Longest Way Home), and the Esri aerial.
The aerial gives the ridges, a square of 21.7 m, and the eaves; OpenStreetMap maps the same square, 26.5 m, but lying
about 8 m to the south-west; its neighbours on the street map are shifted the same way by 2 to 3 m, so the drawing stands
about 3 m south-west of the aerial, to keep its place among them. No height is published: walls, ridges (8.2 m) and pavilion are estimates from the
photographs. The south wing lies in shadow in the aerial and is drawn like the other three, as the view over the roofs
shows it. Left out: the school and houses against the north side, and the chaityas in the square.
`along` runs north along the wing on the square, `out` runs east towards the square; 0, 0 is the middle of the monastery.
"""


def draw(h):
    b = 11.4
    s = h.site(b, 27.7066603 + 14.3 / 111320, 85.3083304 - 29.7 / 98555)
    p = []
    sq = lambda r: [(-r, -r), (r, -r), (r, r), (-r, r)]

    def add(ring, base, top, roof=0, shape='', down=None):
        q = h.part(ring, base, top, roof, shape)
        q[5] = down
        p.append(q)
        return q

    wall, court, ridge, eave, inner = 14.0, 7.8, 10.85, 15.2, 7.0
    # The walls of the four wings, then the raised walk round the court.
    for side in range(4):
        o, i = sq(wall), sq(court)
        k = (side + 1) % 4
        add(s.ring([o[side], o[k], i[k], i[side]]), 0, 5.0)
    # The roofs: an outer and an inner slope on each wing, meeting at the hips and valleys of the corners.
    downs = [(b + 270) % 360, b, (b + 90) % 360, (b + 180) % 360]
    for side in range(4):
        k = (side + 1) % 4
        r, e, i = sq(ridge), sq(eave), sq(inner)
        add(s.ring([e[side], e[k], r[k], r[side]]), 4.5, 8.2, 3.5, 'skillion', downs[side])
        add(s.ring([r[side], r[k], i[k], i[side]]), 4.8, 8.2, 3.2, 'skillion', (downs[side] + 180) % 360)
    # The gilt finials over the main shrine, on the ridge of the west wing.
    add(s.box(-1.3, 1.3, -ridge - 0.5, -ridge + 0.5), 7.9, 9.0)
    for a in (-0.9, 0, 0.9):
        add(s.circle(a, -ridge, 0.28, 8), 9.0, 10.0 if a else 10.4, 0.8, 'cone')
    # The pavilion in the court: a small shrine inside a ring of posts, on a low platform.
    a, o = 1.4, 1.2
    add(s.box(a - 3.5, a + 3.5, o - 3.5, o + 3.5), 0, 0.7)
    add(s.box(a - 2.2, a + 2.2, o - 2.2, o + 2.2), 0.7, 3.6)
    for x in (-3.2, -1.1, 1.1, 3.2):
        for y in (-3.2, -1.1, 1.1, 3.2):
            if abs(x) > 3 or abs(y) > 3:
                add(s.box(a + x - 0.13, a + x + 0.13, o + y - 0.13, o + y + 0.13), 0.7, 3.5)
    add(s.box(a - 4.3, a + 4.3, o - 4.3, o + 4.3), 3.4, 6.2, 2.6, 'pyramidal')
    add(s.circle(a, o, 0.4, 8), 5.6, 7.5, 1.2, 'cone')
    return {
        'o': [s.ring(sq(wall))],
        'p': p,
        'v': 312,
        'g': ['.....#.....',
              '.....#.....',
              '....###....',
              '..#######..',
              '###########',
              '...........',
              '.#########.',
              '###########',
              '.#.#.#.#.#.',
              '.#########.',
              '.#########.'],
    }
