"""Aberdeen Art Gallery, Schoolhill, with the War Memorial Court and Cowdray Hall at its west corner, and the copper-clad
floor Hoskins Architects built on its roof (reopened 2019).

The plan is OpenStreetMap's outline. No heights are published and Scotland's open lidar does not reach here, so heights are
scaled against that outline from Hoskins' photograph square to the Schoolhill front (48 m of front; parapet 11.6 m, roof
box 18.7 m), and the dome's from views along the corner and from the roof terrace (about 18.5 m). The box's bent walls and
their depth back from the parapet follow the same photograph and the architects' model, which is an earlier design; its
north side, the rear roofs and the dome's exact place are estimates.
`along` runs up the Schoolhill front to the east (bearing 71.5), `out` towards Schoolhill.
"""
import math


def draw(h):
    s = h.site(71.5, 57.148191, -2.102713)
    b, part, ring = s.box, h.part, s.ring
    # The hollow corner: the circle the mapped curve fits, its middle out in the street.
    ca, co, r = -30.9, 28.7, 12.2
    def curve(radius, d0, d1, n):
        return [(ca + radius * math.cos(math.radians(d0 + (d1 - d0) * i / n)), co + radius * math.sin(math.radians(d0 + (d1 - d0) * i / n))) for i in range(n + 1)]
    wall = curve(r + 1.9, -6, -94, 12)
    p = [
        # The gallery: walls to the parapet, the roof terrace a metre lower.
        part(b(-14.0, 33.4, -6.7, 32.9), 0, 10.5),
        part(b(-9.0, 33.4, 32.1, 32.9), 10.5, 11.6),
        part(b(32.6, 33.4, -6.7, 32.9), 10.5, 11.6),
        # The memorial court behind the hollow corner.
        part(ring(wall + [(-31.0, 4.0), (-9.0, 4.0), (-9.0, 28.0)]), 0, 10.6),
        # The two corner pavilions.
        part(ring([(-14.6, 32.9), (-19.9, 29.6), (-18.5, 27.6), (-14.5, 25.0), (-9.0, 25.0), (-9.0, 32.9)]), 0, 11.9),
        part(ring([(-38.2, 13.9), (-33.2, 18.1), (-31.6, 16.4), (-30.4, 9.0), (-38.2, 9.0)]), 0, 11.9),
        # The podium, and the curved entablature its columns carry.
        part(ring(curve(r - 1.2, -6, -94, 12) + curve(r + 2.0, -94, -6, 12)), 0, 2.6),
        part(ring(curve(r, -6, -94, 12) + curve(r + 2.0, -94, -6, 12)), 8.4, 11.2),
        # Cowdray Hall along Blackfriars Street, and the low ranges behind.
        part(b(-38.2, -23.0, -16.1, 9.0), 0, 10.6),
        part(b(-37.2, -24.0, -15.4, 6.0), 10.6, 13.8, 3.2, 'hipped'),
        part(b(-38.1, -21.7, -19.3, -16.1), 0, 9.4),
        part(b(-38.1, -26.1, -24.5, -19.3), 0, 9.4),
        part(b(-21.7, -5.3, -25.1, -6.7), 0, 9.4),
        part(b(-23.0, -5.3, -16.1, 4.4), 0, 9.8),
        # The dome on its stepped drum.
        part(s.circle(-16.9, 11.6, 8.6, 36), 10.0, 12.2),
        part(s.circle(-16.9, 11.6, 8.0, 36), 12.2, 13.4),
        part(s.circle(-16.9, 11.6, 7.4, 36), 13.4, 14.4),
        part(s.circle(-16.9, 11.6, 7.0, 36), 14.4, 18.0, 3.6, 'dome'),
        part(s.circle(-16.9, 11.6, 1.8, 24), 17.0, 18.5),
        # The copper floor on the roof, its walls bent inwards behind the terrace, and its rooflights.
        part(ring([(33.4, 32.7), (23.0, 23.0), (-6.4, 27.4), (-3.4, 12.0), (-5.3, -6.6), (33.4, -6.6)]), 10.5, 18.7),
        part(ring([(33.4, 32.9), (31.2, 30.8), (-6.6, 30.8), (-6.6, 32.9)]), 11.0, 12.1),
        # The door bay on Schoolhill with its pediment.
        part(b(10.0, 19.0, 32.9, 33.7), 0, 9.2),
        part(b(9.6, 19.4, 32.9, 34.0), 9.2, 9.8),
        part(b(11.2, 17.8, 32.9, 33.9), 9.8, 10.5),
        part(b(13.0, 16.0, 32.9, 33.9), 10.5, 11.2),
    ]
    for i in range(6):
        t = math.radians(-14.0 - i * 14.6)
        p.append(part(s.circle(ca + (r + 0.6) * math.cos(t), co + (r + 0.6) * math.sin(t), 0.5, 10), 2.6, 8.4))
    for i in range(6):
        p.append(part(b(5.0 + i * 3.4, 7.2 + i * 3.4, 3.0, 17.0), 18.7, 19.2))
    outline = ring([(33.4, 32.9), (-14.6, 32.9), (-19.9, 29.6), (-18.5, 28.0), (-18.9, 26.5), (-19.9, 23.3), (-22.3, 20.0), (-25.6, 17.7),
                    (-29.5, 16.6), (-31.8, 16.5), (-33.2, 18.1), (-38.2, 13.9), (-38.1, -24.5), (-26.1, -24.4), (-26.0, -19.3), (-21.7, -19.3),
                    (-21.7, -25.2), (-5.2, -25.1), (-5.4, -6.8), (33.5, -6.7)])
    # The hollow corner: the dome over the curved colonnade between its two pavilions, the copper box to the right.
    mark = ['....###....',
            '...#####..#',
            '..#######.#',
            '###.....###',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    return {'o': [outline], 'p': p, 'v': 5, 'g': mark}
