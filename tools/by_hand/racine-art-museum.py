"""Racine Art Museum, 441 Main Street, Racine, Wisconsin.

A building on the corner of Main Street and 5th Street wrapped in translucent panels, by Brininstool and Lynch (named
in VirtualGlobetrotting's listing of it). It reads as plain flat-topped boxes: a
taller one on the corner, a long lower bar behind it running east down the slope toward the lake, and a second wrapped
box at the east end. The Main Street front is one wall at the height of the corner box.

Sources: the 2017 laser survey of Racine County (USGS 3DEP): every height and wall line, above the Main Street pavement
(189.2 m above sea; the ground falls 4 m to the east end). OpenStreetMap way 350408465 (named for the museum) agrees, but
the survey puts the 5th Street wall 1.5 m further south, drawn so. Esri aerial. Photographs of the corner and of the
5th Street side (Shepherd Express, Tourist Landmarks, Wisconsin Public Radio, Liska, Chicago Gallery News), tied by the
banners lettered RAM on the Main Street front.
Measured: corner box and Main Street front 16.6; bar 13.1; east box 13.9 at its parapet.
Left out: the walled sculpture court on 5th Street, roof machinery, the recessed shop fronts.

`along` runs east (bearing 81.4) from the pin, away from Main Street; `out` runs south toward 5th Street.
"""


def draw(h):
    s = h.site(81.4)
    W, N, E = -22, -12.9, 31.8
    p = [h.part(s.box(W, 9.6, 2.6, 16.5), 0, 16.6),
         h.part(s.box(W, W + 1.5, N, 2.6), 0, 16.6),
         h.part(s.box(W + 1.5, 20, N, 2.6), 0, 13.1),
         h.part(s.box(20, E, N, 5.8), 0, 13.9)]
    o = [(W, N), (E, N), (E, 5.8), (20, 5.8), (20, 2.6), (9.6, 2.6), (9.6, 16.5), (W, 16.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 40, 'g': [
        '###########',
        '#.........#',
        '#..#.#.#..#',
        '#..#.#.#..#',
        '#..#.#.#..#',
        '#.........#',
        '###########',
        '#.#.#.#.#.#']}
