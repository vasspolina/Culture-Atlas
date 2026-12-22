"""Kunstmuseum Wolfsburg, Hollerplatz 1, Wolfsburg (Schweger + Partner, Peter P. Schweger; opened 1994).

A square block under one wide flat roof: a 40 m square central hall, 16 m high, ringed on three sides by two-storey
galleries (published, Wikipedia de/en), under a glass roof laid on a grid of small pyramids, with a higher field of
white skylight pyramids over the hall. The roof overhangs the glazed walls on the north-east and north-west, and an
open steel-and-glass grid on columns carries it further out over the Hollerplatz forecourt to the north. Lower
two-storey wings close a planted courtyard (the Japanese garden of 2007) on the east and run along the south side.

Sources: OpenStreetMap (relation 11362924 'Kunstmuseum Wolfsburg' with its courtyard hole; part 831841995, the
square, height 16; way 25090482, the roof overhang strip; way 831841997, a low block in the courtyard), Esri
World Imagery of the site, Wikipedia. Published: hall 40 m square, 16 m high; galleries two storeys. Estimated:
roof at 17 m, the hall's skylight field to 19.5 m, wings 10 m, the courtyard block 4 m, the forecourt grid's reach
(about 10 m, from the aerial view) and its height.

Frame: origin at the square's north corner as mapped; `along` runs south-east-by-east along its north-east face
(bearing 114), `out` runs south-south-west across it, towards the hotel behind.
"""


def draw(h):
    s = h.site(114, 52.4190509, 10.7850002)
    P = h.part
    p = []
    # glazed walls under the roof, set back behind the overhang on the north-east and north-west (OSM outer ring)
    p.append(P(s.ring([(22.3, 7.3), (69.4, 6.6), (69.4, 61.5), (5.6, 61.5), (5.6, 56.9), (5.4, 17.4), (10.1, 11.4)]), 0, 14))
    # the roof over the whole square, overhanging the walls
    p.append(P(s.box(0, 69.2, 0, 61.5), 14, 17))
    # its heavy rim
    p.append(P(s.box(0, 69.2, 0, 2.5), 17, 17.8))
    p.append(P(s.box(0, 2.5, 2.5, 61.5), 17, 17.8))
    p.append(P(s.box(66.7, 69.2, 2.5, 61.5), 17, 17.8))
    p.append(P(s.box(2.5, 66.7, 59, 61.5), 17, 17.8))
    # the hall's field of white skylight pyramids, 5 by 5 over the 40 m hall
    a0, o0, n, w = 22, 15, 5, 8
    p.append(P(s.box(a0, a0 + n * w, o0, o0 + n * w), 17, 18))
    for i in range(n):
        for j in range(n):
            p.append(P(s.box(a0 + i * w, a0 + (i + 1) * w, o0 + j * w, o0 + (j + 1) * w), 18, 19.5, 1.5, 'pyramidal'))
    # open grid on columns over the Hollerplatz forecourt, north-east and north-west of the corner
    p.append(P(s.box(-10, 52, -10, 0), 16, 17))
    p.append(P(s.box(-10, 0, 0, 52), 16, 17))
    for a, o in [(-9.5, -9.5), (10, -9.5), (31, -9.5), (51.5, -9.5), (-9.5, 15), (-9.5, 40), (-9.5, 51.5)]:
        p.append(P(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 0, 16))
    # two-storey wings round the courtyard: north-east arm, east wing, south bar (OSM outer ring)
    p.append(P(s.box(69.4, 96.2, 6.4, 14.8), 0, 10))
    p.append(P(s.box(84.7, 97.0, 14.8, 66.1), 0, 10))
    p.append(P(s.box(13.0, 84.7, 61.5, 66.2), 0, 10))
    p.append(P(s.box(69.4, 84.7, 55.8, 61.5), 0, 10))
    # low block on the courtyard's west side
    p.append(P(s.box(69.3, 79.3, 19.9, 47.4), 0, 4))

    o = [s.ring([(0, 0), (69.2, 0), (69.7, 6.5), (96.2, 6.3), (97.6, 66.0), (13.0, 66.3), (12.8, 61.5), (0, 61.5)])]
    g = ['###########',
         '###########',
         '#.#.#.#.#.#',
         '#.........#',
         '#.#######.#',
         '#.#.....#.#',
         '#.#.....#.#',
         '#.#######.#']
    return {'o': o, 'p': p, 'v': 160, 'g': g}
