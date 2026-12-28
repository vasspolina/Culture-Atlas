"""Museo Capitolare di Atri: the chapter's cloister behind the cathedral, three ranges of two storeys round a wedge-shaped court, with an arcade over an
arcade on the court side, and a low arched walk along the cathedral's east wall.

Measured: every wall line and the height to the eaves (9.5 m above the ground outside; the low walk 4 m), from the Abruzzo region's 1:5,000 building
survey, which lies on the region's aerial of 2018-19. OpenStreetMap has the cathedral but not this block.
From the aerial: tiled roofs with the ridge along each range, meeting on the corners. From photographs of the court: two tiers of arches on the
north, east and south sides. Estimated: the rise of the roofs (1.9 m), the storey line at 4.7 m, the depth of the walks (3.2 m) and the exact number of
arches. The cathedral, its tower and the octagonal chapel beside the court are not the museum and are left out, and so is the well.

`along` runs due east, `out` due south.
"""


def draw(h):
    s = h.site(90, 42.580501, 13.979661)
    r, part = s.ring, h.part
    # outer and inner corners: west end of the north range, north-east, south-east, west end of the south range
    O = [(-19.8, -13.8), (12.9, -32), (21.9, 16.8), (0.8, 21.2)]
    I = [(-15.0, -5.4), (8.1, -13.3), (12.7, 10.1), (-5.6, 13.7)]
    W = [(-17.0, -8.5), (5.6, -16.0), (16.4, 12.6), (-4.9, 16.8)]     # back wall of the walks
    ps = [part(r([(-26.1, -11.5), (-19.8, -13.8), (-15, -5.4), (-18, -4.3), (-24.9, -4.7)]), 0, 9.5),
          part(r([(-24.9, -4.7), (-18, -4.3), (-15.7, 21.1), (-20.2, 21.7)]), 0, 4)]
    n = [9, 9, 7]
    for i in range(3):
        a, b, c, d = O[i], O[i + 1], I[i + 1], I[i]
        ps.append(part(r([a, b, W[i + 1], W[i]]), 0, 9.5))
        ps.append(part(r([W[i], W[i + 1], c, d]), 4.3, 5.7))     # floor and parapet of the upper walk
        ps.append(part(r([W[i], W[i + 1], c, d]), 8.6, 9.5))
        ps.append(part(r([a, b, c, d]), 9.5, 11.4, 1.9, 'gabled'))
        L = ((c[0] - d[0]) ** 2 + (c[1] - d[1]) ** 2) ** .5
        u = ((c[0] - d[0]) / L, (c[1] - d[1]) / L)
        w = (u[1], -u[0])     # away from the court
        for k in range(0 if i == 0 else 1, n[i] + 1):
            t = min(max(L * k / n[i], .35), L - .35)
            x, y = d[0] + u[0] * t + w[0] * .35, d[1] + u[1] * t + w[1] * .35
            ps.append(part(r([(x + p * u[0] + q * w[0], y + p * u[1] + q * w[1]) for p, q in ((-.33, -.33), (.33, -.33), (.33, .33), (-.33, .33))]), 0, 8.6))
    return {
        'o': [r([(-26.1, -11.5), O[0], O[1], O[2], O[3], (-5.1, 16.1), I[3], (-15.7, 21.1), (-20.2, 21.7), (-24.9, -4.7)])],
        'p': ps,
        'v': 340,
        'g': ['###########',
              '###########',
              '#..#...#..#',
              '#..#...#..#',
              '###########',
              '#..#...#..#',
              '#..#...#..#',
              '#..#...#..#'],
    }
