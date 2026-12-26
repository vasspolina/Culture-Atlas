"""Kyushu National Museum, 4-7-2 Ishizaka, Dazaifu, Fukuoka (Kiyonori Kikutake with Kume Sekkei, opened 16 October 2005):
one great blue roof, a wave that swells from a low eave on the west to its crest near the east end and rolls down again,
over glass walls on the north and south that show the curve; a deep blue eave on slanted legs along the west side, the
glass canopy at its south-west corner, and the roof decks let into the roof on both long sides.

Sources: OpenStreetMap way 134721523 (the building) and the roofs 1159135550, -551, -552, -553 beside it; Esri aerial
picture; Wikimedia Commons photographs "Southern face of the Kyushu National Museum in January 2019.jpg", "Kyushu
National Museum - May 4, 2024 (1).jpg" (west eave, legs, canopy), "Kyushu National Museum from south side.JPG" and
"... from north side.JPG" (the curve, and the concrete service block on the north).

Published: the glass face 36.1 m high (Fukuoka Now). Measured: the plan (OpenStreetMap, about 160 m by 80 m); the run of the roof's curve, taken from how far each
point of the straight north and south edges is displaced in the slanting aerial, checked by working the same curve back
out of the photograph of the south face, and scaled to the published 36 m (the
hump that seems tallest near the west end in photographs is the near end of the curve in perspective). Estimated, by
people in the photographs: west eave 12 m with its underside at 7 m, east end 16.5 m, canopies 5 to 7 m, decks 3 m deep.
The concrete block to the north lies in shadow from above, so its plan and its 8 m are a judgement.

`along` is metres east of the pin, `out` metres south of it.
"""

# The roof's curve: (metres east of the pin, height).
CURVE = [(-60, 12), (-55, 15.8), (-50, 18.9), (-41, 23.6), (-29, 27.6), (-14, 29.9), (3, 30.8), (18, 31.2), (30, 32.4),
         (42, 34.4), (53, 36), (65, 35.6), (76, 32.4), (84, 28), (90, 23.8), (94, 20.4), (97.5, 16.5)]
N, S = -26.4, 59.5      # the glass faces, as `out`


def draw(h):
    s = h.site(90)
    part, box = h.part, s.box
    p = []

    def strip(x0, x1, z0, z1, o0, o1, less=0):
        a, b = z0 - less, z1 - less
        hi, lo = max(a, b), min(a, b)
        p.append([[box(x0, x1, o0, o1)], 0, round(hi, 2), round(hi - lo, 2), 'skillion', 90 if a > b else 270, 0])

    for (x0, z0), (x1, z1) in zip(CURVE, CURVE[1:]):
        if 3 <= x0 and x1 <= 65:                       # here a deck is let into the roof along each side
            strip(x0, x1, z0, z1, N, N + 1.8)
            strip(x0, x1, z0, z1, N + 1.8, N + 12, 3)
            strip(x0, x1, z0, z1, N + 12, S - 15.5)
            strip(x0, x1, z0, z1, S - 15.5, S - 1.8, 3)
            strip(x0, x1, z0, z1, S - 1.8, S)
        else:
            strip(x0, x1, z0, z1, N, S)
    # The west eave: a deep blue beam that comes to an edge, on a row of legs that slant outward.
    p.append(part(box(-66, -60, N, 56.6), 6.8, 12))
    p.append(part(box(-71.4, -66, N, 56.6), 8.8, 12))
    for i in range(9):
        o = -24.5 + i * 9.75
        p.append(part(box(-65.5, -62.5, o, o + 1.6), 0, 3.6))
        p.append(part(box(-67.5, -64.5, o, o + 1.6), 3.6, 6.8))
    # The lower canopy along the east end.
    p.append(part(box(97.5, 104.5, N, 59), 5, 5.8))
    # The glass canopy at the south-west corner and the covered way from the shrine at the north-west.
    p.append([[s.ring([(-63.9, 60.7), (-57.9, 60.7), (-64.6, 85.6), (-70.2, 84.1)])], 5, 7, 1.6, 'round', None, 0])
    p.append(part(s.ring([(-67.4, -26.4), (-67.4, -72.9), (-70.4, -76), (-66.4, -79.3), (-62.7, -75.2), (-62.4, -26.4)]), 0, 5))
    # The concrete service block on the north side.
    p.append(part(box(8, 50, -57, N), 0, 8))
    return {
        'o': [box(-60, 97.5, N, S), box(-71.4, -60, N, 56.6)],
        'p': p,
        'v': 20,   # looking north-north-east: the west eave, the canopy and the curve over the glass south face
        'g': [
            '...........',
            '......###..',
            '...######..',
            '..#######..',
            '.#########.',
            '.#########.',
            '###.#.#.#.#',
            '#.#########',
            '#.#.#.#.#.#',
            '#.#########',
        ],
    }
