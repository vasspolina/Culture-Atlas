"""Museo di Torcello, Venice: two medieval brick houses on the island's green. Palazzo del Consiglio has a bell turret at its south corner and an outside
stair beside it; Palazzo dell'Archivio stands over an open ground floor of stone posts, with its own stair running west from the corner.

Plan: Veneto's 1:5,000 survey (OpenStreetMap draws both 1.5 to 2 m further north-west, and the 2024 aerial sides with the survey). No survey of heights is
open here. Heights are worked out from photographs whose camera was found from corners on the plan. Consiglio, two pictures: eaves 5.9 m, brick turret 9.8,
the open bell stage 11.9, spire 13.6. Archivio, one such picture, tempered by the people beside the house in two others: eaves 8.3 m (7.3 to 9.5), beam
over the posts 3.3. Hips and ridges are from the aerial and from two photographs taken from the cathedral's bell tower.
Estimated: how far the roofs rise, the length of the Archivio's stair (from photographs). The survey's low strip at the Consiglio's south-west end, which no photograph
shows, is left out.
Left out: garden walls, well heads, columns and stones on the green.

`along` runs north-east with the Consiglio's front from its south corner (bearing 28), `out` south-east to the green. The Archivio has a frame of its own,
`along` east-south-east with its posts (bearing 118), `out` south-south-west.
"""


def draw(h):
    lat, lon = 45.4985, 12.4187
    k = 77.99e3
    s = h.site(28, lat - 8 / 111320, lon - 31.8 / k)
    r, b, part = s.ring, s.box, h.part

    def lean(t, ring, low, high, falls):
        q = part(t.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    # Palazzo del Consiglio
    L, W, E, R = 15.7, -8, 5.9, 7.5
    p = [part(b(0, L, W, 0), 0, E),
         lean(s, [(2.6, .4), (L + .4, .4), (L - 3.6, -4), (2.6, -4)], E, R, 118), lean(s, [(-.3, -8.4), (L + .4, -8.4), (L - 3.6, -4), (-.3, -4)], E, R, 298),
         lean(s, [(L + .4, .4), (L + .4, -8.4), (L - 3.6, -4)], E, R, 28), lean(s, [(-.3, -4), (2.6, -4), (2.6, -2.5), (-.3, -2.5)], 6.9, R, 118)]
    # turret, four posts, spire
    p += [part(b(0, 2.5, -2.5, 0), 0, 9.8)]
    p += [part(b(x, x + .3, y, y + .3), 9.8, 11.4) for x in (.25, 1.95) for y in (-2.25, -.55)]
    p += [part(b(.15, 2.35, -2.35, -.15), 11.4, 11.9), part(b(.15, 2.35, -2.35, -.15), 11.9, 13.6, 1.7, 'pyramidal')]
    # its stair, down to the south-west
    p += [part(b(-1.2, 0, -2.9, -1.3), 0, 3.1)] + [part(b(-1.2 - .9 * (i + 1), -1.2 - .9 * i, -2.9, -1.3), 0, round(2.6 - .5 * i, 2)) for i in range(5)]
    # Palazzo dell'Archivio: corner piers, posts, the storey over them, a hipped roof
    t = h.site(118, lat - 7.2 / 111320, lon + .4 / k)
    c, part2 = t.box, part
    e = 8.3
    p += [part2(c(-6.8, 6.8, -4.3, 2.9), 0, 3.3), part2(c(-6.8, 6.8, -4.3, 4.3), 3.3, e), part2(c(-6.8, -5.6, 2.9, 4.3), 0, 3.3), part2(c(6, 6.8, 2.9, 4.3), 0, 3.3)]
    p += [part2(c(x - .2, x + .2, 3.8, 4.2), 0, 3.3) for x in (-3.3, -1, 1.3, 3.6)]
    P, Q = (-2.7, 0), (2.7, 0)
    c0, c1, c2, c3 = (-7.2, -4.7), (7.2, -4.7), (7.2, 4.7), (-7.2, 4.7)
    p += [lean(t, [c0, c1, Q, P], e, 9.9, 28), lean(t, [c1, c2, Q], e, 9.9, 118), lean(t, [c2, c3, P, Q], e, 9.9, 208), lean(t, [c3, c0, P], e, 9.9, 298)]
    # its stair, down to the west, over an arch at the wall
    p += [part2(c(-8.8, -6.8, -4.3, -2.8), 3, 4.5)] + [part2(c(-9.8 - i, -8.8 - i, -4.3, -2.8), 0, round(4 - .75 * i, 2)) for i in range(5)]
    return {'o': [r([(0, W), (L, W), (L, 0), (0, 0), (0, -1.3), (-5.7, -1.3), (-5.7, -2.9), (0, -2.9)]), t.ring([(-6.8, -4.3), (6.8, -4.3), (6.8, 4.3), (-6.8, 4.3)])], 'p': p, 'v': 325,
            'g': ['.#.........',
                  '###........',
                  '#.#........',
                  '#.#........',
                  '###........',
                  '###########',
                  '###########',
                  '##.#.###.##',
                  '###########',
                  '##.##.##.##',
                  '#####.#####']}
