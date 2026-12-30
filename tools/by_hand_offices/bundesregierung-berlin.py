"""Bundeskanzleramt, Willy-Brandt-Straße 1, Berlin (Axel Schultes and Charlotte Frank, 2001): the German federal government.

The plan is OpenStreetMap's: the middle building, 55 m square (way 157390074), between two long office wings (ways 435048342,
435048343). Published: the middle 36 m high, the wings 18 m (bundesregierung.de), the middle 55 m long (structurae.net).
Photographs: Wikimedia Commons, "Bundeskanzleramt Berlin": the east front from the forecourt, the south side, the wings from
the park and the Spree; an aerial photograph for the oval opening in the roof. The middle has a tall lower half with free
columns before its glass, and an upper half set back under a roof that rests on the two side walls; each side wall has a great
half-round window. In the wings, blocks of offices take turns with glazed winter gardens.
Estimated: the line between the halves (18 m), how far they stand back, the size of the half-round (42 by 15 m), of the columns
and of the roof's opening, the rhythm of the winter gardens. Not drawn: the awning in the forecourt, the bridge over the Spree.
`along` runs east and `out` south from the middle of the building.
"""
import math


def draw(h):
    s, part, p = h.site(90, 52.520195, 13.369129), h.part, []
    W0, W1, N, S = -27.8, 27.7, -24.1, 31.0
    mid = (N + S) / 2
    # The wings: office blocks a little higher and further out than the winter gardens between them.
    def wing(pieces, wall, face):
        a, b = sorted((wall, face))
        for a0, a1 in pieces:
            n = max(1, round((a1 - a0 + 6) / 19))
            block = (a1 - a0 - 6 * (n - 1)) / n
            for i in range(n):
                x = a0 + i * (block + 6)
                p.append(part(s.box(x, x + block, a, b), 0, 17.2))
                p.append(part(s.box(x, x + block, a, b), 17.2, 18))
                if i < n - 1:
                    p.append(part(s.box(x + block, x + block + 6, *sorted((wall, face - (1.6 if face > wall else -1.6)))), 0, 16))
    wing([(-187, -28.3), (-16.8, 18.1), (27.6, 104.5)], S, 54.9)
    wing([(-76, -27.5), (-17.9, 18.1), (27.9, 104)], N, -47)
    for g0, g1 in ((-28.3, -16.8), (18.1, 27.6)):
        p.append(part(s.box(g0, g1, S, 39), 0, 15))
        p.append(part(s.box(g0, g1, -31.3, N), 0, 15))
    # Both wings are cut off slantwise towards the river.
    p.append(part(s.ring([(-187, S), (-187, 54.9), (-236, 54.9)]), 0, 17.2))
    p.append(part(s.ring([(-76, N), (-76, -47), (-100, N)]), 0, 17.2))
    # The middle: the lower half's glass, set back from the two open fronts.
    p.append(part(s.box(W0 + 4.5, W1 - 4.5, N, S), 0, 17))
    p.append(part(s.box(W0 + 1.5, W1 - 1.5, N, S), 17, 18))
    # The upper half and the two side walls that carry the roof.
    for z0, z1 in ((18, 23), (23, 28), (28, 33)):
        p.append(part(s.box(W0 + 10, W1 - 10, N + 1.6, S - 1.6), z0, z1))
    for o0, o1 in ((N, N + 1.6), (S - 1.6, S)):
        p.append(part(s.box(W0, W1, o0, o1), 0, 33.6))
    # The half-round windows, one body through the building from side to side.
    p.append([[s.box(-21, 21, N - 0.5, S + 0.5)], 18, 33, 15, 'round', None, 1])
    # The roof, with its oval opening.
    oval = s.ring([(20 * math.cos(math.radians(t)), mid + 15.5 * math.sin(math.radians(t))) for t in range(0, 360, 10)])
    p.append([[s.box(W0, W1, N, S), oval], 33.6, 36, 0, '', None, 0])
    # The columns before the glass, east and west, below and above.
    for a in (W1 - 2, W0 + 2):
        for o in (-19.5, -15, -8.5, -4.5, 11.5, 15.5, 22, 26.5):
            p.append(part(s.circle(a, o, 1.1, 12), 0, 17))
    for a in (W1 - 6, W0 + 6):
        for o in (-13, -5.5, 12.5, 20):
            p.append(part(s.circle(a, o, 1.0, 12), 18, 33.6))
    ring = s.box(W0, W1, N, S)
    outline = [ring, s.ring([(-236, 54.9), (-187, S), (104.5, S), (104.5, 54.9)]), s.ring([(-100, N), (-76, -47), (104, -47), (104, N)])]
    mark = ['..#######..',
            '..#.....#..',
            '..##...##..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': outline, 'p': p, 'v': 285, 'g': mark}
