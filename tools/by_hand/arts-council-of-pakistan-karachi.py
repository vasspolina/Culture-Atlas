"""Arts Council of Pakistan, Karachi: the auditorium, the academic block with its brick screens, the tower and the
open-air theatre, on one site at M. R. Kayani Road. (The brick screens are of 2023, by Talha Muftee and Shaikh Abdul
Basit; the open-air theatre came with the renovation reported in 2019.)

From the council's own aerial view from the south (acpkhi.com), the architects' photographs and elevation of the block
(cibse.org, discourse.mcneel.com), a view from the lawn (tribune.com.pk) and the Esri aerial. The outlines are
OpenStreetMap's, corrected on the aerial. The block's height, 16 m, comes from the elevation's proportions over its
mapped length; the others are read against it in the aerial view, where the tower's roof lies on the horizon: tower
31.5 m, its stair 38 m, its fin 42 m, auditorium 10.6 m with a stage house of 14 m. The open-air theatre's 5 m is a guess.
The city's own auditorium to the west is not the council's and is left out.
Positions are metres east and north of 24.8528, 67.0205.
"""
import math


def draw(h):
    s = h.site(90, 24.8528, 67.0205)
    ring = lambda pts: s.ring([(e, -n) for e, n in pts])
    p = []

    def add(pts, base, top):
        p.append(h.part(ring(pts), base, top))

    # The auditorium: a low hall, its front wall a little higher, a stage house behind, a lower side wing to the west.
    hall = [(-1, -42), (19, -26), (3, -5.5), (-6.5, -2), (-22, -15)]
    add(hall, 0, 9.7)
    add([(-1, -42), (19, -26), (16.6, -23.3), (-3.3, -39.4)], 9.7, 10.6)
    add([(-21.8, -15.3), (-6.1, -2), (-0.5, -8.7), (-15.5, -21.7)], 9.7, 14.0)
    add([(-26, -14), (-22, -15), (-13.5, -26.5), (-17, -26)], 0, 7.0)
    add([(4, -4), (6, -4), (19, -19), (15, -22)], 0, 4.5)
    # Its porch: a broad frame standing in front of the doors.
    front = lambda a, o: (-1 + 0.781 * a + 0.625 * o, -42 + 0.625 * a - 0.781 * o)
    box = lambda a0, a1, o0, o1: [front(a0, o0), front(a1, o0), front(a1, o1), front(a0, o1)]
    add(box(6.0, 8.6, 0, 2.6), 0, 9.0)
    add(box(21.0, 23.6, 0, 2.6), 0, 9.0)
    add(box(8.6, 21.0, 0, 2.6), 6.2, 9.0)
    # The academic block: three floors of brick screens lifted on columns over an open ground floor.
    block = [(0, 14), (47, 29), (49, 23), (40, 21), (43, 13), (4, 1)]
    add(block, 3.6, 16.0)
    d, w = (0.9535, 0.3013), (-0.3013, 0.9535)
    at = lambda a, o: (4 + a * d[0] + o * w[0], 1 + a * d[1] + o * w[1])
    for i in range(7):
        a = 0.6 + 6.3 * i
        for o in (0.4, 12.6):
            add([at(a, o), at(a + 0.8, o), at(a + 0.8, o + 0.8), at(a, o + 0.8)], 0, 3.6)
    add([at(9, 4), at(13, 4), at(13, 9), at(9, 9)], 0, 3.6)
    add([at(9, 6), at(13, 6), at(13, 10), at(9, 10)], 16.0, 19.0)
    # The tower: a windowless hall over the corner, the glazed stair higher at its west end, the fin highest, before it.
    add([(39.2, 11.2), (45.7, 13.9), (44.4, 20.9), (55.5, 24.5), (65.6, 6.4), (45.2, -11.5), (36.5, -0.3)], 0, 31.5)
    add([(30.7, 8.8), (38.0, 10.5), (41.3, 2.8), (35.8, -0.5), (32.0, 3.0)], 0, 38.0)
    add([(34.2, -0.1), (39.0, 1.9), (40.5, -2.1), (36.3, -4.3)], 0, 42.0)
    # The hall's street side, ribbed below a blank band.
    for i in range(6):
        t = (i + 0.7) / 6.4
        e, n = 45.2 + 20.4 * t, -11.5 + 17.9 * t
        add([(e - 0.4, n - 0.35), (e + 0.5, n - 1.1), (e + 1.1, n - 0.6), (e + 0.4, n + 0.35)], 4.0, 23.0)
    # The open-air theatre: a fan of steps rising from the stage towards the southeast.
    cx, cy = -33.0, 38.0
    fan = lambda r0, r1: [(cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t)))
                          for r, ts in ((r1, range(-84, 6, 8)), (r0, range(4, -92, -8))) for t in ts]
    for i in range(6):
        add(fan(19 + 3 * i, 22 + 3 * i), 0, 0.9 + 0.8 * i)
    add([(-42, 38.5), (-37.5, 48.5), (-11, 45), (-16, 37.5), (-20, 30), (-33, 19.5), (-37, 20)], 0, 0.8)
    add([(-37.5, 48.5), (-11, 45), (-11.5, 41), (-38.5, 44.5)], 0, 3.5)
    o = [ring(hall + [(-26, -14), (-17, -26)]), ring(block),
         ring([(30.7, 8.8), (39.2, 11.2), (45.7, 13.9), (44.4, 20.9), (55.5, 24.5), (65.6, 6.4), (45.2, -11.5), (36.3, -4.3), (34.2, -0.1)]),
         ring(fan(19, 37))]
    # From the south: the low auditorium with its porch, the screened block, the tower with its fin.
    mark = ['.......#...',
            '......##...',
            '......##.##',
            '......##.##',
            '......##.##',
            '..######.##',
            '..#.#.##.##',
            '..######.##',
            '####..##.##',
            '#..#..##.##',
            '#..#..##.##']
    return {'o': o, 'p': p, 'v': 0, 'g': mark}
