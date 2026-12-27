"""Arab Museum of Contemporary Art (AMOCA), in the environmental centre of the Bet Netufa towns association, Sakhnin.

A stone and mud-brick building by Abed Elrahman Yassin, a pupil of Hassan Fathy (Green Prophet, 2012), on the eastern
edge of the town, off the road that ends in Doha Street: a barrel vault, a domed porch with one tall arch, an arcade, a
two-storey block with a large dome behind it, all round a small court, and three blue-green wind towers above them.

The building is not mapped. It was found on the aerial pictures by its shape: vault, porch dome, court, large dome and
tower shadows lie as in the photograph of the entrance front (israel21c and Green Prophet, seen from the west). The long
flat-roofed building that touches it on the east is not drawn: no source shows that it belongs to the museum.
Sources: that photograph; Esri World Imagery, the present picture and dated ones of the Wayback archive.
Published: one tower 12 m high (Green Prophet). Measured on the aerial picture (good to a metre or two): the plan.
Estimated from the photograph: vault 7 m, porch 8.6 m, dome over it 10 m, arcade 4.9 m, south block 8.5 m, towers 11 to
12.5 m; the two nearer towers' exact places; the large dome (9 m), hidden from the front.

`along` runs with the vault (bearing 80, away from the entrance front), `out` to its right, southwards.
"""
import math


def draw(h):
    s = h.site(80, 32.86965, 35.31685)
    P = h.part
    p = []
    # barrel vault on the north side
    a0, a1, o0, o1, spring, rise = -13.6, 5.0, -8.8, -1.8, 5.2, 1.8
    p.append(P(s.box(a0, a1, o0, o1), 0, spring))
    n, half, mid = 6, (o1 - o0) / 2, (o0 + o1) / 2
    R = (half * half + rise * rise) / (2 * rise)
    for i in range(n):
        z = rise * (i + 0.5) / n
        w = math.sqrt(R * R - (R - rise + z) ** 2)
        p.append(P(s.box(a0, a1, mid - w, mid + w), round(spring + rise * i / n, 2), round(spring + rise * (i + 1) / n, 2)))
    # domed pavilion at the vault's far end
    p.append(P(s.box(6.5, 14.5, -10.2, -2.6), 0, 4.8))
    p.append(P(s.circle(10.5, -6.4, 3.4), 4.8, 6.9, 2.1, 'dome'))
    # flat roofs round the court
    p.append(P(s.box(-10.5, 14.5, -1.8, 1.6), 0, 4.6))
    p.append(P(s.box(11.8, 14.5, 1.6, 13.5), 0, 4.6))
    # the porch: two piers, the wall above the arch, the dome behind
    x0, x1, y0, y1, H = -18.2, -11.0, -0.9, 6.3, 8.6
    p.append(P(s.box(x0 + 2.2, x1, y0, y1), 0, H - 0.6))
    p += [P(s.box(x0, x0 + 2.2, y0, y0 + 1.3), 0, H), P(s.box(x0, x0 + 2.2, y1 - 1.3, y1), 0, H),
          P(s.box(x0, x0 + 2.2, y0 + 1.3, y0 + 2.2), 5.2, H), P(s.box(x0, x0 + 2.2, y1 - 2.2, y1 - 1.3), 5.2, H),
          P(s.box(x0, x0 + 2.2, y0 + 2.2, y1 - 2.2), 6.3, H)]
    p.append(P(s.circle(-13.6, 2.7, 2.6), H - 0.6, 10.0, 1.8, 'dome'))
    # arcade between the porch and the south block: four piers and a wall over them
    q0, q1 = 6.3, 15.6
    p.append(P(s.box(-12.2, -11.6, q0, q1), 3.3, 4.9))
    for k in range(4):
        o = q0 + k * (q1 - q0 - 1.0) / 3
        p.append(P(s.box(-12.2, -11.6, o, o + 1.0), 0, 3.3))
    p.append(P(s.box(-11.6, -8.8, q0, q1), 0, 4.7))
    # south block and the strip behind it, with the large dome
    p.append(P(s.box(-14.6, -0.8, 15.6, 28.4), 0, 8.5))
    p.append(P(s.box(-0.8, 14.5, 13.5, 28.4), 0, 5.2))
    p.append(P(s.circle(5.4, 22.7, 5.2), 5.2, 9.0, 3.8, 'dome'))
    # wind towers, each with a wider sloping cap
    for a, o, top in ((-5.2, 5.6, 11.0), (-3.6, 14.3, 11.3), (-5.6, 23.6, 12.5)):
        p.append(P(s.box(a - 1.2, a + 1.2, o - 1.3, o + 1.3), 0, top - 0.9))
        p.append(P(s.box(a - 1.6, a + 1.6, o - 1.7, o + 1.7), top - 0.9, top - 0.5))
        p.append(P(s.box(a - 1.6, a + 0.4, o - 1.7, o + 1.7), top - 0.5, top))
    return {
        'o': [s.ring([(-13.6, -8.8), (5, -8.8), (6.5, -10.2), (14.5, -10.2), (14.5, 28.4), (-14.6, 28.4), (-14.6, 15.6),
                      (-12.2, 15.6), (-12.2, 6.3), (-18.2, 6.3), (-18.2, -0.9), (-13.6, -0.9)])],
        'p': p,
        'v': 80,
        'g': ['.........##',
              '......##.#.',
              '...#..#..#.',
              '..###.#.###',
              '.#####.#..#',
              '##.#.###..#',
              '##.#.#.#..#',
              '##.#.#.#..#',
              '###########'],
    }
