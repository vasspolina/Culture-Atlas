"""McMillan Memorial Library, Banda Street, Nairobi: the neoclassical library built for Lady Lucie McMillan in memory of
her husband, foundation stone 3 June 1929, opened June 1931 (Book Bunk's pages on Google Arts & Culture; Wikipedia).
The sources read name no architect.

Sources: the ground-floor plan, the bird's-eye drawing and the rear view in Book Bunk's 2022 restoration concept (Google
Arts & Culture), front and corner photographs from the same pages, OpenStreetMap, and Esri from above.
Measured: the plan. It carries no dimensions; scaled to OpenStreetMap's 28.5 m front it gives rear wings of 7.9 by 8.9 m,
which OpenStreetMap has as well, so scale and position hold to about half a metre. OpenStreetMap leaves a gap between
the wings and the main block that the plan does not have; it is closed here. Estimated: all heights, from the front
photograph against the 22 m between the outer pilasters (floor 2 m above ground, columns 6.4 m, cornice about 10.4 m,
balustrade about 12.2 m); the rear wings, from the concept drawings, about 7.2 m.
Only what stands today is drawn: the lift, stairs, terraces and pavilions of the concept are proposals and are left out.

`along` runs along the front from its west end (0) to its east end (28.5), bearing 64; `out` runs towards Banda Street,
from the main block's back wall (-1.9) to the foot of the steps (17); the rear wings reach back to -10.8.
"""
import math

M = 28.5     # the front's length; the plan is symmetrical about its middle


def draw(h):
    s = h.site(64, h.pin[0] - 1.0 / 111320, h.pin[1] - 14.2 / 111292)
    part = h.part
    both = lambda pts: [(M - a, o) for a, o in reversed(pts)]
    p = []
    # The front corners are hollowed out in a quarter circle between the side walls and the front pavilions.
    hollow = [(0, 7.5), (1.0, 7.5), (1.0, 8.0)] + [(1.0 + 1.8 * math.sin(t), 9.8 - 1.8 * math.cos(t)) for t in (0.4, 0.8, 1.2)] \
        + [(2.8, 10.0), (3.25, 10.0), (3.25, 10.6), (8.3, 10.6)]
    front = hollow + both(hollow)
    body = [(0, -1.9)] + hollow + [(8.3, 7.1), (M - 8.3, 7.1)] + both(hollow) + [(M, -1.9)]
    whole = [(0, -1.9)] + front + [(M, -1.9)]
    grow = lambda pts, d: [(a + (d if a > M / 2 else -d), o + (d if o > 3 else -d)) for a, o in pts]
    p.append(part(s.ring(grow(whole, 0.2)), 0, 2.0))        # basement
    p.append(part(s.ring(body), 2.0, 8.4))                  # main floor and gallery, open at the porch
    p.append(part(s.ring(whole), 8.4, 9.9))                 # entablature
    p.append(part(s.ring(grow(whole, 0.6)), 9.9, 10.4))     # cornice
    # The balustrade round the roof, and the low hipped roof with its skylight inside it.
    wall = lambda a0, a1, o0, o1, top=12.0: p.append(part(s.box(a0, a1, o0, o1), 10.4, top))
    wall(0, M, -1.9, -1.4, 11.6)
    wall(0, 0.5, -1.4, 7.5)
    wall(M - 0.5, M, -1.4, 7.5)
    wall(0.5, 3.25, 7.2, 7.6)
    wall(M - 3.25, M - 0.5, 7.2, 7.6)
    wall(3.25, 3.75, 7.6, 10.6)
    wall(M - 3.75, M - 3.25, 7.6, 10.6)
    wall(3.75, 7.5, 10.1, 10.6)
    wall(M - 7.5, M - 3.75, 10.1, 10.6)
    p.append(part(s.box(1.2, M - 1.2, -1.0, 6.8), 10.4, 11.7, 1.3, 'hipped'))
    p.append(part(s.box(11.5, 17.0, 1.9, 3.7), 11.2, 12.0))
    # The portico: floor, six columns (pairs at the ends), entablature, cornice and its taller balustrade.
    p.append(part(s.box(7.45, 21.05, 10.6, 12.3), 0, 2.0))
    for a in (8.35, 9.5, 12.6, 15.9, 19.0, 20.15):
        p.append(part(s.circle(a, 11.4, 0.42, 12), 2.0, 8.4))
    p.append(part(s.box(7.7, 20.8, 10.6, 12.0), 8.4, 9.9))
    p.append(part(s.box(7.1, 21.4, 11.2, 12.6), 9.9, 10.4))
    p.append(part(s.box(7.7, 20.8, 11.4, 11.9), 10.4, 12.3))
    p.append(part(s.box(7.7, 8.2, 10.1, 11.4), 10.4, 12.3))
    p.append(part(s.box(20.3, 20.8, 10.1, 11.4), 10.4, 12.3))
    # The steps between two pedestals, each with a stone lion.
    for k in range(6):
        p.append(part(s.box(10.0, 18.5, 12.3 + k * 0.62, 12.92 + k * 0.62), 0, 1.8 - k * 0.27))
    p.append(part(s.box(9.0, 19.5, 16.02, 17.0), 0, 0.2))
    for a in (8.9, 18.45):
        p.append(part(s.box(a, a + 1.15, 12.3, 16.0), 0, 1.7))
        p.append(part(s.box(a + 0.25, a + 0.9, 13.3, 15.6), 1.7, 2.3))
        p.append(part(s.box(a + 0.25, a + 0.9, 14.9, 15.6), 2.3, 2.9))
    # Behind: two lower wings, and the chimney breast of the reading room between them.
    for a in (0, M - 7.9):
        p.append(part(s.box(a, a + 7.9, -10.8, -1.9), 0, 7.2))
        p.append(part(s.box(a - 0.2, a + 8.1, -11.0, -1.9), 6.4, 6.7))
    p.append(part(s.box(11.4, 17.1, -5.7, -1.9), 0, 2.6))
    p.append(part(s.box(11.4, 17.1, -3.9, -1.9), 2.6, 7.2))
    p.append(part(s.box(13.0, 15.6, -4.3, -1.9), 2.6, 8.4, 0.8, 'gabled'))
    p.append(part(s.box(13.8, 14.9, -2.9, -1.9), 7.6, 12.6))
    mark = ['..#######..',
            '###########',
            '###########',
            '..#######..',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '..#######..']
    o = [(0, -10.8), (7.9, -10.8), (7.9, -1.9), (11.4, -1.9), (11.4, -5.7), (17.1, -5.7), (17.1, -1.9), (M - 7.9, -1.9),
         (M - 7.9, -10.8), (M, -10.8)] + [(M, 7.5), (M - 3.25, 10.6), (21.05, 10.6),
         (21.05, 12.3), (19.6, 12.3), (19.6, 17.0), (8.9, 17.0), (8.9, 12.3), (7.45, 12.3), (7.45, 10.6), (3.25, 10.6), (0, 7.5)]
    # From Banda Street, looking at the portico.
    return {'o': [s.ring(o)], 'p': p, 'v': 334, 'g': mark}
