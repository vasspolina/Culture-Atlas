"""The Museum of Modern Art, Gunma, Takasaki (1974): a row of 12 m cubes, with a turned wing standing over a pool on legs.

By Arata Isozaki, commissioned in 1971. The museum's page on the building (mmag.pref.gunma.jp/architecture) says it is made of
cube frames 12 m a side, with outer panels of 1.2 m, and was enlarged with a theatre in 1994 and a contemporary wing in 1998.
The plan is traced from the aerial picture of Japan's mapping agency, moved 1 m towards OpenStreetMap's outline. Entrance block,
turned wing and the galleries' end block are 12 m by that rule; the rest is estimated against them from the museum's own oblique
aerial and from photographs (jomo-news.co.jp, tokyo-np.co.jp, ameblo.jp/hituzou, tokinowasuremono.com): long galleries 9 and
10.4 m, block behind the entrance 14.4 m, wings of the 1990s 12 to 14.4 m, porch 5.4 m. The north side is known from above alone.
The white block to the north-east, against the grey Museum of History next door, is left out: no source says whose it is.
`along` runs east (92.2 degrees), along the front; `out` runs south, to the park.
"""

def draw(h):
    s = h.site(92.2, 36.298716, 139.078647)
    p = [
        # The turned wing: a box of cubes on legs, open below, closed only at the back.
        h.part(s.ring([(-73, 14.2), (-61, 21.6), (-73.8, 42.6), (-85.8, 35.2)]), 6, 12),
        h.part(s.ring([(-73, 14.2), (-61, 21.6), (-63.6, 25.9), (-75.6, 18.5)]), 0, 6),
        # The long galleries between their end blocks.
        h.part(s.ring([(-59.4, -9.5), (-12.5, -9.5), (-12.5, 12.8), (-59.4, 12.8)]), 0, 9),
        h.part(s.box(-59.4, -12.5, -20, -9.5), 0, 10.4),
        h.part(s.box(-59.4, -12.5, -24, -20), 0, 9),
        h.part(s.box(-59.4, -12.5, 12.8, 15.5), 0, 4),
        h.part(s.box(-72.4, -59.4, -23.6, -10.4), 0, 12),
        h.part(s.ring([(-65.4, -10.4), (-59.4, -10.4), (-59.4, 13.2), (-77, 13.2), (-77, 1), (-65.4, 1)]), 0, 9.6),
        # The entrance block with its long roof light, the square beside it and the higher block behind.
        h.part(s.box(-12.5, 17.4, -23.6, 26.2), 0, 12),
        h.part(s.box(-.4, 5.3, -10, 13.6), 12, 13.4),
        h.part(s.box(17.4, 30.4, 13.4, 26.2), 0, 12),
        h.part(s.box(-12, 17.4, -34.8, -23.6), 0, 14.4),
        # The wings of the 1990s to the north-west.
        h.part(s.box(-78.4, -40, -38.4, -25.6), 0, 12),
        h.part(s.box(-87.2, -62.2, -53.9, -40.4), 0, 12),
        h.part(s.box(-84.4, -63.2, -50, -44.8), 12, 13.4, 1.4, 'gabled'),
        h.part(s.box(-62.2, -39.2, -53.5, -40.4), 0, 12),
        h.part(s.box(-39.2, -13.6, -53.5, -28.4), 0, 14.4),
        h.part(s.box(-39.2, -23, -28.4, -23.6), 0, 9),
        # The covered way and the porch at the drive.
        h.part(s.box(1.4, 5.7, 26.2, 42.4), 0, 4.2),
        h.part(s.box(-5, 7.8, 42.4, 52.6), 0, 1),
        h.part(s.box(-2.6, 5.8, 42.4, 45.4), 1, 5.4),
        h.part(s.box(-2.6, 5.8, 45.4, 50.4), 4.2, 5.4),
        h.part(s.box(-2.6, -1.4, 45.4, 50.4), 1, 4.2),
        h.part(s.box(4.6, 5.8, 45.4, 50.4), 1, 4.2),
    ]
    # The legs of the turned wing, at the ends and the middle of its long sides.
    ux, uy = (-73.8 + 61) / 24.6, (42.6 - 21.6) / 24.6       # down its length
    vx, vy = -12 / 14.1, -7.4 / 14.1                          # across it
    for t in (11.5, 22.7):
        for w in (0, 12.2):
            q = [(-61 + ux * (t + i) + vx * (w + j), 21.6 + uy * (t + i) + vy * (w + j)) for i, j in ((0, 0), (1.9, 0), (1.9, 1.9), (0, 1.9))]
            p.append(h.part(s.ring(q), 0, 6))
    # The stairs on both sides of the porch, up to its roof.
    for a0, a1 in ((-4.6, -2.6), (5.8, 7.8)):
        for i in range(6):
            p.append(h.part(s.box(a0, a1, 50.4 - (i + 1) * 1.2, 50.4 - i * 1.2), 0, round(1 + .73 * (i + 1), 2)))
    o = [(-87.2, -53.9), (-13.6, -53.5), (-13.6, -34.8), (17.4, -34.8), (17.4, 13.4), (30.4, 13.4), (30.4, 26.2), (5.7, 26.2), (5.7, 42.4), (7.8, 42.4), (7.8, 52.6), (-5, 52.6), (-5, 42.4),
         (1.4, 42.4), (1.4, 26.2), (-12.5, 26.2), (-12.5, 15.5), (-59.4, 15.5), (-59.4, 13.2), (-65, 13.2), (-65, 19.2), (-61, 21.6), (-73.8, 42.6), (-85.8, 35.2), (-77, 20.8), (-77, 1), (-65.4, 1),
         (-65.4, -10.4), (-72.4, -10.4), (-72.4, -25.6), (-78.4, -25.6), (-78.4, -38.4), (-62.2, -38.4), (-62.2, -40.4), (-87.2, -40.4)]
    mark = ['###########',
            '#.#######.#',
            '#.#######.#',
            '###########',
            '###########',
            '##.......##',
            '##.......##',
            '##.......##',
            '##.......##']
    return {'o': [s.ring(o)], 'p': p, 'v': 25, 'g': mark}
