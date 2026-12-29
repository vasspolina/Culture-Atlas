"""Estorick Collection of Modern Italian Art, Northampton Lodge, 39A Canonbury Square, London: a detached brick villa of
the early 19th century, three storeys to the square and one more below at the back, between two low wings whose garden
corners are rounded.

Measured: heights from the Environment Agency's open 1 m laser survey, above the pavement of Canonbury Square (36.4 m
above sea level): ridge 12.1, eaves 10.5, bow at the back 4.8, the lower bow beside it 4.1, wings 3.8, glazed garden
room 1.1. The survey lies about 2 m west of the map, corrected here. The garden at the back is 1.4 m lower than the
square, so the back stands that much taller than drawn. Plan: OpenStreetMap's outline (way 230253685), checked against
the aerial and the survey. The bows, which the map leaves out, and the rounded corners of the wings: placed from the
survey and photographs, to about half a metre. The front's proportions in photographs agree with these heights.
Not seen: the garden side of the east wing. Left out: chimneys, railings, the wing's rooflights, garden walls.

`along` runs beside the square from Canonbury Road eastwards (bearing 73); `out` runs from the house to the square.
"""
import math


def draw(h):
    s = h.site(73, 51.543891, -0.100434)
    part, box, ring = h.part, s.box, s.ring

    def curve(a, o, ra, ro, d0, d1, n=10):                  # points of an oval round (a, o)
        t = [math.radians(d0 + (d1 - d0) * i / n) for i in range(n + 1)]
        return [(a + ra * math.cos(x), o + ro * math.sin(x)) for x in t]
    house = box(-6.9, 5.9, -9.9, -.9)
    west = ring([(-12.6, -9.9), (-6.9, -9.9), (-6.9, -.9)] + curve(-8.6, -.9, 2.2, 5.2, 0, 90) + [(-12.6, 4.3)])
    east = ring([(11.8, -10.1), (5.9, -10.1), (5.9, -.9)] + curve(7.6, -.9, -2.2, 5.9, 0, 90) + [(11.8, 5)])
    bow = ring(curve(-3.7, -9.9, 3.1, 2, 180, 360, 16))
    low = ring([(-1.5, -9.9)] + [(-1.5, -11.2)] + curve(.2, -9.9, 2.6, 1.3, 270, 360, 8))
    p = [part(house, 0, 12.1, 1.6, 'gabled'),
         part(west, 0, 3.8), part(east, 0, 3.8),
         part(bow, 0, 4.8), part(low, 0, 4.1),
         part(box(2.8, 6.1, -12.4, -9.9), 0, 1.1)]
    # The front: three storeys of three windows, the arched door, a low wing each side.
    mark = ['..#######..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '#####.#####',
            '#####.#####']
    o = [ring([(-12.6, -9.9), (-6.8, -9.9)] + curve(-3.7, -9.9, 3.1, 2, 180, 315, 10) + curve(.2, -9.9, 2.6, 1.3, 270, 360, 6)
              + [(2.8, -12.4), (6.1, -12.4), (6.1, -10.1), (11.8, -10.1), (11.8, 5)] + curve(7.6, -.9, -2.2, 5.9, 90, 0)
              + curve(-8.6, -.9, 2.2, 5.2, 0, 90) + [(-12.6, 4.3)])]
    return {'o': o, 'p': p, 'v': 350, 'g': mark}
