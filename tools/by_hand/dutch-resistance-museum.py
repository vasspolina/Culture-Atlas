"""Dutch Resistance Museum (Verzetsmuseum), Plantage Kerklaan 61, Amsterdam: the Plancius building of 1876, a tall
gabled hall whose yellow pedimented front stands on the street between two narrower brick strips, with lower halls behind.

Sources: the national building register (building 0363100012170669: outline, year), 3DBAG (roof planes measured from the
air, 2023), the AHN lidar surface and the national aerial (PDOK); street photographs of the front (Panoramax, June 2025).
Measured: the plan and every roof: the great hall's ridge at 20.4 m and eaves at 16 m, the flat strips beside it at 13.8,
11 and 10.3 m, the hall behind it with its ridge at 9.7 m, the saw-tooth halls at 3.5 to 5.3 m and the garden hall at 5 to
6.4 m. Estimated: the depth of the cornices on the front, and the flat roof under the trees at the garden (5.2 m).
Left out: the separate house on the next street that the register counts with this building.
`along` runs from the back toward the street, Plantage Kerklaan (bearing 119); `out` runs to the right of it, south-west.
"""


def draw(h):
    s = h.site(119, 52.367861111, 4.912666666)
    part = h.part
    p = []

    def slope(a0, a1, o0, o1, low, high, falls, base=0):
        q = part(s.box(a0, a1, o0, o1), base, high, round(high - low, 2), 'skillion')
        q[5] = falls
        p.append(q)
    N, S, W, E = 29, 209, 299, 119              # toward -out, +out, -along, +along

    # The great hall: its gable is the street front
    p.append(part(s.box(-18.6, 12.8, -9.6, 6.2), 0, 16.0))
    slope(-18.6, 12.8, -9.6, -1.8, 16.0, 20.4, N, 16.0)
    slope(-18.6, 12.8, -1.8, 6.2, 16.0, 20.4, S, 16.0)
    p.append(part(s.box(12.8, 13.2, -9.7, 6.3), 5.2, 5.6))       # the two cornices across the front
    p.append(part(s.box(12.8, 13.2, -9.7, 6.3), 12.0, 12.4))
    # the brick strips either side
    p.append(part(s.box(3.3, 12.6, -12.2, -9.6), 0, 13.8))
    p.append(part(s.box(-3.3, 3.3, -12.2, -9.6), 0, 9.5))
    p.append(part(s.box(-17.3, -6.9, -12.4, -9.6), 0, 11.0))
    p.append(part(s.box(-6.9, -3.3, -12.3, -9.6), 0, 5.7))
    p.append(part(s.box(1.2, 12.6, 6.2, 8.9), 0, 13.7))
    p.append(part(s.box(-11.6, 1.2, 6.2, 8.9), 0, 10.4))
    # The hall behind it
    slope(-35.0, -18.6, -14.6, -3.2, 3.8, 9.7, N)
    slope(-35.0, -18.6, -3.2, 5.5, 5.3, 9.7, S)
    # The saw-tooth halls at the back: ridges along
    for o0, r, o1, lo0, hi, lo1 in ((-14.8, -9.8, -6.5, 3.5, 5.2, 3.9), (-6.5, -4.6, -2.0, 3.9, 5.3, 4.1),
                                    (-2.0, 0.3, 3.5, 4.1, 5.2, 3.9), (3.5, 5.4, 8.7, 3.9, 5.3, 3.6)):
        slope(-49.9, -35.0, o0, r, lo0, hi, N)
        slope(-49.9, -35.0, r, o1, lo1, hi, S)
    # The garden hall: three small ridges running back from the street line
    for a0, r, a1 in ((-43.3, -39.9, -38.4), (-38.4, -36.5, -34.7), (-34.7, -32.5, -31.0)):
        slope(a0, r, 8.7, 20.7, 5.0, 6.4, W)
        slope(r, a1, 8.7, 20.7, 5.0, 6.4, E)
    p.append(part(s.box(-35.0, -18.2, 5.5, 8.9), 0, 5.3))
    p.append(part(s.box(-31.0, -21.7, 8.9, 21.4), 0, 5.2))
    o = [(12.8, -12.2), (-17.3, -12.4), (-17.3, -14.6), (-49.9, -14.8), (-49.9, 8.7), (-43.3, 8.7), (-43.3, 20.7),
         (-31.0, 20.7), (-31.0, 21.4), (-21.7, 21.4), (-21.7, 8.9), (12.8, 8.9)]
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#..#.#.#..#',
            '#..#.#.#..#']
    return {'o': [s.ring(o)], 'p': p, 'v': 275, 'g': mark}
