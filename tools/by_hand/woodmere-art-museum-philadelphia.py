"""Woodmere Art Museum, 9201 Germantown Avenue, Philadelphia (the museum calls it Charles Knox Smith Hall): a stone Victorian house with
a tower and a long porch, low stone galleries beside it, and the round-ended gallery behind.

Measured: the open USGS laser survey of 2015 (DE_DelawareValley_HD_2015), above the drive in front of the porch: tower 18.1 m, its
eaves 15 m, house 11.1 m, eaves about 10 m, round-ended gallery 8.3 m with roof lights to 9 m, east wing 7.1 m, front galleries 4.5
to 6 m, porch 4.5 m, rear terrace block 3.2 m. The ground falls about 3 m to the back, which the flat map does not show.
The plan is the survey's, moved 1.1 m along to sit on OpenStreetMap's outline.
Estimated: the wall behind the porch, and the number and places of the porch's columns (photographs show them, not measured).
Left out: chimneys, the iron cresting, the tower's dormers, the sculpture. Not drawn: the museum's second building, Frances M.
Maguire Hall at 9001 Germantown Avenue.

`along` runs along the front to the south-east (bearing 128.5), `out` runs south-west to the drive.
"""
import math


def draw(h):
    s = h.site(128.5, 40.083106, -75.21971)
    p = []
    add = lambda pts, base, top, roof=0, shape='': p.append(h.part(s.ring(pts), base, top, roof, shape))
    box = lambda a0, a1, o0, o1, base, top, roof=0, shape='': p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    # the round-ended gallery and its roof lights
    big = [(-1.4, -15.6), (-7.5, -16), (-9.3, -18.2), (-9.7, -22.5), (-8.6, -26.5), (-6.6, -29.8), (-3.6, -32.7), (0, -34.5), (3, -35.1), (13.1, -35.1),
           (13.1, -24), (6.5, -24), (6.5, -15.6)]
    add(big, 0, 8.3)
    box(-3, 3, -32, -21, 8.2, 9)
    box(4.5, 12.4, -32, -26, 8.2, 9)
    # low galleries
    box(-1.4, 9.7, -9, 6.2, 0, 4.6)
    box(-1.4, 5, 6.2, 7.6, 0, 4.6)
    box(-1.4, 16.5, -15.6, -9, 0, 5.5)
    box(6.5, 16.5, -24, -15.6, 0, 6)
    box(13.1, 17.5, -40, -24, 0, 5.6)
    add([(12.9, -48.7), (23.5, -48.6), (25.3, -45.4), (26.3, -42.3), (26.3, -38.3), (25.5, -34.7), (23.4, -31.1), (20, -28.3), (17.5, -27), (17.5, -40), (12.9, -40)], 0, 3.2)
    # east wing
    add([(16.5, -25.5), (26, -25.3), (27.6, -23.5), (27.6, -19.6), (26, -18.1), (24.4, -18), (24.4, -13.4), (16.5, -13.4)], 0, 7.1)
    add([(24.4, -6.8), (26, -6.8), (27.7, -5.3), (27.7, -.7), (26, .9), (24.4, .9)], 0, 4.9)
    # the house: cross-gabled over a shallow hip, the low part behind it
    box(15.9, 24.3, -13.4, -9.3, 0, 9.3)
    box(16.7, 20.3, -12.7, -10, 9.2, 12.5)
    box(9.6, 24.4, -9.3, 1.2, 0, 11.1, 1.1, 'hipped')
    box(9.6, 17.4, -5.5, 3.4, 0, 11.15, 1.1, 'gabled')
    box(9.6, 17.4, 3.4, 6.2, 0, 4.4)
    p.append(h.part(s.circle(10.5, 2.7, 2.05, 20), 4.3, 8.3))
    # the tower: walls, the bay at its foot, eaves and mansard
    box(17.4, 23.7, .1, 6.1, 0, 14.9)
    add([(17.4, 6), (17.9, 7.6), (19.3, 8.4), (21.8, 8.4), (23.2, 7.6), (23.7, 6)], 0, 8)
    box(16.7, 24.4, -.6, 6.8, 14.7, 15.1)
    for k in range(6):
        d = .35 + .13 * k
        box(16.7 + d, 24.4 - d, -.6 + d, 6.8 - d, 15.1 + .5 * k, 15.6 + .5 * k)
    # the porch, its gabled carriage porch and their columns
    add([(5, 6.2), (17.4, 6.2), (17.4, 5), (25.9, 5), (25.9, 7.8), (24.2, 9.8), (22.8, 10.4), (5, 10.4)], 4, 4.5)
    box(14.5, 19.2, 9.4, 16.3, 4, 5.1, .7, 'gabled')
    for a, o in [(5.4, 10), (8.4, 10), (11.4, 10), (14.9, 10), (18.8, 10), (22.4, 10), (25.4, 7.6), (14.9, 15.8), (18.8, 15.8)]:
        p.append(h.part(s.circle(a, o, .25, 8), 0, 4))
    o = s.ring(big[:10] + [(12.9, -40), (12.9, -48.7), (23.5, -48.6), (25.3, -45.4), (26.3, -42.3), (26.3, -38.3), (25.5, -34.7), (23.4, -31.1), (20, -28.3),
                (17.5, -27), (17.5, -25.5), (26, -25.3), (27.6, -23.5), (27.6, -19.6), (26, -18.1), (24.4, -18), (24.4, -6.8), (26, -6.8), (27.7, -5.3),
                (27.7, -.7), (26, .9), (24.4, .9), (24.4, 5), (25.9, 5), (25.9, 7.8), (24.2, 9.8), (22.8, 10.4), (19.2, 10.4), (19.2, 16.3), (14.5, 16.3),
                (14.5, 10.4), (5, 10.4), (5, 7.6), (-1.4, 7.6)])
    return {'o': [o], 'p': p, 'v': 60, 'g': [
        '.......###.',
        '.......###.',
        '.......###.',
        '...##..###.',
        '..####.###.',
        '..########.',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#']}
