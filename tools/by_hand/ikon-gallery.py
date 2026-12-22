"""Ikon Gallery, 1 Oozells Square, Brindleyplace, Birmingham: the former Oozells Street Board School (John Henry
Chamberlain of Martin & Chamberlain, 1877; Grade II; converted for Ikon by Levitt Bernstein, 1997-98).

Sources: OpenStreetMap way 22821402 (name Ikon Gallery, start_date 1877, architect Martin & Chamberlain), whose
footprint is kept as the outline; Wikimedia Commons "Oozells Street Board School Ikon.jpg" (the front on Oozells
Square) and "Ikon Gallery from Library of Birmingham.jpg" (the back from the north-east, with the zinc-clad stair
tower). The front, on the south-west end, shows a round stair turret with a conical cap at the west corner, the
tall tower with its gabled spire behind it, two big gables over three storeys of school-room windows and a smaller
gable to the right; the back shows two gables again, so the hall range is drawn as two parallel ridges. No heights
are published: eaves 13.5 m, gable apexes 19 m, the tower's walls 22 m and its spire to 29 m, the turret 11.5 m
with a cone to 15 m, are estimates scaled from the front photograph against three storeys. The 1990s stair tower
is drawn as a flat box at about ridge height, also estimated.

`along` runs north-east (38.5 deg) from the front on Oozells Square (along = 0) to the back (32.7); `out` runs
south-east, from the north-west side (out = -21.5) to the south-east side (0). Frame origin: the footprint's south
corner.
"""


def draw(h):
    s = h.site(38.5, 52.4775382, -1.912395)
    part = h.part
    p = []
    # The hall range: two parallel gabled ridges running front to back, a gable on each end.
    p.append(part(s.box(1.3, 32.7, -21.5, -14.1), 0, 19.0, 5.5, 'gabled'))
    p.append(part(s.box(1.3, 32.7, -14.1, -6.7), 0, 19.0, 5.5, 'gabled'))
    # The south-east range: the smaller front gable, stepping forward 1.3 m, and the range behind it.
    p.append(part(s.box(0.0, 8.1, -6.7, 0.0), 0, 17.0, 4.5, 'gabled'))
    p.append(part(s.box(8.1, 17.3, -6.7, -3.7), 0, 13.0))
    # The 1990s zinc-clad stair tower on the south-east side.
    p.append(part(s.box(17.3, 23.1, -6.7, -0.1), 0, 18.5))
    p.append(part(s.box(23.1, 32.7, -6.7, -6.0), 0, 13.0))
    # The tower behind the turret: brick shaft, then the steep spire with its gablets.
    p.append(part(s.box(2.0, 7.8, -21.5, -15.9), 0, 22.0))
    p.append(part(s.box(2.4, 7.4, -21.1, -16.3), 22.0, 29.0, 7.0, 'pyramidal'))
    # The round stair turret at the west corner, with its conical cap.
    p.append(part(s.circle(0.4, -19.6, 2.4, 20), 0, 15.0, 3.5, 'cone'))
    # The chimney breast on the north-west side.
    p.append(part(s.box(18.1, 21.3, -24.2, -21.5), 0, 21.0))

    o = [s.at(a, b) for a, b in [
        (-0.8, -22.0), (18.2, -21.5), (18.1, -24.2), (21.3, -24.2), (21.3, -21.5), (32.6, -21.6), (32.8, -6.7),
        (23.0, -6.6), (23.1, -0.1), (17.3, -0.1), (17.3, -3.8), (8.1, -3.7), (8.1, -0.1), (0.0, 0.0), (-0.1, -5.8),
        (1.3, -5.7), (1.1, -18.7), (-1.1, -18.8), (-1.8, -19.6), (-2.0, -20.5), (-1.7, -21.3)]]
    mark = [
        '.#.........',
        '.#.........',
        '###........',
        '###........',
        '###...#..#.',
        '###..###.##',
        '###.#######',
        '###########',
        '###########',
        '###########',
        '###########',
    ]
    return {'o': [o + [o[0]]], 'p': p, 'v': 38, 'g': mark}
