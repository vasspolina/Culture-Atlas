"""Museum of the Occupation of Latvia, Riga: the dark metal box on an open ground floor, built in 1971 (then a museum of the
Red Riflemen), and the pale stone and glass "House for the Future" that Gunnar Birkerts designed for its south-east end
(works finished 2021, opened 2022).

Plan: OpenStreetMap's outline, with the line between old and new moved to where an aerial view shows it. Heights are
scaled off a photograph taken square to the front, from the length of the dark box (38.4 m): podium 1.2 m, open floor
2.7 m, box 7.5 m, extension 1 m lower. The dark rooflight on the extension is placed by eye from two photographs.
`along` runs south-east down the front (bearing 143.2), `out` runs south-west, to the Riflemen's Square; the front is at
out = 8.5.
"""


def draw(h):
    s = h.site(143.2, 56.94676, 24.1068)
    b, part = s.box, h.part
    p = [
        # The podium and its steps to the square.
        part(b(-60.0, -21.8, -7.0, 10.6), 0, 1.2),
        part(b(-60.0, -24.0, 10.6, 11.8), 0, 0.8),
        part(b(-60.0, -24.0, 11.8, 13.0), 0, 0.4),
        # The open ground floor: a stone block at the north-west end, the glazed entrance beside the extension.
        part(b(-58.8, -54.6, -6.2, 7.4), 1.2, 3.9),
        part(b(-33.5, -21.8, -5.8, 6.8), 1.2, 3.9),
        # The dark box.
        part(b(-60.3, -21.8, -7.2, 8.6), 3.9, 11.4),
        # The extension: a stone base, a dark slit, the stone box above it, and the glass end standing a little proud.
        part(b(-26.3, -11.6, -8.8, 8.2), 0, 3.6),
        part(b(-26.3, -11.6, -8.4, 7.8), 3.6, 3.9),
        part(b(-26.3, -21.8, -8.8, -7.2), 3.9, 10.4),
        part(b(-21.8, -12.2, -8.8, 8.4), 3.9, 10.4),
        part(b(-12.2, -10.6, -8.4, 8.0), 1.6, 10.5),
        part(b(-12.2, -9.8, -8.4, 8.0), 0, 1.6),
        # The slanting rooflight behind the glass.
        [[b(-19.6, -12.4, -5.0, 0.5)], 10.4, 12.9, 2.5, 'skillion', 143.2, 0],
    ]
    # Pillars under the box.
    for a in (-49.0, -43.5, -38.0):
        for o in (-5.2, 5.9):
            p.append(part(b(a, a + 0.7, o, o + 0.7), 1.2, 3.9))
    outline = s.ring([(-60.3, -7.2), (-26.3, -7.2), (-26.3, -8.8), (-9.8, -8.8), (-9.8, 8.4), (-21.8, 8.6), (-60.3, 8.6)])
    # The dark box on its open floor, the lower pale box at its right end.
    mark = ['#######....',
            '#######.###',
            '#######.#.#',
            '#######.#.#',
            '#######.#.#',
            '##.#.##.###',
            '###########']
    return {'o': [outline], 'p': p, 'v': 35, 'g': mark}
