"""Museo de Arte del Estado de Veracruz, Oriente 4, Orizaba: a two-storey arcaded court beside the church of La Concordia,
entered by a tall stucco portal that faces west.

The outline is OpenStreetMap's (its relation of that name) with the portal block added at the south-west corner, which that outline leaves
out. The ranges, the galleries with a small dome at each corner, and the portal block are read off Esri's aerial picture, moved
3 m west on to the mapped outline. The portal and the court come from Flickr photographs. No height is published: the
portal (13.4 m) is scaled from its width of 8.5 m on the aerial; the ranges (9 to 10 m) are estimated from the court. The street
fronts were not seen in a photograph and are plain. The church is not drawn.

`along` runs west-south-west with the front on Oriente 4, from the street corner; `out` runs north into the block.
"""


def draw(h):
    s = h.site(252.2, 18.8505697, -97.0930602)
    p = []

    def b(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def slope(pts, base, top, roof, way):
        p.append([[s.ring(pts)], base, top, roof, 'skillion', way, 0])

    # The south, east and north ranges, their tiled roofs falling to the outside.
    slope([(-0.3, 0), (37, 0), (37, 8.4), (7.3, 8.4)], 0, 10.2, 1.4, 162.2)
    slope([(-0.3, 0), (7.3, 8.4), (7.3, 38.8), (-1, 45)], 0, 10.2, 1.4, 72.2)
    slope([(7.3, 38.8), (38.4, 38.8), (38.4, 45), (-1, 45)], 0, 10.2, 1.4, 342.2)
    # The galleries round the court.
    b(7.3, 38.4, 8.4, 12.7, 9.4)
    b(7.3, 12.2, 12.7, 34.2, 9.4)
    b(34, 38.4, 12.7, 34.2, 9.4)
    b(7.3, 38.4, 34.2, 38.8, 9.4)
    # A coping, and a cornice between the storeys.
    for z0, z1, d in ((4.7, 5.1, 0.35), (9.1, 9.8, 0.3)):
        b(12.2, 34, 12.7, 12.7 + d, z1, z0)
        b(12.2, 34, 34.2 - d, 34.2, z1, z0)
        b(12.2, 12.2 + d, 12.7, 34.2, z1, z0)
        b(34 - d, 34, 12.7, 34.2, z1, z0)
    # The scrolled buttresses, a pair in the middle of each side.
    for x in (-2.2, 2.2):
        b(23.1 + x - 0.3, 23.1 + x + 0.3, 12.7, 13.7, 7.6)
        b(23.1 + x - 0.3, 23.1 + x + 0.3, 33.2, 34.2, 7.6)
        b(12.2, 13.2, 23.4 + x - 0.3, 23.4 + x + 0.3, 7.6)
        b(33, 34, 23.4 + x - 0.3, 23.4 + x + 0.3, 7.6)
    # The four corner domes.
    for a, o in ((9.6, 10.4), (36.2, 10.4), (9.6, 36.5), (36.2, 36.5)):
        p.append(h.part(s.circle(a, o, 2.1, 16), 9.4, 12.2, 2.2, 'dome'))
    # The portal block, its face to the west.
    b(37, 45.5, 0, 8.5, 13.0)
    b(44.9, 45.5, 0, 8.5, 13.5, 13.0)
    F = 45.5
    for o in (0.1, 8.4):
        p.append(h.part(s.circle(F, o, 0.5, 14), 0, 13.7))
    b(F, F + 0.3, 0.5, 2.55, 2.5)
    b(F, F + 0.3, 5.95, 8, 2.5)
    b(F, F + 0.55, 0.3, 8.2, 6.8, 6.4)
    b(F, F + 0.6, 0.3, 8.2, 11.4, 10.8)
    b(F, F + 0.35, 0.3, 8.2, 13.4, 13.0)
    for o in (1.0, 1.75, 2.5, 6.0, 6.75, 7.5):
        b(F, F + 0.4, o - 0.24, o + 0.24, 6.4, 2.5)
        b(F, F + 0.4, o - 0.24, o + 0.24, 10.8, 6.8)
    b(F, F + 0.25, 2.55, 5.95, 6.4, 5.0)
    b(F, F + 0.9, 2.9, 5.6, 7.9, 6.8)
    for k in range(3):
        b(F, F + 2.6 - 0.8 * k, 1.2 + 0.3 * k, 7.3 - 0.3 * k, 0.27 * (k + 1), 0.27 * k)
    o = [s.ring([(-0.3, 0), (45.5, 0), (45.5, 8.5), (38.4, 8.5), (38.4, 45), (-1, 45)])]
    # Its mark: the portal, three pilasters either side of the window and the arched door.
    mark = ['###########',
            '#.........#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '#.##...##.#',
            '####...####',
            '####...####']
    # The portal faces west-south-west; seen from the south-west, with the street side in view.
    return {'o': o, 'p': p, 'v': 48, 'g': mark}
