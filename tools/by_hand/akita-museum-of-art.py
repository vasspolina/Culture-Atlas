"""Akita Museum of Art, by Tadao Ando (2013): a tall blank concrete block on a plan made of triangles, over a low glass wing.

It is known from the small square on its south-east side, where a slanting concrete wall hangs over the recessed entrance and
meets the block's east end in a fold. On the north the block stands above a long one-storey glazed wing whose roof is a sheet of
water in front of the cafe. A triangular skylight sits in the roof.
Plan: OpenStreetMap, checked against the aerial of Japan's mapping agency, on which the tall roofs lean about 5 m west.
OpenStreetMap gives three storeys and no height. Heights are estimated from photographs (Discover Japan, Japan National Tourism
Organization): with the entrance storey at 4.2 m the block comes to 14.3 m, the wing to 5.2 m; the plant yard at the south-west
corner (7 m) was seen only from above. Left out: the glass canopies that tie the museum to its neighbours, the saw-tooth panes.
`along` runs with the north front (bearing 97, about east), `out` toward the south.
"""


def draw(h):
    s = h.site(97, 39.71742778, 140.1215)
    W, S0, S1, F, F2, E = (-21.8, -7.3), (-4.9, 24.4), (10.5, 24.8), (23.3, 4.2), (29.3, 4.2), (29.4, -7.3)

    def p3(pts, base, top):
        return h.part(s.ring(pts), base, top)

    p = [
        # The upper block; under it the entrance storey, set back on the square, and the cafe, set back over the water.
        p3([W, S0, S1, F, F2, E], 6.4, 14.3),
        p3([(-20.7, -5.2), S0, S1, F, F2, (29.4, -5.2)], 4.2, 6.4),
        p3([(-20.7, -5.2), S0, (8.9, 24.4), (21.5, 4.2), F2, (29.4, -5.2)], 0, 4.2),
        # The skylight.
        p3([(3, 1.2), (12, 17), (20.5, 1.2)], 14.3, 15),
        # The low wing: a glazed front under a flat roof, between end walls.
        p3([(-20.8, -18.2), (28.8, -18.2), (28.8, -5.2), (-20.8, -5.2)], 0, 4.6),
        p3([(-21.4, -19.5), (29.4, -19.5), (29.4, -5.2), (-21.4, -5.2)], 4.6, 5.2),
        p3([(-21.8, -20), (-21.2, -20), (-21.2, -7.3), (-21.8, -7.3)], 0, 5.8),
        # The plant yard.
        p3([(-23.1, 14.9), (-9.9, 14.9), S0, (-23.1, 24.1)], 0, 7),
    ]
    o = s.ring([(-21.8, -20), (29.4, -19.5), F2, F, S1, S0, (-23.1, 24.1), (-23.1, 14.9), (-9.9, 14.9), W])
    # From the square: the blank wall over its dark entrance, and the taller fold at the right.
    mark = ['##.........',
            '#######..#.',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '.......####',
            '.###.######',
            '.###.######']
    return {'o': [o], 'p': p, 'v': 305, 'g': mark}
