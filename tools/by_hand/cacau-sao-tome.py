"""CACAU, Casa das Artes Criacao Ambiente Utopias, Largo das Alfandegas, Sao Tome: the old Public Works building.

One long hall under a single low gable of corrugated sheet, its gable ends glazed high up, with two raised roof lights along the
ridge and rows of windows between quoined piers. (Address and former use: a UCCLA brochure; the pin and name: OpenStreetMap.)

Measured: the outline, 72 by 32.6 m, from OpenStreetMap (way 223416085); the south-west ends of the two roof lights and their
width from Esri's aerial view.
Estimated from one photograph of the north corner: walls 5.3 m, ridge 10.8 m, roof lights 1.1 m above it, their length, the
piers. Seen: the north-east gable and the north-west side, the inside of the hall, the aerial view. Not seen: the south-west
gable and the south-east side. Left out: the dark-roofed shed against the south corner, not shown in any photograph.

`along` runs north-east down the hall (bearing 70.4), `out` runs to the south-east; the origin is the pin.
"""


def draw(h):
    s = h.site(70.4)
    part, box = h.part, s.box
    A0, A1, O0, O1 = -27.9, 44.3, -14.8, 17.8
    mid = (O0 + O1) / 2
    EAVE, RIDGE = 5.3, 10.8
    p = [
        part(box(A0, A1, O0, O1), 0, EAVE),
        part(box(A0 - 0.7, A1 + 0.7, O0 - 0.7, O1 + 0.7), EAVE, RIDGE, RIDGE - EAVE, 'gabled'),
    ]
    # The two roof lights that straddle the ridge.
    for a0, a1 in ((-10.5, 6), (16, 30)):
        p.append(part(box(a0, a1, mid - 3.6, mid + 3.6), 9.0, 10.9))
        p.append(part(box(a0 - 0.4, a1 + 0.4, mid - 4.1, mid + 4.1), 10.9, 12.0, 1.1, 'gabled'))
    # Quoined piers down the two long sides, one at each corner and between the windows.
    n = 9
    for k in range(n + 1):
        a = A0 + (A1 - A0 - 0.9) * k / n
        p.append(part(box(a, a + 0.9, O0 - 0.25, O0), 0, EAVE))
        p.append(part(box(a, a + 0.9, O1, O1 + 0.25), 0, EAVE))
    # The north-east gable's piers, either side of the tall glazing in the middle.
    for o in (O0, O0 + 8.2, mid - 3.6, mid + 2.7, O1 - 9.1, O1 - 0.9):
        p.append(part(box(A1, A1 + 0.25, o, o + 0.9), 0, EAVE))
    # Its mark: the glazed gable, a roof light behind.
    mark = ['.....#.....',
            '....###....',
            '..##.#.##..',
            '.#.#.#.#.#.',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '###########']
    # From the north corner, as in the photograph: the gable on the left, the long side running off to the right.
    return {'o': [box(A0, A1, O0, O1)], 'p': p, 'v': 208, 'g': mark}
