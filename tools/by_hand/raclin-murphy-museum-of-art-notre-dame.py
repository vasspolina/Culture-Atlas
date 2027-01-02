"""Raclin Murphy Museum of Art, University of Notre Dame: a brick and limestone block by Robert A. M. Stern Architects,
opened in 2023 (the museum's own page on the building). One storeyed box with corner pavilions, an attic parapet, a hipped
slate roof cut off flat round a skylight, and on the west front a tall portico with an arch between pairs of columns.

Plan: OpenStreetMap's outline (39 by 51 m), which agrees with the aerial once the lean of the roof is taken off; the
setbacks, the roof and the skylight block are read from the aerial.
Heights: no laser scan is newer than the building. Read from two square-on photographs of the west front and the
architects' elevation, scaled by the 51 m front: parapet 13.6 m, portico 15.2 m, roof 16.6 m (about half a metre either
way), columns 6.9 m, crown of the arch 10.3 m. The depth of the porch, the sunk deck and the height of the
skylight block are estimates.

`along` runs east, `out` runs south; the west front is at the low end of `along`.
"""
import math


def draw(h):
    s = h.site(90, 41.69382, -86.2350)
    P, C = [], -.3                              # C: the middle of the building, out

    def box(a0, a1, o0, o1, lo, hi):
        P.append(h.part(s.box(a0, a1, C + o0, C + o1), lo, hi))

    W, E, T = -26.5, 12.7, 13.6
    N = 25.6
    # the body, and the corner pavilions half a metre proud of it
    box(-24.6, E - .5, -N + .5, N - .5, 0, T)
    for a0, a1 in ((W, -14.5), (.7, E)):
        for o0, o1 in ((-N, -13.8), (13.8, N)):
            box(a0, a1, o0, o1, 0, T)
    for o0, o1 in ((-13.8, -9.0), (9.0, 13.8)):
        box(W + .5, -24.6, o0, o1, 0, T)
    box(E - .5, E, -8.3, 8.3, 0, T)
    # the portico
    F, K = -27.9, -24.6
    for m in (-1, 1):
        def side(a0, a1, o0, o1, lo, hi):
            box(a0, a1, min(m * o0, m * o1), max(m * o0, m * o1), lo, hi)
        side(F, K, 6.8, 9.0, 0, 6.9)
        for c in (2.9, 4.1):
            P.append(h.part(s.circle(F + .6, C + m * c, .42, 16), 0, 6.9))
        side(F, K, 2.3, 9.0, 6.9, 8.0)
        n, r = 7, 2.3                           # the arch, stepped
        for i in range(n):
            t0, t1 = math.pi / 2 * i / n, math.pi / 2 * (i + 1) / n
            side(F, K, r * math.cos((t0 + t1) / 2), 9.0, round(8 + r * math.sin(t0), 2), round(8 + r * math.sin(t1), 2))
    box(F, K, -9.0, 9.0, 10.3, 15.2)
    # the roof: four slopes up to a sunk deck with the skylight block
    a0, a1, o0, o1 = -24.3, 10.6, -23.5, 23.5
    i0, i1, j0, j1 = -17.0, 2.2, -15.5, 15.5
    lo, hi = 12.9, 16.6
    q = lambda *p: [(a, C + o) for a, o in p]
    for e, l in ((((a0, o0), (a0, o1)), ((i0, j0), (i0, j1))), (((a1, o0), (a1, o1)), ((i1, j0), (i1, j1))),
                 (((a0, o0), (a1, o0)), ((i0, j0), (i1, j0))), (((a0, o1), (a1, o1)), ((i0, j1), (i1, j1)))):
        P.append(s.slope(q(*e), q(*l), lo, hi))
    box(i0, i1, j0, j1, 13.5, 15.2)
    box(-13.4, .6, -6.6, 6.6, 15.2, 16.2)

    o = [s.ring([(W, C - N), (E, C - N), (E, C + N), (W, C + N), (W, C + 9), (F, C + 9), (F, C - 9), (W, C - 9)])]
    return {'o': o, 'p': P, 'v': 75,
            'g': ['..#######..', '...#####...', '###########', '###.....###', '#.#.###.#.#', '#.##...##.#',
                  '#.#.#.#.#.#', '#.#.#.#.#.#', '###.#.#.###']}
