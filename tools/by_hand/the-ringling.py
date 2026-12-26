"""The John and Mable Ringling Museum of Art, Sarasota, Florida (John H. Phillips; Searing Wing by HOK; Center for Asian Art by
Machado Silvetti).

Only the art museum is drawn: the long entrance wing, the two gallery wings with their arcades round the garden court,
the curved terrace that closes it on the west, the Searing Wing round its open-roofed court, and the green-tiled Asian
art pavilion on its piers. The Ca' d'Zan, the circus museum and the theatres on the estate are separate buildings.

Plan: OpenStreetMap's outlines, and an aerial photograph (Esri World Imagery) for the roofs. The Searing Wing's plan and
section, each with a scale bar, are in Architectural Record: from its floor to the eaves 7.1 m, to the top of the raised
square 14.4 m; the floor is put 1.5 m above the ground. Photographs on ringling.org show the front, the court from the
air, the Searing Wing and the Asian art pavilion, and Phillips's own bird's-eye drawing is there too. The other heights
are estimated from those photographs, by the doors: front wall 9 m, balustrade 10.2 m, statues 12 m, attic 13.8 m,
pavilion 14 m. The number of arches is spaced by eye. `e` runs east and `n` north of the middle of the museum. The
architects are as named by the museum's site and the architectural press.
"""
import math


def draw(h):
    s = h.site(90, 27.381467, -82.560601)

    def q(*pts):
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return q((e0, n0), (e1, n0), (e1, n1), (e0, n1))

    part = h.part
    p = []
    # The entrance wing on the east: wall, balustrade, and the attic with windows under a low tiled roof.
    p.append(part(box(73.4, 88.3, -44.9, 32.7), 0, 9.0))
    p.append(part(box(87.6, 88.3, -44.9, 32.7), 9.0, 10.2))
    p.append(part(box(74.0, 85.0, -42.5, 30.5), 9.0, 13.8, 1.8, 'hipped'))
    # The entrance, a step forward, with four statues over its three arches.
    p.append(part(box(88.3, 90.1, -15.4, 3.1), 0, 10.2))
    for n in (-13.6, -8.9, -3.4, 1.3):
        p.append(part(box(88.9, 89.7, n - .4, n + .4), 10.2, 12.2))
    # The gallery wings, flat, and the terrace over the arcades round three sides of the court.
    p.append(part(box(-13.0, 73.4, 20.4, 31.1), 0, 9.0))
    p.append(part(box(-13.0, 73.4, -44.2, -33.4), 0, 9.0))
    p.append(part(q((-20.1, 16.4), (69.8, 16.4), (69.8, -29.4), (-20.1, -29.4), (-20.1, -33.4), (73.4, -33.4), (73.4, 20.4), (-20.1, 20.4)), 6.8, 9.0))
    # The balustrade over the arcades, and the columns.
    p.append(part(q((-20.1, 16.4), (69.8, 16.4), (69.8, -29.4), (-20.1, -29.4), (-20.1, -29.9), (70.3, -29.9), (70.3, 16.9), (-20.1, 16.9)), 9.0, 10.0))
    for i in range(23):
        e = -19.6 + 89.8 * i / 22
        for n in (16.8, -29.8):
            p.append(part(box(e - .25, e + .25, n - .25, n + .25), 0, 6.8))
    for i in range(1, 11):
        n = -29.8 + 46.6 * i / 11
        p.append(part(box(69.9, 70.4, n - .25, n + .25), 0, 6.8))
    # The tiled pavilions at the west ends of the two wings.
    p.append(part(box(-23.6, -13.0, 20.4, 31.6), 0, 11.8, 2.0, 'hipped'))
    p.append(part(box(-26.0, -13.0, -44.4, -33.4), 0, 11.8, 2.0, 'hipped'))
    # The curved terrace that closes the court.
    mid = [(-22.0, 16.4), (-24.3, 9.5), (-26.0, 2.0), (-26.4, -5.0), (-25.6, -13.0), (-23.6, -21.0), (-21.6, -29.4)]
    p.append(part(q(*(mid + [(e + 4.4, n) for e, n in reversed(mid)])), 0, 4.8))
    # The south wing goes on west: a tiled strip on the court side, flat behind, and a small tiled pavilion at its end.
    p.append(part(box(-77.0, -26.0, -46.4, -35.2), 0, 8.5))
    p.append(part(box(-77.0, -26.0, -35.2, -29.4), 0, 9.6, 1.6, 'gabled'))
    p.append(part(box(-84.0, -77.0, -35.0, -29.4), 0, 11.0, 1.6, 'hipped'))
    p.append(part(q((-89.1, -41.9), (-82.6, -41.0), (-82.6, -35.0), (-77.0, -35.0), (-77.0, -46.4), (-65.8, -46.4), (-65.8, -50.8), (-86.5, -50.8), (-86.5, -48.6), (-89.1, -48.7)), 0, 10.5))
    # The Asian art pavilion: a green-tiled box lifted on leaning piers.
    p.append(part(q((-109.3, -39.8), (-109.1, -50.9), (-89.1, -50.6), (-89.3, -39.6)), 2.8, 14.0))
    p.append(part(box(-100.0, -89.5, -48.0, -42.5), 0, 2.8))
    for e in (-107.0, -101.5):
        for n in (-41.6, -48.9):
            p.append(part(box(e - 1.0, e + 1.0, n - .7, n + .7), 0, 2.8))
    # The Searing Wing: sloping roofs up to a raised square, open to the sky in the middle; an arcade on the south.
    ce, cn = -54.0, 43.8
    p.append(part(box(-83.1, -23.7, 19.9, 64.7), 0, 11.7, 2.9, 'hipped'))
    p.append(part(box(-83.1, -23.6, 16.3, 19.9), 6.2, 8.8))
    for i in range(12):
        e = -82.7 + 58.7 * i / 11
        p.append(part(box(e - .35, e + .35, 16.4, 17.1), 0, 6.2))
    hole = box(ce - 3.7, ce + 3.7, cn - 3.9, cn + 3.9)
    p.append([[box(ce - 10.7, ce + 10.7, cn - 10.7, cn + 10.7), hole], 8.8, 14.7, 0, '', None, 0])
    p.append([[box(ce - 13.0, ce + 13.0, cn - 13.0, cn + 13.0), hole], 14.7, 15.9, 0, '', None, 0])
    court = q((-17.6, 16.4), (69.8, 16.4), (69.8, -29.4), (-17.2, -29.4), (-19.2, -21.0), (-21.2, -13.0), (-22.0, -5.0), (-21.6, 2.0), (-19.9, 9.5))
    outline = q((-23.7, 31.6), (-13.0, 31.6), (73.4, 31.1), (73.4, 32.7), (88.3, 32.7), (88.3, 3.1), (90.1, 3.1), (90.1, -15.4), (88.3, -15.4), (88.3, -44.9),
                (73.4, -44.9), (-26.0, -44.4), (-26.0, -46.4), (-65.8, -46.4), (-65.8, -50.8), (-86.5, -50.8), (-109.1, -50.9), (-109.3, -39.8), (-89.3, -39.6),
                (-84.0, -41.0), (-84.0, -29.4), (-21.6, -29.4), (-23.6, -21.0), (-25.6, -13.0), (-26.4, -5.0), (-26.0, 2.0), (-24.3, 9.5), (-22.0, 16.3), (-83.1, 16.3), (-83.1, 64.7), (-23.7, 64.7))
    # The entrance: statues on the balustrade, three arches, and the long plain walls.
    mark = ['...#.#.#...',
            '...#.#.#...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': [outline, court], 'p': p, 'v': 270, 'g': mark}
