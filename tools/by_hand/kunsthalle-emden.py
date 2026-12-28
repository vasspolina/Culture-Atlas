"""Kunsthalle Emden, Hinter dem Rahmen 13: brick galleries set in rows under tiled saw-tooth roofs, each high to the north and falling to the
south; a glass entrance hall between two brick wings on the canal; and across the forecourt the Malschule, the museum's painting school, whose two
opposed slopes end in a tower above a lean-to with the cafe.

Measured: heights above the forecourt, Lower Saxony's open 1 m surface model, read every half metre (saw-tooth ridges 10 to 13.2 m, lowest
eaves 6.7, glass hall 9.6, Malschule 16.8 falling to 10.5, its tower 17.2); plan, the state's 2026 aerial (20 cm) and LoD2 model together, since
OpenStreetMap ways 102659517 and the Malschule outline are up to about 1.5 m off in places.
Estimated: the north end of the east wing, which stands under trees; the small flat roofs between the rows, levelled; the depth of the door canopy.
Left out: the terrace steps, which go down from the forecourt to the water, the footbridge, awnings, windows and vents.

`along` runs east, `out` runs south to the canal. The Malschule has its own frame, `along` 30.8 degrees from north.
"""


def draw(h):
    s = h.site(90, 53.3699, 7.20317)
    m = h.site(30.8, 53.36972, 7.203863)
    P = []

    def box(a0, a1, o0, o1, *z, f=s):
        P.append(h.part(f.box(a0, a1, o0, o1), *z))

    def slope(ring, low, high, falls, f=s, base=0):
        if len(ring) == 4 and not isinstance(ring[0], tuple):
            a0, a1, o0, o1 = ring
            ring = [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
        q = h.part(f.ring(ring), base, high, high - low, 'skillion')
        q[5] = falls % 360
        P.append(q)

    S, N, E, W = 180, 0, 90, 270
    # Saw-tooth rows from north to south: high edge, low edge.
    for a0, a1, o0, o1, hi, lo in (
            (-13.8, -3.4, -30.2, -24.4, 11.7, 8.2), (-12.2, 12, -24.4, -16.8, 12.9, 8.2), (12, 15.8, -20.8, -16.8, 10.3, 8.4),
            (-10.6, 19.7, -16.8, -12.2, 10.9, 8.1), (3.6, 19.7, -12.2, -5.9, 10.9, 7.1), (4.5, 18.1, -2.6, 6.2, 13.4, 8),
            (8, 18.1, 6.3, 13.4, 11.7, 6.7), (1.5, 8, 7.2, 11.3, 10.4, 8.2), (1.5, 8, 11.3, 16.3, 11, 8.4), (0, 18.1, 16.3, 20.2, 10.3, 8.2),
            (-.4, 27.4, 20.2, 27.1, 12.6, 8.1), (0, 24.1, 27.1, 32, 10.1, 7.5), (-14.4, 10.2, 33.6, 39.2, 12.1, 9.1)):
        slope((a0, a1, o0, o1), lo, hi, S)
    slope((12, 15.8, -26.6, -20.8), 6.6, 10.3, N)
    # West wing, turned the other way, and the flat roofs between.
    slope((-18, -11.3, 19.3, 33.6), 7, 11.9, W)
    slope((-15.4, -11.3, 15, 19.3), 7.5, 10, W)
    slope((-11.3, -8.8, 15, 33.6), 7.6, 9.2, E)
    box(-8.8, 0, 20, 31.8, 0, 6.4)
    box(-8.8, 0, 31.8, 33.6, 0, 8.8)
    box(-10.6, 3.6, -12.2, -10.7, 0, 7.8)
    box(-1.6, 3.6, -10.7, -7.6, 0, 5.9)
    box(-2.2, -.2, -7.6, .3, 0, 7.1)
    box(-2.2, -.2, .3, 9.2, 0, 6.6)
    box(-.2, 1.7, -7.6, 9.2, 0, 7.8)
    box(1.7, 20.4, -5.9, 20.2, 0, 6.4)
    slope((-1.4, 1.5, 10.6, 16.3), 4, 8.3, N)
    # East wing: two slopes meeting in a valley, the outer one rising to the forecourt.
    slope((20.4, 25, -2.3, 20.2), 7.2, 9.9, E)
    slope((25, 33.9, 1.6, 15), 7.2, 12.8, W)
    # Glass hall of the entrance, its roof rising to the canal, and the door canopy.
    slope((10.2, 23.7, 32, 35.9), 7.6, 9.6, N)
    box(14.3, 19.3, 35.9, 37.1, 0, 3.5)
    # Malschule: the long block, the tower against it, the lean-to and cafe.
    slope([(-3.2, -4.5), (9.9, -4.5), (9.7, 8.2), (.4, 8.2), (.4, 6.2), (-3.2, 6.2)], 10.4, 16.9, 30.8 + 90, m)
    slope((-8.4, -2.1, -1.2, 5.6), 13.2, 17.2, 30.8 + 270, m)
    slope((-18.2, -3.2, -4.5, 1.4), 2.7, 5.8, 30.8 + 270, m)
    box(-12.6, -8.4, 1.4, 3.8, 0, 3.8, f=m)
    o = s.ring([(-13.8, -30.2), (-3.4, -30.2), (-3.4, -24.4), (12, -24.4), (12, -26.6), (15.8, -26.6), (15.8, -16.8), (19.7, -16.8), (19.7, -2.3), (25, -2.3),
                (25, 1.6), (33.9, 1.6), (33.9, 15), (25, 15), (25, 20.2), (27.4, 20.2), (27.4, 27.1), (24.1, 27.1), (24.1, 32), (23.7, 35.9), (19.3, 35.9),
                (19.3, 37.1), (14.3, 37.1), (14.3, 35.9), (10.2, 35.9), (10.2, 39.2), (-14.4, 39.2), (-14.4, 33.6), (-18, 33.6), (-18, 19.3), (-15.4, 19.3),
                (-15.4, 15), (-8.8, 15), (-8.8, 20), (-.4, 20), (-1.4, 10.6), (-2.2, 9.2), (-2.2, -7.6), (-1.6, -10.7), (-10.6, -10.7), (-10.6, -16.8),
                (-12.2, -16.8), (-12.2, -24.4), (-13.8, -24.4)])
    o2 = m.ring([(-18.2, -4.5), (9.9, -4.5), (9.7, 8.2), (.4, 8.2), (.4, 6.2), (-3.2, 6.2), (-3.2, 5.6), (-8.4, 5.6), (-8.4, 3.8), (-12.6, 3.8), (-12.6, 1.4),
                 (-18.2, 1.4)])
    return {'o': [o, o2], 'p': P,
            'v': 335,       # from the park across the canal, at the glass hall, with the tower to the right
            'g': ['.........#.',
                  '........##.',
                  '.......####',
                  '###....####',
                  '#########.#',
                  '#..#.#.####',
                  '####.#.####',
                  '#..#.#.##.#',
                  '###########']}
