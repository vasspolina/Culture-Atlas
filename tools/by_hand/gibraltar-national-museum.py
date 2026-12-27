"""Gibraltar National Museum, 18-20 Bomb House Lane, Gibraltar: two former officers' houses made one, over the Moorish baths.

A long white two-storey front that bends where the two houses meet, with a rusticated stone doorway beside the bend, dark
shutters, low tiled roofs and chimneys; behind it a warren of small ranges round little courts as far as Line Wall Road.
The Ministry for Heritage names the houses as Ordnance House and Hereford House; the museum opened in 1930.
Sources: OpenStreetMap's outline; Esri's aerial view, from which the ranges, courts and ridges are placed; photographs of
the lane front (the museum's own site, visit-andalucia.com, Wikimedia Commons).
Measured: the outline and the plan of the roofs (to about 1 m). Estimated: the eaves, 7.6 m, scaled in the photographs
from the length of the front; the ridges about 1.8 m higher; the lower roofs at the back and the west side on Line Wall
Road, of which no photograph was seen. The baths in the basement are not drawn.
Corners are given in metres east and north of the pin; `f` is the entrance front, along it from the bend northward.
"""


def draw(h):
    import math
    e = h.site(90)
    part = h.part

    def r(*pts):
        return e.ring([(x, -y) for x, y in pts])
    wall = 7.6
    p = []
    # The house with the entrance, north of the bend: hipped roof.
    p.append(part(r((5.0, 11.9), (13.7, 14.5), (16.8, 4.1), (8.3, 1.5)), 0, 9.5, 1.9, 'hipped'))
    p[-1][5] = 73                                                          # its ridge runs with the front
    # The house south of the bend, its ridge along the lane, and the range on the garden.
    p.append(part(r((3.9, -1.0), (8.3, 1.5), (16.8, 4.1), (15.9, -9.3), (4.2, -9.6)), 0, wall))
    p.append([[r((5.2, 0.4), (16.8, 3.9), (15.9, -9.3), (4.4, -9.6))], wall, 9.5, 1.9, 'gabled', 90, 0])      # falls east and west
    p.append(part(r((15.9, -9.3), (15.3, -16.4), (2.8, -19.4), (1.3, -11.8)), 0, 9.3, 1.7, 'gabled'))
    p.append(part(r((1.4, -12.0), (2.4, -17.7), (-7.8, -19.7), (-8.0, -13.3)), 0, 8.8, 1.4, 'gabled'))
    # The narrow range between the two houses' courts, and the wall that closes them on the north.
    p.append(part(r((0.6, 8.6), (3.9, 9.6), (6.8, -0.6), (3.6, -1.8)), 0, 8.0, 0.8, 'gabled'))
    p.append(part(r((-0.6, 10.3), (5.0, 11.9), (5.7, 9.6), (0.0, 8.0)), 0, 7.0))
    # The house on Line Wall Road: three ranges round a small court.
    p.append(part(r((-18.9, 4.9), (-0.6, 10.3), (1.0, 4.6), (-17.3, -0.8)), 0, 9.2, 1.7, 'gabled'))
    p.append(part(r((-3.8, 3.2), (0.9, 4.6), (2.9, -3.6), (-1.6, -5.0)), 0, 9.1, 1.6, 'gabled'))
    p.append(part(r((-18.3, -0.9), (-14.4, -9.0), (-10.4, -8.0), (-13.2, 0.4)), 0, 8.9, 1.5, 'gabled'))
    p.append(part(r((-8.0, 1.9), (-3.8, 3.2), (-1.7, -5.0), (-5.8, -5.6)), 0, 5.6))
    p.append(part(r((-14.4, -9.0), (-12.2, -8.6), (-11.4, -13.2), (-7.6, -12.6), (-7.4, -9.0), (-10.4, -8.0)), 0, 6.0))
    p.append(part(r((-8.0, -5.8), (-4.0, -5.4), (-1.7, -11.6), (-6.6, -13.0)), 0, 8.6, 1.4, 'gabled'))
    p.append(part(r((-3.4, -6.6), (3.9, -4.8), (4.1, -9.6), (-1.7, -11.0)), 0, 4.0))
    # The low annexe toward the garden.
    p.append(part(r((-11.4, -13.2), (-7.8, -13.0), (-7.6, -19.7), (-10.0, -20.2)), 0, 4.0))
    # The entrance front: stone portal beside the bend, the second doorway, the plinth and the planted bed.
    k = 111320
    f = h.site(343.4, h.pin[0] + 4.1 / k, h.pin[1] + 16.8 / (k * math.cos(math.radians(h.pin[0]))))
    p.append(part(f.box(0.2, 3.1, 0, 0.35), 0, 4.4))
    p.append(part(f.box(0.0, 3.3, 0, 0.55), 4.4, 4.8))
    p.append(part(f.box(8.0, 9.7, 0, 0.25), 0, 3.6))
    p.append(part(f.box(3.4, 7.6, 0, 1.3), 0, 0.6))
    # Chimneys.
    for x, y, t, w in ((14.6, -5.4, 11.6, 0.6), (11.4, 2.4, 10.4, 0.5), (3.0, -14.4, 10.2, 0.5), (-1.6, -17.0, 9.6, 0.4), (-6.9, -9.0, 9.7, 0.4)):
        p.append(part(e.box(x - w, x + w, -y - w, -y + w), 7.0, t))
    o = r((15.3, -16.4), (16.8, 4.1), (13.7, 14.5), (-18.9, 4.9), (-18.3, -0.3), (-14.4, -9.0), (-12.2, -8.6), (-11.1, -14.6),
          (-10.0, -20.2), (1.7, -17.6), (2.8, -19.5), (14.3, -16.6))
    mark = ['..#........',
            '..#....#...',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '#....###..#',
            '#.#.##.####',
            '#.#.##.##.#',
            '###########']
    return {'o': [o], 'p': p, 'v': 253, 'g': mark}
