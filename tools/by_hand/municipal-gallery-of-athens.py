"""Municipal Gallery of Athens on Avdi Square, Metaxourgeio: the old silk factory by Christian Hansen (1834-35), two long two-storey houses
in line along Myllerou street with a gap between them, each with a taller corner house at its outer end and a wing round the corner.

Both houses belong to the gallery (exhibitions are listed at Leonidou and Myllerou and at Germanikou and Myllerou). Architect and dates from
Open House Athens. Plan from OpenStreetMap (ways 321376940 and 456123292), checked on Esri's aerial pictures of 2024 and 2026, which show the
roofs; the long walls on Myllerou stand about 1.5 m nearer the square than mapped, because the map was traced from leaning roofs.
Heights come from no survey (none is open for Athens): solved from three street photographs together against the plan, about half a metre
either way: eaves of the long wings 8.5 m, of the Leonidou wing 8.2, its end wall 9.4 and 11.1 at the tip, tiled eaves of the Leonidou corner
11.4, cornice and parapet of the Germanikou corner 9.8 and 11.4, tips of the two street gables 11.3.
Estimated: the ridges, from the usual pitch of tiled roofs; the Germanikou wing's eaves (7.2), from one photograph. Not drawn: the fire walls
that cut that wing's roof, windows, balconies, the outside stair.

`along` runs south-south-east down Myllerou (bearing 150), `out` west-south-west to that street; the square lies at negative `out`.
"""


def draw(h):
    s = h.site(150, 37.9830099, 23.7193483)
    p = []
    out_, in_, down, up = 240, 60, 150, 330       # the ways the roof faces fall
    B = lambda a, b, c, d, lo, hi: p.append(h.part(s.box(a, b, c, d), lo, hi))

    def slope(pts, lo, hi, falls):
        p.append([[s.ring(pts)], lo - .2, hi, round(hi - lo, 2), 'skillion', falls, 0])
    e = .35
    for (a0, a1, x0, x1, c) in ((-65.9, -31.8, -39.8, -31.8, -39.0), (-26.9, 20.7, -26.9, -18.6, -7.2)):
        # the long wing and the short cross wing at the gap: walls, then roofs that meet
        B(a0, a1, 0, 10.2, 0, 8.4)
        B(x0, x1, -5.1, 0, 0, 8.4)
        m = (x0 + x1) / 2
        k = 10.5
        far = a1 if m > (a0 + a1) / 2 else a0      # the end at the gap
        near = a0 if far == a1 else a1             # the end at the corner house
        g = e if far == a1 else -e
        slope([(near, 10.2 + e), (far + g, 10.2 + e), (m, 5.1), (near, 5.1)], 8.5, k, out_)
        inner = x0 - e if far == a1 else x1 + e
        slope([(near, -e), (inner, -e), (m, 5.1), (near, 5.1)], 8.5, k, in_)
        slope([(far + g, 10.2 + e), (far + g, -5.1 - e), (m, -1.2), (m, 5.1)], 8.5, k, down if far == a1 else up)
        slope([(inner, -5.1 - e), (inner, -e), (m, 5.1), (m, -1.2)], 8.5, k, up if far == a1 else down)
        slope([(x0 - e, -5.1 - e), (x1 + e, -5.1 - e), (m, -1.2)], 8.5, k, in_)
        # the shallow gabled bay in the middle of the street front
        B(c - 6.1, c + 6.1, 10.2, 10.5, 0, 8.6)
        p.append([[s.box(c - 6.4, c + 6.4, 8.2, 10.9)], 8.6, 11.3, 2.45, 'gabled', 150, 0])
    # the corner house on Leonidou street under a tiled hipped roof
    B(20.7, 30.8, -.2, 10.3, 0, 11.1)
    p.append([[s.box(20.1, 31.4, -.8, 10.9)], 11.1, 13.3, 1.95, 'hipped', None, 0])
    # its two-storey wing towards the square, closed by a gabled wall above the roof
    B(20.9, 30.8, -11.0, -.2, 0, 8.1)
    slope([(20.6, -10.6), (25.85, -10.6), (25.85, -.2), (20.6, -.2)], 8.2, 10.3, up)
    slope([(25.85, -10.6), (31.1, -10.6), (31.1, -.2), (25.85, -.2)], 8.2, 10.3, down)
    p.append([[s.box(20.9, 30.8, -11.0, -10.6)], 0, 11.1, 1.7, 'gabled', 150, 0])
    # the corner house on Germanikou street: a cornice, a plain parapet, a low hipped roof inside it
    B(-75.9, -65.9, -2.9, 10.2, 0, 9.4)
    B(-76.3, -65.5, -3.3, 10.6, 9.4, 9.8)
    for a, b, c, d in ((-75.9, -65.9, -2.9, -2.4), (-75.9, -65.9, 9.7, 10.2), (-75.9, -75.4, -2.4, 9.7), (-66.4, -65.9, -2.4, 9.7)):
        B(a, b, c, d, 9.8, 11.4)
    p.append([[s.box(-75.4, -66.4, -2.4, 9.7)], 9.8, 11.4, 1.4, 'hipped', None, 0])
    # the lower wing along Germanikou, hipped at its far end
    B(-75.2, -64.5, -42.8, -2.9, 0, 7.1)
    m = -69.85
    slope([(-75.5, -43.1), (-75.5, -2.9), (m, -2.9), (m, -38.0)], 7.2, 9.3, up)
    slope([(-64.2, -43.1), (-64.2, -2.9), (m, -2.9), (m, -38.0)], 7.2, 9.3, down)
    slope([(-75.5, -43.1), (-64.2, -43.1), (m, -38.0)], 7.2, 9.3, in_)
    # the open steel gallery along the square side of the Leonidou house
    B(-18.6, 20.7, -2.4, 0, 4.1, 4.35)
    for i in range(8):
        a = -18.2 + i * 5.5
        B(a, a + .25, -2.4, -2.15, 0, 4.1)
    outline = [s.ring([(-26.9, -5.1), (-18.6, -5.1), (-18.6, -2.4), (20.7, -2.4), (20.9, -11.0), (30.8, -11.0), (30.8, 10.3), (-26.9, 10.2)]),
               s.ring([(-75.2, -42.8), (-64.5, -42.8), (-64.5, -2.9), (-65.9, 0), (-39.8, 0), (-39.8, -5.1), (-31.8, -5.1), (-31.8, 10.2), (-75.9, 10.2), (-75.9, -2.9), (-75.2, -2.9)])]
    # the corner house on Leonidou with its three doors
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#.......#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.......#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    return {'o': outline, 'p': p, 'v': 12, 'g': mark}
