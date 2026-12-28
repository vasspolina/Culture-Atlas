"""National Museum in Kragujevac, Vuka Karadžića 1: the three houses that stand together on Milošev venac. The museum's others
(the old assembly, the small salon) are elsewhere and are not drawn.

In the middle the art gallery: a square concrete house of two storeys with its corners cut back, both storeys hung out over a
narrower foot, a broad eave with a steep metal edge, four square fields of rooflights and a small glass
lantern; an eight-sided porch on concrete posts at its north corner. North-west of it the Konak of Prince Mihailo, a plain
two-storey house under a gabled roof. South-east, on the street, Amidža's Konak: a vaulted ground floor, an upper floor
with a jettied bay at each end, a hipped roof that runs down over a timber porch on the park side, and a low wing.

Measured: the places from OpenStreetMap; its outlines are rough, so the sizes come from two dated Esri pictures that
lean opposite ways. Solved from photographs, two or three to a house: the gallery's eave 9.2 m and roof edge 10.2 m; Mihailo's Konak, eaves
8.6 m and ridge 14.2 m; Amidža's Konak, eaves 5.9 m, underside of the bays 2.5 m, ridge 10.0 m (0.8 m either way).
Each stands on its own ground at the front: the park is a metre or two above the street. Estimated: the lantern (one
photograph), the height of the rooflights, the storeys' lesser edges, the lean-to behind Mihailo's Konak and the wing's hipped end.

`along` runs north-east (bearing 46), `out` south-east, down to the street.
"""


def draw(h):
    s = h.site(46, 44.0095, 20.9113)
    ring, part = s.ring, h.part

    def box(x0, y0, x1, y1):
        return ring([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

    def face(pts, base, low, top, falls):    # a roof plane falling towards the compass bearing `falls`
        q = part(ring(pts), base, top, top - low, 'skillion')
        q[5] = falls
        return q

    # The gallery, a square turned four times about its middle; i: how far in from the eave.
    def gallery(i):
        q = [(-8.9 + i, -11.4 + i), (-.6 - i, -11.4 + i), (-.6 - i, -10.4 + i), (.6 + i, -10.4 + i), (.6 + i, -11.4 + i),
             (8.9 - i, -11.4 + i), (8.9 - i, -8.7 + i)]
        out = []
        for _ in range(4):
            out += [(-6.5 + x, 2.4 + y) for x, y in q]
            q = [(-y, x) for x, y in q]
        return ring(out)

    eave = gallery(0)
    p = [part(gallery(2.2), 0, .8), part(gallery(.6), .8, 1.7), part(gallery(1.3), 1.7, 4.1), part(gallery(.7), 4.1, 4.9),
         part(gallery(1.2), 4.9, 8.6), part(eave, 8.6, 9.3), part(gallery(.6), 9.3, 10.2)]
    p += [part(box(x - 3.1, y - 3.1, x + 3.1, y + 3.1), 10.2, 11.0) for x in (-11.2, -1.8) for y in (-2.3, 7.1)]
    p += [part(box(-7.9, 1.0, -5.1, 3.8), 10.2, 12.4), part(box(-7.9, 1.0, -5.1, 3.8), 12.4, 13.3, .9, 'pyramidal')]
    porch = ring([(-2.2, -14.4), (1.9, -14.4), (4.6, -12.2), (4.6, -8.9), (-4.6, -8.9), (-4.6, -12.2)])
    p += [part(porch, 0, .8), part(porch, 3.2, 3.8),
          part(ring([(-1.7, -13.2), (1.4, -13.2), (3.4, -11.6), (3.4, -9.0), (-3.4, -9.0), (-3.4, -11.6)]), 3.8, 4.7),
          part(box(4.6, -12.0, 5.5, -9.2), 0, .55), part(box(5.5, -12.0, 6.4, -9.2), 0, .3)]
    p += [part(box(x - .25, y - .25, x + .25, y + .25), .8, top) for x, y, top in
          ((1.6, -14.3, 4.2), (-1.9, -14.3, 4.2), (2.2, -10.9, 3.2), (-2.2, -10.9, 3.2))]

    # The Konak of Prince Mihailo.
    konak, lean = box(-1.1, -32, 17.8, -16), box(2.8, -36.8, 15.0, -32)
    p += [part(konak, 0, 8.6), part(box(-1.3, -32.5, 18.0, -15.5), 8.4, 14.2, 5.6, 'gabled'),
          face([(2.8, -36.8), (15.0, -36.8), (15.0, -32), (2.8, -32)], 0, 3.0, 4.4, 316),
          part(box(6.6, -16, 10.2, -14.2), 0, .7)]

    # Amidža's Konak: ground floor, upper floor with its bays, the porch on its stone base, the roof.
    a, b, c, d, r, t = (6.7, 47.0), (26.4, 47.0), (27.4, 30.6), (6.7, 30.6), (13.2, 38.6), (20.4, 38.6)
    low, up = box(7.7, 33.4, 25.0, 45.4), 2.5
    p += [part(low, 0, 5.9), part(box(7.6, 45.4, 12.7, 46.2), up, 5.9), part(box(19.6, 45.4, 25.1, 46.2), up, 5.9),
          part(ring([(11.4, 31.2), (26.8, 31.2), (26.8, 40.5), (25.0, 40.5), (25.0, 33.4), (11.4, 33.4)]), 0, 3.2),
          face([a, b, t, r], 5.6, 5.9, 10.0, 136), face([b, c, t], 5.6, 5.9, 10.0, 46), face([c, d, r, t], 5.6, 5.9, 10.0, 316),
          face([d, a, r], 5.6, 5.9, 10.0, 226)]
    p += [part(box(x - .15, y - .15, x + .15, y + .15), 3.2, 5.7) for x, y in
          ((26.6, 31.4), (22.8, 31.4), (19.0, 31.4), (15.2, 31.4), (26.6, 35.8), (26.6, 40.2))]
    # The wing towards the park.
    e, f, g, k = (5.2, 21.5), (11.9, 21.5), (8.55, 24.8), (8.55, 35.0)
    p += [part(box(5.9, 22.1, 11.3, 34.0), 0, 5.8), face([e, f, g], 5.6, 5.9, 7.8, 316),
          face([f, (11.9, 35.0), k, g], 5.6, 5.9, 7.8, 46), face([(5.2, 35.0), e, g, k], 5.6, 5.9, 7.8, 226)]
    wing = ring([(5.9, 22.1), (11.3, 22.1), (11.3, 31.2), (26.8, 31.2), (26.8, 40.5), (25.1, 40.5), (25.1, 46.2), (7.6, 46.2), (7.6, 34),
                 (5.9, 34)])
    # The gallery from the street: two storeys in two halves under a broad eave, the rooflights and the lantern.
    mark = ['.....#.....',
            '.####.####.',
            '###########',
            '.####.####.',
            '.####.####.',
            '...........',
            '.####.####.',
            '.####.####.',
            '..#######..']
    return {'o': [eave, porch, konak, lean, wing], 'p': p, 'v': 280, 'g': mark}
