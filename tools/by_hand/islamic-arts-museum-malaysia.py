"""Islamic Arts Museum Malaysia, Kuala Lumpur (opened 1998).

Plain white blocks on a hillside, three of them carrying the museum's four turquoise tiled domes on drums, and at the
north corner a tall portal framed in blue tilework, open below and glazed above. The museum's fifth dome hangs inside.

Measured: the plan, from OpenStreetMap (way 659878360 and its parts), with the domes' places and width (12.6 m).
Estimated: heights, from the doors and storeys in the photographs and from how far each roof leans in Esri's aerial view:
portal and north block about 14 m, west block 17 m, east block 19 m, each dome 9 m above its roof. The ground slopes;
it is drawn level.
Seen: the portal from the front and both sides, the north-east side of the east block, one dome close to, the garden side
from the south-east, a court, an aerial view. The west side is seen only from above.

e and n are metres east and north of the pin (3.1414525, 101.6898711).
"""


def draw(h):
    w = h.site(90, 3.1414525, 101.6898711)      # along = east, out = south
    part = h.part
    p = []

    def en(pts):
        return w.ring([(e, -n) for e, n in pts])

    # The frame of the blocks: a runs north-east, b runs south-east from the corner given.
    def quad(e, n, a0, a1, b0, b1):
        u, v = (.606, .796), (.796, -.606)
        return en([(e + a * u[0] + b * v[0], n + a * u[1] + b * v[1]) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))])

    north = [(-1.1, 21), (-12.9, 29.8), (-22.2, 17.4), (-25.4, 19.8), (-29.1, 14.9), (-34.6, 19), (-21.3, 36.6), (-35.5, 47.4), (-32, 52.2),
             (-36, 55.2), (-27.1, 67.5), (-22.8, 64.3), (-19, 69.4), (0.5, 55.1), (15.9, 40), (11.4, 33.5), (7.1, 27.8), (5.1, 29.3)]
    east = [(15.5, 30.4), (52.7, -1.6), (32.6, -28.2), (22.1, -20.2), (18.3, -25.3), (-5.8, -7), (-20.6, -26.6), (-31.1, -18.6), (-1.1, 21),
            (5.1, 29.3), (7.1, 27.8), (11.4, 33.5)]
    west = [(-25.4, 19.8), (-29.1, 14.9), (-33.6, 18.2), (-37.7, 12.8), (-34, 9.9), (-44.8, -4.4), (-79.1, -50), (-53.2, -69.5), (-20.6, -26.6),
            (-31.1, -18.6), (-10.5, 8.6), (-22.2, 17.4)]
    low = [(-34.3, 46.5), (-44.8, 32.8), (-34.7, 25.2), (-52.7, 1.6), (-44.8, -4.4), (-34, 9.9), (-37.7, 12.8), (-33.6, 18.2), (-34.6, 19), (-21.3, 36.6)]
    for ring, z in ((north, 14), (east, 18.4), (west, 16.4)):
        p.append(part(en(ring), 0, z))
    # The low terrace on the west side, round its court.
    p.append(part(en(low), 0, 5))
    # The middle court between the blocks, floored low.
    p.append(part(en([(-12.9, 29.8), (-22.2, 17.4), (-10.5, 8.6), (-1.1, 21)]), 0, 4))
    # Parapets along the high blocks, set in as the photographs show.
    c = (-31.1, -18.6)
    p.append(part(quad(*c, 1, 48.5, 1, 12), 18.4, 19.2))
    p.append(part(quad(*c, 32.5, 63, 12, 55), 18.4, 19.2))
    p.append(part(quad(-79.1, -50, 16, 88, 2, 19), 16.4, 17.2))
    # Plant on the south end of the west block.
    p.append(part(quad(-79.1, -50, 3, 15, 12, 30), 16.4, 19))
    # The glazed box that stands out of the east block toward the portal, and the garden wall before it.
    p.append(part(quad(15.5, 30.4, -2, 1.6, 2, 12), 11, 18.4))
    p.append(part(quad(15.5, 30.4, 6, 7, 4, 46), 0, 5.5))

    # The portal: two tiled piers and a lintel, columns, the glazed hall above the open porch.
    P = (.5, 55.1)
    a0, a1 = -.5, 8.2
    b0, b1 = -.3, 21.4
    p.append(part(quad(*P, a0, a1 + 3, b0, b1), 0, 1.2))
    p.append(part(quad(*P, a0, a1 - .8, b0 + .6, b1 - .6), 6.4, 12.4))
    for b in (b0, b1 - 2.4):
        p.append(part(quad(*P, a1 - 1.8, a1, b, b + 2.4), 1.2, 14))
    p.append(part(quad(*P, a0, a1, b0, b1), 12.4, 14.4))
    for i in (1, 2):
        b = b0 + (b1 - b0) * i / 3
        p.append(part(quad(*P, a1 - 1.4, a1 - .4, b - .5, b + .5), 1.2, 6.4))

    # The domes, each on a white base and a tiled drum.
    for e, n, z in ((-18.7, 51.8, 14), (-28.9, -.5, 17.2), (11.4, 6, 19.2), (30.7, -8.6, 19.2)):
        c = (e, -n)
        p.append(part(w.circle(*c, 6.5, 32), z, z + 1.2))
        p.append(part(w.circle(*c, 6.1, 32), z + 1.2, z + 3.4))
        p.append([[w.circle(*c, 6.3, 32)], z + 3.4, z + 8.6, 5.2, 'dome', None, 0])
        p.append(part(w.circle(*c, .25, 8), z + 8.4, z + 10.4))

    outline = [en([(-53.2, -69.5), (-20.6, -26.6), (-5.8, -7), (18.3, -25.3), (22.1, -20.2), (32.6, -28.2), (52.7, -1.6), (13.6, 28), (15.5, 30.4),
                   (11.4, 33.5), (20.2, 45.4), (3.6, 59.2), (.5, 55.1), (-19, 69.4), (-22.8, 64.3), (-27.1, 67.5), (-36, 55.2), (-32, 52.2),
                   (-35.5, 47.4), (-44.8, 32.8), (-34.7, 25.2), (-52.7, 1.6), (-44.8, -4.4), (-79.1, -50)])]
    # A tiled dome above the portal.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#######..',
            '...........',
            '###########',
            '#.........#',
            '#.##.##.#.#',
            '###########',
            '#..#...#..#',
            '#..#...#..#']
    return {'o': outline, 'p': p, 'v': 225, 'g': mark}
