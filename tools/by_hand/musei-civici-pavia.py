"""Musei Civici di Pavia, in the Castello Visconteo: three wings round a great court, with two corner towers on the entrance front. The fourth side
and its two towers were destroyed in the battle of 1525.

Outline and heights: Lombardy's town map (1:2,000), which agrees with OpenStreetMap. The castle stands in a dry moat 6.2 m below the court and the
entrance bridge (75.7 and 81.9 m above the sea); the drawing starts from the court and the bridge, so 6.2 m of wall in the moat is not shown.
Measured from the moat: towers 41.7 m; the wings 22.1 m to the foot of the battlements (town map), 25.1 m to the eaves (OpenStreetMap). Checked by
fitting the cameras of two photographs to the plan: wings 26.6 and 25.4 m, towers 44.3 and 38.1 m, so the map's figures were kept.
Ceiling of the court's loggia 14.1 m above the court (town map). Gate tower on the bridge 8.7 m.
Read off aerials and photographs: roofs, battlemented wall on the court, arcade under the loggia.
Estimated: slope of the roofs, crowns of the arches (6.4 m), the number of piers. Battlements are drawn as plain wall.
Not drawn: stumps of the lost north-east wing, the walls beyond it, bridges and moat.

`along` runs north-east, away from the entrance front; `out` south-east.
"""


def draw(h):
    s = h.site(33.5, 45.19049, 9.15878)
    part = h.part

    def plane(ring, falls, low, top):
        q = part(s.ring(ring), low, top, round(top - low, 2), 'skillion')
        q[5] = falls % 360
        return q
    E, I, R = 18.9, 18, 21.7                           # eaves outside, eaves towards the court, ridge
    NE, SE, SW, NW = 33.5, 123.5, 213.5, 303.5
    p = [part(s.ring([(-61.4, -54.8), (-60.1, 53.8), (-46.6, 53.8), (-47.4, -54.8)]), 0, I),
         part(s.ring([(-47.6, -69.2), (41.3, -69.6), (41.3, -56.2), (-47.6, -54.8)]), 0, I),
         part(s.ring([(-46.4, 53.6), (45.2, 53), (45.3, 66.4), (-46.4, 67.6)]), 0, I)]
    for ring, falls, low in [([(-61.9, -54.8), (-60.6, 53.8), (-53.4, 53.8), (-54.4, -54.8)], SW, E), ([(-54.4, -54.8), (-53.4, 53.8), (-46.3, 53.8), (-47.1, -54.8)], NE, I),
                             ([(-47.6, -69.7), (41.3, -70.1), (41.3, -63), (-47.6, -62)], NW, E), ([(-47.6, -62), (41.3, -63), (41.3, -56), (-47.6, -54.6)], SE, I),
                             ([(-46.4, 60.6), (45.3, 59.7), (45.3, 66.9), (-46.4, 68.1)], SE, E), ([(-46.4, 53.4), (45.3, 52.8), (45.3, 59.7), (-46.4, 60.6)], NW, I)]:
        p.append(plane(ring, falls, low, R))
        if low > I:
            p.append(part(s.ring(ring), I, low))       # outer wall and battlements, a little higher than the wall on the court
    # corner towers
    for a0, a1, o0, o1 in [(-63.6, -47.6, -70.7, -54.8), (-61.9, -46.4, 53.8, 70)]:
        p += [part(s.box(a0, a1, o0, o1), 0, 35.5), part(s.box(a0 - 1, a1 + 1, o0 - 1, o1 + 1), 35.5, 39.2, 3.7, 'pyramidal')]
    # loggia round the court on its arcade
    a, b, n, m = -47.3, -41, -50.3, 47                 # a..b: gallery of the entrance wing; n and m: court faces of the two others
    p += [part(s.ring([(a, -54.7), (46.8, -56.2), (46.8, -51), (b, n + .2)]), 6.4, 14),
          part(s.ring([(a, -54.7), (b, n + .2), (b, m), (a, 53.7)]), 6.4, 14),
          part(s.ring([(a, 53.7), (b, m), (41.8, 46.4), (41.8, 52.8)]), 6.4, 14),
          plane([(a, -54.7), (46.8, -56.2), (46.8, -51), (b, n + .2)], SE, 14, 15.4),
          plane([(a, -54.7), (b, n + .2), (b, m), (a, 53.7)], NE, 14, 15.4),
          plane([(a, 53.7), (b, m), (41.8, 46.4), (41.8, 52.8)], NW, 14, 15.4),
          part(s.ring([(b, n), (46.8, -51.2), (46.8, -50.5), (b, n + .7)]), 14, 16.4),
          part(s.box(b - .7, b, n, m), 14, 16.4),
          part(s.ring([(b, m - .7), (41.8, 45.7), (41.8, 46.4), (b, m)]), 14, 16.4)]
    k, j = 10, 10
    for i in range(k + 1):
        x = b - .5 + i * (41.3 - b) / k
        p += [part(s.box(x - .5, x + .5, n - (x - b) * .008, n + 1 - (x - b) * .008), 0, 6.4), part(s.box(x - .5, x + .5, m - 1 - (x - b) * .007, m - (x - b) * .007), 0, 6.4)]
    p += [part(s.box(b - 1, b, n + i * (m - n) / j - .5, n + i * (m - n) / j + .5), 0, 6.4) for i in range(1, j)]
    # gate tower on the entrance bridge: two piers and the storey over the passage
    p += [part(s.box(-81.1, -75, -6.6, -3.4), 0, 8.7), part(s.box(-81.1, -75, 1, 4.2), 0, 8.7), part(s.box(-81.1, -75, -3.4, 1), 5.6, 8.7)]
    court = [(b, n), (46.8, -51), (46.8, -56.2), (41.3, -56.2), (41.3, -69.6), (-47.6, -69.2), (-47.6, -70.7), (-63.6, -70.7), (-63.6, -54.8), (-61.4, -54.8),
             (-60.1, 53.8), (-61.9, 53.8), (-61.9, 70), (-46.4, 70), (-46.4, 67.6), (45.3, 66.4), (45.2, 53), (41.8, 52.8), (41.8, 46.4), (b, m)]
    return {'o': [s.ring(court), s.box(-81.1, -75, -6.6, 4.2)], 'p': p, 'v': 5,
            'g': ['##.......##',
                  '###.....###',
                  '##.......##',
                  '##.......##',
                  '###########',
                  '###########',
                  '##.#.#.#.##',
                  '###########',
                  '##.#.#.#.##',
                  '#####.#####',
                  '#####.#####']}
