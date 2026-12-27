"""Jerusalem Artists House, 12 Shmuel HaNagid Street, Jerusalem: the first home of the Bezalel school.

A stone house of 1890, bought for the Bezalel School of Arts and Crafts, which moved in in 1908. A battlemented front
with a battlemented tower rising out of its middle, three pointed windows on each of the tower's two upper floors, and
an iron menorah on top.

Sources: OpenStreetMap way 159993326 (the outline); photographs of the street front (Time Out Israel; the house's own
site art.org.il, which also has an early view with the tower from the street corner); Esri World Imagery. Dates: the
house's site and Ynet.
Measured: the outline (OSM); the tower's width and place in the front, and the heights, are read off the front-on
photograph with the mapped 16.2 m front as the scale: wings 9.6 m to the battlements, tower 13.6 m. The foot of the
wall is hidden by the garden, so all heights share about a metre of doubt. Estimated: the tower's depth (5.5 m), the
low box on the roof. Trees hide part of the roof from above; it is drawn flat and whole.

`along` runs up the street front from its south corner (bearing 16.5, northwards); `out` is negative into the house.
"""

OUT = [(-2.1, 14.2), (-6.8, -1.3), (11.7, -6.8), (13.5, -0.5), (16.3, 8.7)]


def draw(h):
    g = h.site(0, 31.7799, 35.2144)
    P = h.part
    ring = g.ring([(n, e) for e, n in OUT])
    c = g.at(-6.8, 11.7)
    s = h.site(16.5, c[1], c[0])
    L = 16.15
    W, T = 8.9, 12.9            # roof level behind the battlements: wings, tower
    t0, t1, d = 5.3, 11.0, 5.5
    p = [P(ring, 0, W - 0.6)]
    # parapets of the front and the side returns
    p += [P(s.box(0, t0, -0.5, 0), W - 0.6, W), P(s.box(t1, L, -0.5, 0), W - 0.6, W),
          P(s.box(0, 0.5, -18.6, -0.5), W - 0.6, W), P(s.box(L - 0.5, L, -18.4, -0.5), W - 0.6, W)]

    def merlons(a0, a1, n, z):
        step = (a1 - a0 - 0.6) / (n - 1)
        return [P(s.box(a0 + i * step, a0 + i * step + 0.6, -0.5, 0), z, z + 0.7) for i in range(n)]
    p += merlons(0, t0 - 0.5, 5, W) + merlons(t1 + 0.5, L, 5, W)
    p.append(P(s.box(t0, t1, -d, 0.1), 0, T))
    p += [P(s.box(t0 + i * 1.275, t0 + i * 1.275 + 0.6, -0.5, 0.1), T, T + 0.7) for i in range(5)]
    for a in (t0, t1 - 0.5):
        p += [P(s.box(a, a + 0.5, -o - 0.6, -o), T, T + 0.7) for o in (1.3, 2.6, 3.9)]
    p += [P(s.box(t0 + i * 1.275, t0 + i * 1.275 + 0.6, -d, -d + 0.5), T, T + 0.7) for i in range(5)]
    p.append(P(s.box(7.0, 11.0, -11.5, -7.5), W - 0.6, W + 1.2))
    # the menorah: stem and arms
    m = (t0 + t1) / 2
    p += [P(s.box(m - 0.1, m + 0.1, -0.5, -0.3), T, T + 2.0), P(s.box(m - 0.8, m + 0.8, -0.5, -0.3), T + 1.7, T + 2.0)]
    return {
        'o': [ring],
        'p': p,
        'v': 286,
        'g': ['...#.#.#...',
              '...#####...',
              '...#.#.#...',
              '...#.#.#...',
              '#.######.#.',
              '###########',
              '#..#.#.#..#',
              '#..#.#.#..#',
              '#..#####..#',
              '###########'],
    }
