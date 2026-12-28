"""Museu Jose Malhoa, in the Parque D. Carlos I, Caldas da Rainha: by Paulino Montes and Eugenio Correa, opened in 1940 and enlarged in
1950 and 1957.

A low modernist building with two round ends, each end carrying a raised roof light of the same shape; in front two wings hold a
forecourt, with a porch of four square columns in the middle.
Plan: OpenStreetMap's outline (71 m by 41 m), which the aerial confirms; the roof lights, the middle rooms and the terrace between them are
off the aerial (Esri). Heights are estimated from two photographs of the front, by the porch: porch 5.6 m, front wall 7 m, wings 6 m.
A guess: the roof lights at 9 m, seen only from above. Left out: the statue of Malhoa, the lettering and the trees.
`along` runs east (bearing 90.8), `out` runs south, away from the forecourt, from 39.400859 N, 9.133971 W.
"""
import math


def draw(h):
    s = h.site(90.8, 39.40085875, -9.133971)
    box = lambda a0, a1, o0, o1, base, top, roof=0, shape='': h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)

    def oval(a0, a1, o, r, west=True, east=True):
        """A long shape with round ends: straight sides from a0 to a1, half circles of radius r beyond."""
        t = [math.radians(-90 + 180 * i / 12) for i in range(13)]
        e = [(a1 + r * math.cos(x), o + r * math.sin(x)) for x in t] if east else [(a1, o - r), (a1, o + r)]
        w = [(a0 - r * math.cos(x), o - r * math.sin(x)) for x in t] if west else [(a0, o + r), (a0, o - r)]
        return s.ring(e + w)

    p = [h.part(oval(-25, 25, 9.3, 10.9), 0, 6.6)]
    # The straight front wall, a little higher, and the two wings of the forecourt
    p += [box(-16.1, 16.4, -1.6, 0, 0, 7), box(-24.2, -16.1, -20.6, 1, 0, 6), box(16.4, 24.4, -20.5, 1, 0, 6)]
    # The porch: steps, four columns between two end walls, the slab over them
    p += [box(-4.7, 5.2, -7.9, -1.6, 0, .7), box(-3, 3.5, -9.2, -7.9, 0, .4), box(-4.7, 5.2, -8, -1.6, 3.8, 5.6)]
    p += [box(-4.7, -4.1, -8, -1.6, .7, 3.8), box(4.6, 5.2, -8, -1.6, .7, 3.8)]
    p += [box(a - .25, a + .25, -7.9, -7.4, .7, 3.8) for a in (-2.4, -.6, 1.2, 3)]
    # The two roof lights
    for w in (True, False):
        a0, a1 = (-25.5, -12) if w else (10.5, 24)
        p.append(h.part(oval(a0, a1, 9, 4.3, west=w, east=not w), 6.6, 8.2))
        p.append(box(a0 - 2.5 if w else a0, a1 if w else a1 + 2.5, 5.2, 12.8, 8.2, 9, .8, 'hipped'))
    # The middle: a room on each side of the sunk terrace, the front hall and the back pavilion
    p += [box(-11, -4.6, 0, 18.8, 6.6, 8, 1, 'hipped'), box(5.4, 9.6, 0, 18.8, 6.6, 8, 1, 'hipped'), box(-4.6, 5.4, -1.6, 2.6, 0, 7.4)]
    p.append(box(-4.7, 5.2, 13.5, 20.8, 0, 8, 1, 'hipped'))

    o = [(25, -1.6)] + [(25 + 10.9 * math.sin(math.pi * i / 12), 9.3 - 10.9 * math.cos(math.pi * i / 12)) for i in range(1, 12)] + [(25, 20.2), (5.2, 20.2), (5.2, 20.8), (-4.7, 20.8), (-4.7, 20.2), (-25, 20.2)]
    o += [(-25 - 10.9 * math.sin(math.pi * i / 12), 9.3 + 10.9 * math.cos(math.pi * i / 12)) for i in range(1, 12)]
    o += [(-24.2, -1.6), (-24.2, -20.6), (-16.1, -20.6), (-16.1, -1.6), (-4.7, -1.6), (-4.7, -8), (5.2, -8), (5.2, -1.6), (16.4, -1.6), (16.4, -20.5), (24.4, -20.5), (24.4, -1.6)]
    # The porch between the two wings.
    mark = ['..#######..',
            '..#######..',
            '###########',
            '###.....###',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 160, 'g': mark}
