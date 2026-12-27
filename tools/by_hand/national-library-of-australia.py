"""National Library of Australia, Parkes Place, Canberra (Walter Bunning, of Bunning and Madden, 1968).

A white block in a colonnade of sixteen columns by eight, under one broad flat roof, on a stone podium by the lake. The
colonnade's rectangle (111.6 by 53.8 m) is OpenStreetMap's (way 5954392); the podium, the copper roof's hips and the two
plant openings in it are read off Esri World Imagery. The column count is in the sources on the building and agrees with
the photographs. Three photographs on the library's site: the entrance front square on, the lake corner, and a drone view.
Estimated from the first, scaled by the colonnade's width: podium 4.5 m, columns 21.5 m, roof edge 2.3 m, overhang 3.4 m,
the first-floor balcony, how far the walls stand back. The rise of the copper roof (3 m) is a guess.

`along` runs towards the entrance front (bearing 126.2), `out` runs away from the lake; both from the building's middle.
"""


def draw(h):
    f = h.site(121)
    lon, lat = f.at(10.8, 6.2)
    s = h.site(126.2, lat, lon)
    b, part = s.box, h.part
    A, O = 55.7, 26.9
    p = []
    # The podium, its wide steps to the forecourt, and the vent that stands on its far end.
    p.append(part(b(-85, 71.3, -49.5, 31), 0, 4.5))
    for i in range(3):
        p.append(part(b(71.3, 79 - 2.4 * i, -17, 17), 1.5 * i, 1.5 * i + 1.2))
    p.append(part(b(-85, -77, -11, -1), 4.5, 8))
    # Ground floor, the balcony that runs round over it, the walls above, a dark top course.
    p.append(part(b(-A + 7, A - 7, -O + 7, O - 7), 4.5, 8))
    p.append(part(b(-A + 1.2, A - 1.2, -O + 1.2, O - 1.2), 8, 9.4))
    p.append(part(b(-A + 5, A - 5, -O + 5, O - 5), 9.4, 24.6))
    p.append(part(b(-A + 5.6, A - 5.6, -O + 5.6, O - 5.6), 24.6, 26))
    # The columns, sixteen by eight.
    c = [(-A + .7 + i * (2 * A - 1.4) / 15, o) for i in range(16) for o in (-O + .7, O - .7)]
    c += [(a, -O + .7 + i * (2 * O - 1.4) / 7) for i in range(1, 7) for a in (-A + .7, A - .7)]
    for a, o in c:
        p.append(part(b(a - .7, a + .7, o - .7, o + .7), 4.5, 26))
    # The roof: the soffit, the wide edge, the low parapet, the copper hips and the plant openings in them.
    p.append(part(b(-A - 3.4, A + 3.4, -O - 3.4, O + 3.4), 26, 27.7))
    p.append(part(b(-A + .4, A - .4, -O + .4, O - .4), 27.7, 28.3))
    p.append(part(b(-A + 1.5, A - 1.5, -O + 1.5, O - 1.5), 28.3, 31.3, 3, 'hipped'))
    for o0, o1 in ((-12, -3.5), (3, 10.5)):
        p.append(part(b(-5, 6, o0, o1), 28.3, 31.6))
    outline = [s.ring([(-85, -49.5), (71.3, -49.5), (71.3, -17), (79, -17), (79, 17), (71.3, 17), (71.3, 31), (-85, 31)])]
    # The entrance front: the broad roof on its columns, on the podium.
    mark = ['###########',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '###########']
    return {'o': outline, 'p': p, 'v': 288, 'g': mark}
