"""Museum of Contemporary Art Detroit (MOCAD), the Julia Reyes Taubman Building, 4454 Woodward Avenue.

A long low single-storey block: a slightly taller front bay along Woodward Avenue, the halls behind under one flat roof,
with low parapets. The entrance is on the south side, facing the car park.

Plan: OpenStreetMap way 68935762, named for the museum, which the aerial confirms. Measured, above the Woodward
pavement (190.6 m above sea) in the open USGS laser survey of 2017: front bay 7.2 m with a 7.5 m parapet, halls 6.3 m
with a 6.7 m parapet. The survey lies about 1.5 m south-south-east of the map; the map is followed. Photographs of 2025
and 2026 show the same block after the renovation. The raised sign on the corner and the entrance sign are left out.

`along` runs east-north-east (bearing 61) from Woodward Avenue, `out` runs south-south-east, towards the car park.
"""


def draw(h):
    s = h.site(61, 42.3536953, -83.0615808)
    A, O, F, W = 28.7, 16.8, -20.0, .45
    P = []

    def box(a0, a1, o0, o1, lo, hi):
        P.append(h.part(s.box(a0, a1, o0, o1), lo, hi))

    box(-A, F, -O, O, 0, 7.2)
    box(-A, -A + W, -O, O, 7.2, 7.5)
    box(F, A, -O, O, 0, 6.3)
    box(F, A, -O, -O + W, 6.3, 6.7)
    box(F, A, O - W, O, 6.3, 6.7)
    box(A - W, A, -O + W, O - W, 6.3, 6.7)
    return {'o': [s.box(-A, A, -O, O)], 'p': P, 'v': 105,
            'g': ['####.......', '###########', '###########', '###########', '#.#.#.#.#.#', '#.#.#.#.#.#']}
