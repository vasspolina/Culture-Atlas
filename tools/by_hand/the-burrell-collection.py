"""The Burrell Collection, Pollok Country Park, Glasgow (Barry Gasson with John Meunier and Brit Andresen, competition
1971, built 1978-83; refurbished by John McAslan + Partners, reopened 2022). Pollok House, to the west, is a separate
building and is not drawn.

Sources: OpenStreetMap's outline of the building (way 24242323, named The Burrell Collection), which fits the aerial
photograph (Esri World Imagery) closely; that aerial view, for the roofs; the Historic Environment Scotland listing
(LB52002: a triangular main block, a gable-ended entrance block cutting into it on the southwest, a square glazed
projection on the southeast for the cafe, three pitched roofs at the north wallhead and long north-south skylights);
and photographs on Wikimedia Commons ("2002-03-Glasgow-Burrell-Collection.jpg", "Entrance wing to Burrell Collection
- geograph.org.uk - 252175.jpg", "Front elevation - the Burrell Collection - Glasgow - geograph.org.uk - 4113822.jpg",
"Burrell Collection 01/02/03.JPG", "Burrell Collection roof - geograph.org.uk - 4863831.jpg", "Windows of the
Burrell - geograph.org.uk - 4113876.jpg"). The plan is published only as the outline; every height is estimated from
the photographs (people at the entrance arch for scale): the pink sandstone entrance gable about 9 m to the eaves and
15 m to the ridge; the long glazed lean-to skirts on the south and round the cafe, sloping glass from about 3-4.5 m to
7 m; the upper storey of the south range to 10.5 m; the flat roof of the triangle about 9 m with low stainless
skylight ridges; the glazed roof over the courtyard to 12 m. The glass wall to the woods on the north (the diagonal
side) was not seen from outside in any photograph used; it is drawn as the triangle's full height.

`along` runs due north and `out` due east from the pin (which stands on the building, over the courtyard); so below,
P(e, n) and box(n0, n1, e0, e1) are in metres east and north of the pin. The west wall is at e = -45, the east wall at
e = 42.5, the diagonal north wall runs from (-45, 13) to (42.6, 55.8), the entrance gable faces south at n = -54.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def box(n0, n1, e0, e1):
        return s.box(n0, n1, e0, e1)

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def diag(e):            # n of the north wall at e
        return 13.0 + (e + 45.0) * (42.8 / 87.6)

    p = []
    # The entrance block: pink sandstone, gable-ended to the south with the arch in it, a steep stainless roof.
    p.append(part(box(-54.0, -8.0, -45.0, -31.0), 0, 15.0, 6.0, 'gabled'))
    # North of it the west range runs on, a little lower, to the corner of the triangle.
    p.append(part(box(-21.0, 12.5, -45.0, -35.0), 0, 11.5, 3.5, 'gabled'))
    # The triangle: galleries under a flat roof, the glass wall to the woods along the diagonal.
    p.append(part(ring([(-45.0, 9.0), (-45.0, 13.0), (42.6, 55.8), (42.4, 9.0)]), 0, 9.0))
    # Its long north-south skylights and the pitched stainless roof along the east range.
    for e0, e1 in ((-6.0, -2.0), (13.0, 17.0)):
        p.append(part(box(9.0, diag(e1) - 2.0, e0, e1), 9.0, 10.5, 1.5, 'gabled'))
    p.append(part(box(9.0, diag(42.4) - 4.0, 34.0, 42.4), 9.0, 11.0, 2.0, 'gabled'))
    # The band across the middle: reception and the courtyard under a glazed roof, the Hutton Castle rooms round it.
    p.append(part(box(-8.0, 9.0, -35.0, 42.4), 0, 12.0, 3.0, 'hipped'))
    # The south range: an upper storey of clerestory glass above the galleries.
    p.append(part(box(-20.0, -8.0, -31.0, 42.4), 0, 10.5))
    # In front of it the long glazed lean-to on a sandstone plinth, hipped at its ends (its back slope is hidden).
    p.append(part(box(-25.0, -13.0, -31.0, 21.0), 0, 7.5, 3.0, 'hipped'))
    # The cafe on the southeast: sloping glass on two sides, meeting at a hip on the corner, down to the lawn.
    p.append(part(box(-27.6, -13.6, 19.8, 47.6), 0, 7.0, 4.0, 'hipped'))
    p.append(part(box(-27.6, 3.0, 33.6, 47.6), 0, 7.0, 4.0, 'hipped'))

    # The ground the building covers, as OpenStreetMap outlines it (metres east and north of the pin).
    outline = [(42.6, 55.8), (42.3, 3.1), (47.6, -2.9), (47.4, -27.6), (19.8, -27.6), (19.9, -24.4), (-11.9, -25.0),
               (-14.2, -25.0), (-14.1, -21.3), (-31.1, -21.2), (-31.0, -53.8), (-45.3, -54.1), (-44.6, -31.4),
               (-44.9, 12.9)]
    o = ring(outline)
    # Its mark: the view from the south lawn, the entrance gable at the left, the stepped glass ranges to the right.
    mark = ['.#.........',
            '###........',
            '###..#####.',
            '###.#######',
            '###########',
            '###.#.#.#.#',
            '###########']
    # Seen from the south lawn, as in most photographs: the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
