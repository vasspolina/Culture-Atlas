"""MUŻA, Auberge d'Italie, Merchants Street, Valletta: the Italian knights' inn (1574, OpenStreetMap), a square block round one court, with a high range
on Merchants Street and low ranges, used as roof terraces, on the other sides. The museum has the whole block except St Catherine's church at its corner.

Plan and heights: the ground plan and the section across the court published by Matthew James Mercieca design architects (mjmda.eu), scaled by the 49.3 m
length of the front in OpenStreetMap (way 33506206, which holds only the front range; the depth, 43.4 m, agrees with the ways behind it). The section
gives 19.1 m for the wall on Merchants Street, whose cornice is level in the photographs, 20.1 m for the hall roof behind it, 16.7 m for the north-east range and 12.4 m for the low ranges; the Maltese
government's building set (in EUBUCCO) has 12.5 m for the block. Seen on photographs of the front, the corners and the court, and on an air photograph.
Estimated: that the heights drawn in the project were built as drawn. A tilt-corrected reading of the front photograph gives 20 to 22 m for the front.
Left out: the church, solar panels, the roof kiosks of the project, the buttress and the steps on the square, the well-head arch in the court.

`along` runs north-east (bearing 52.2) with the Merchants Street front from its south corner, `out` south-east to the street; the front stands at out 0.
"""


def draw(h):
    s = h.site(52.2, 35.896241, 14.5112)
    b, part = s.box, h.part
    L, W = 49.3, -43.4
    a0, a1, o0, o1 = 16.6, 32.7, -31.3, -14.2      # the court
    p = [part(b(0, L, o1, 0), 0, 19.1), part(b(1, 37.2, o1, -1), 19.1, 20.1),      # Merchants Street
         part(b(37.2, L, W, o1), 0, 16.7),                                        # north-east range
         part(b(a1, 37.2, W, o1), 0, 12.4),
         part(b(0, a0, W, o1), 0, 12.4), part(b(a0, a1, W, o0), 0, 12.4)]         # south-west and north-west ranges
    return {'o': [b(0, L, W, 0), b(a0, a1, o0, o1)], 'p': p, 'v': 350,
            'g': ['###########',
                  '#.#.###.#.#',
                  '###########',
                  '#.#.###.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#####.#####',
                  '#####.#####']}
