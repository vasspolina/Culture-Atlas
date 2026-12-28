"""Machida City Museum of Graphic Arts, in Serigaya Park.

A brick building under low copper-green hipped roofs. Its galleries stand in four blocks that step sideways one after another
along a paved court on the east side, so the wall shows a row of corners; a long arm runs west into the hill, a square block
closes the south end behind a taller stair tower, and a low loggia on brick piers runs along the court from the tower to the
door at its open north end.
Plan: OpenStreetMap's outline, which the aerial of the Geospatial Information Authority agrees with to 1 or 2 m; the roofs are
read off that aerial. Measured: 16.6 m from the lowest ground to the top (the PLATEAU city model, 2025), so the tower stands
16.1 m over the court (64.9 m, the same authority's lidar). Off a photograph taken beside the tower: the loggia 5.7 m and the
gallery walls 11 m. Estimated: the rise of the roofs, 2.8 m, and the flat roofs to the west, 8 to 11.5 m. The west side was seen
only from above. The ground west of the building is up to 5 m higher than the court and is not shown.
`along` runs east (bearing 86) from the pin, `out` runs south.
"""


def draw(h):
    s = h.site(86, 35.544167, 139.455)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, 'hipped' if roof else ''))

    # The four stepping blocks, north to south, their roofs running into one another.
    add(2.1, 15.7, -32.5, 8, 0, 13.8, 2.8)
    add(7.6, 21.2, -17.3, 21, 0, 13.8, 2.8)
    add(12.9, 26.6, -2.1, 24, 0, 13.8, 2.8)
    add(18.6, 32.2, 11.6, 34.8, 0, 13.8, 2.8)
    # The long arm to the west.
    add(-29.7, 12.9, 8.4, 22.4, 0, 13.8, 2.8)
    add(-33.4, -29.7, 7.6, 17.4, 0, 6)
    add(-29.7, -18.1, 4.4, 8.4, 0, 8)
    add(-22, -17, 3, 8.4, 8, 11.5)
    # Flat roofs between the arm and the blocks, with the glazed louvres of the middle hall.
    add(-18, -6.8, -5, 8.4, 0, 8)
    add(-6.8, 2.1, -11.2, -.5, 0, 10)
    add(-6.8, 5.5, -.5, 8.4, 0, 8)
    for o in (.4, 3, 5.6):
        add(-6.8, 5.5, o, o + 1.4, 8, 9.2)
    # Behind: two flat strips; the stair tower; the south block.
    add(8, 12.9, 22.4, 34.6, 0, 8)
    add(12.9, 18.6, 24, 50, 0, 10)
    add(18.6, 34.6, 34.8, 42.2, 0, 16.1)
    add(18.6, 36.1, 42.2, 44.4, 0, 10)
    add(15, 32.9, 44.4, 64.7, 0, 13.8, 2.8)
    # The loggia: its floor and steps, six piers, the roof.
    add(26.6, 38, -.8, 11.6, 0, .35)
    add(32.2, 38, 11.6, 34.8, 0, .35)
    add(26.6, 37.2, 0, 11.6, .35, .7)
    add(32.2, 37.2, 11.6, 34.8, .35, .7)
    for o in (.7, 6.6, 12.5, 18.4, 24.3, 30.2):
        add(35.2, 36.4, o, o + 1.3, .7, 4.2)
    add(26.6, 36.4, .7, 11.6, 4.2, 5.7)
    add(32.2, 36.4, 11.6, 34.8, 4.2, 5.7)
    o = [(32.8, 64.8), (33, 44.4), (36.1, 44.4), (36.5, .8), (26.6, .7), (26.7, -2.1), (21.2, -2.1), (21.3, -17.3), (15.7, -17.3), (15.8, -32.4), (2.1, -32.5),
         (1.9, -11.1), (-6.7, -11.2), (-6.8, -4.9), (-18, -5), (-18.1, 4.5), (-29.7, 4.4), (-29.7, 7.6), (-33.4, 7.6), (-33.5, 17.3), (-29.5, 17.4),
         (-29.5, 22.4), (8.1, 22.6), (8, 34.6), (15.1, 34.6), (14.9, 64.6)]
    # From the court: the tower on the left, the stepping walls, the loggia on its piers.
    mark = ['##.......##',
            '##....#####',
            '##.########',
            '###########',
            '###########',
            '###########',
            '########.##',
            '#.#.#.##.##',
            '#.#.#.##.##']
    return {'o': [s.ring(o)], 'p': p, 'v': 220, 'g': mark}
