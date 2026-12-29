"""Csontvary Museum, 11 Janus Pannonius Street, Pecs: a neo-Renaissance palace of about 1900 (museum.hu) with a tall middle of five arches
under a steep hipped roof, and two lower wings with steep roofs of their own.

Plan: OpenStreetMap's outline (way 38666416), 41.1 m along the street and 24.9 m deep; the split into middle and wings, the back of the
middle and the rounded hall behind it from Esri's aerial, whose picture leans.
Heights: solved from seven photographs of the front together, scaled by that outline: main cornice 15.5 m, attic 16.5, middle ridge 23.0,
wings' eaves 12.8 and ridges 18.3; the first three good to about 0.8 m; a man at the door then comes out 1.9 m tall.
Estimated: the depth of the middle (14.6, from the slope of its roof and the aerial), the rounded hall's outline and height (12), and
that the wings run back as far as the outline.
The street falls to the west; heights are from its level at the door. Left out: dormers, roof crests, columns of the arches.

`along` runs west along the street front, `out` north to the street; 0, 0 is the front's east corner.
"""
from math import cos, sin, radians


def draw(h):
    f = h.site(90, 46.07744, 18.225166)
    lon, lat = f.at(13.4, -4.7)
    s = h.site(267.6, lat, lon)
    P = h.part
    W, D, A, B = 41.1, -24.9, 8.9, 30.6
    M = -14.6
    p = []
    for a0, a1 in ((0, A), (B, W)):
        p += [P(s.box(a0, a1, D, 0), 0, 12.8), P(s.box(a0 + .3, a1 - .3, D + .3, -.3), 12.8, 18.3, 5.4, 'hipped')]
    p += [P(s.box(A, B, M, .3), 0, 16.5), P(s.box(A - .3, B + .3, -.3, .7), 15.0, 15.5), P(s.box(A + .2, B - .2, M + .2, 0), 16.5, 23.0, 6.4, 'hipped')]
    # the rounded hall at the back
    c, r = (A + B) / 2 + 1.6, 7.0
    hall = [(c - r, M), (c - r, M - 3.3)] + [(c - r * cos(radians(t)), M - 3.3 - 7.0 * sin(radians(t))) for t in range(15, 180, 15)] + [(c + r, M - 3.3), (c + r, M)]
    p.append(P(s.ring(hall), 0, 12.0))
    o = [(0, 0), (A, 0), (A, .3), (B, .3), (B, 0), (W, 0), (W, D), (B, D), (B, M)] + hall[::-1] + [(A, M), (A, D), (0, D)]
    return {'o': [s.ring(o)], 'p': p, 'v': 170,
            'g': ['....###....',
                  '...#####...',
                  '..#######..',
                  '.#########.',
                  '##.#.#.#.##',
                  '##.#.#.#.##',
                  '##.#.#.#.##',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#####.#####']}
