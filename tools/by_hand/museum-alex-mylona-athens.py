"""MOMus - Museum Alex Mylona, 5 Agion Asomaton Square, Athens: a narrow three-storey town house between two low neighbours, with a
heavy cornice and parapet on the square, roof terraces that step up behind it, and a round stair turret at the back.

Plan: OpenStreetMap's outline (way 449650393), checked against Esri's aerial, whose picture leans about 4 m to the north-east at
roof height. Heights: solved from three photographs together (the front, and two views of the south-west corner), scaled by the
11.0 m front: cornice 13.4 m, wall tops 14.6, 15.2, 15.6, 16.3 and 17.0 stepping back at 2.3, 2.9, 4.6 and 8.8 m; good to about 0.3 m.
A photograph of the side wall shows the same steps.
Estimated: the turret's place and size (from the same photographs, less surely), and that each step of the side wall runs the full
width of the roof. Terraces are drawn solid up to their parapets.
Left out: balconies, pilasters, the piers on the parapet, railings, the sculptures on the terrace.

`along` runs north-east along the front, `out` south-east, away from the square; 0, 0 is the front's south-west corner.
"""


def draw(h):
    s = h.site(52.4, 37.977758, 23.721509)
    W = 11.0
    # the side walls lean 5 degrees with the plot; the part behind 9.4 m is only half as wide
    def left(o):
        return -.115 * o

    def right(o):
        return W - .1 * o

    def slab(o0, o1, top, w=None):
        return h.part(s.ring([(left(o0), o0), (w or right(o0), o0), (w or right(o1), o1), (left(o1), o1)]), 0, top)
    p = [slab(0, 2.3, 14.6), slab(2.3, 2.9, 15.2), slab(2.9, 4.6, 15.6), slab(4.6, 8.8, 16.3), slab(8.8, 9.4, 17.0), slab(9.4, 13.3, 17.0, 5.6),
         h.part(s.box(-.2, W + .2, -.6, 0), 13.1, 13.4)]
    T = (3.3, 10.6)
    p += [h.part(s.circle(*T, 1.15), 17.0, 18.9), h.part(s.circle(*T, 1.45), 18.9, 19.3), h.part(s.circle(*T, .95), 19.3, 19.7)]
    o = [(0, 0), (W, 0), (right(9.4), 9.4), (5.6, 9.4), (5.6, 13.3), (left(13.3), 13.3)]
    return {'o': [s.ring(o)], 'p': p, 'v': 110,
            'g': ['......###',
                  '.......#.',
                  '....#####',
                  '..#######',
                  '#########',
                  '#.#.#.#.#',
                  '#########',
                  '#.#.#.#.#',
                  '#########',
                  '#.#.#.#.#']}
