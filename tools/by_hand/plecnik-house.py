"""Plecnik House, Karunova ulica 4-6, Trnovo, Ljubljana (two older suburban houses, bought by Joze Plecnik from 1915;
his cylindrical annex 1923 to 1925 on the garden side; winter garden 1928 to 1929 on the south; renovated 2013 to 2015).

OpenStreetMap maps the house as one footprint from the land survey (way 178573747, GURS geometry, no heights); the
satellite view (Esri World Imagery) fits it: tiled hipped roofs along the street, grey low roofs over the garden wing.
Photographs on Wikimedia Commons ("Main tower (48632300047).jpg", "Plecnikova hisa vrt.jpg", "Plecnik House 1.jpg",
"La maison de Joze Plecnik (Ljubljana) (9375937247).jpg") show: a row of single-storey houses under steep tiled hipped
roofs on the street; at the back the round two-storey tower under a square, shallow roof with deep timber eaves; beside
it a two-storey wing with a balcony; on the south a low glazed winter garden with columns. Published: two storeys in the
tower, its west (garden) side, the winter garden on the south. Estimated from the photographs: every height (street
eaves 3.6 m, ridges about 8 m; tower eaves 7.6 m, roof 9.2 m; wing 7.0 m; winter garden 3.6 m), the tower's width
(6.4 m) and its place in the northwest corner of the garden wing, and the winter garden's footprint, which the survey
outline leaves out (taken from the low roof the satellite view shows south of the wing).
The frame: `along` runs north, `out` runs east, from the pin; Karunova ulica runs along out = 25, the garden lies west.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):            # points as (east, north) metres
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The street row (Karunova 4 and 6): single storey, steep tiled hipped roof.
    p.append(part(ring([(13.0, -12.4), (23.9, -11.8), (22.9, -3.2), (22.5, 13.1), (13.0, 12.7)]), 0, 8.0, 4.4, 'hipped'))
    # The range along the north, joining the street row to the garden wing.
    p.append(part(ring([(-1.7, 6.0), (18.2, 6.0), (18.2, 14.5), (-1.7, 13.6)]), 0, 7.0, 3.6, 'hipped'))
    # Low back rooms behind the street row, south of the little court.
    p.append(part(ring([(9.5, -10.7), (13.2, -10.7), (13.2, -3.3), (9.5, -3.4)]), 0, 5.2, 1.8, 'hipped'))
    p.append(part(ring([(5.0, -14.2), (13.2, -13.0), (13.2, -10.7), (4.8, -11.3)]), 0, 5.0, 1.8, 'hipped'))
    # The garden wing: two storeys under a shallow, nearly flat roof.
    p.append(part(ring([(-5.4, -8.4), (5.7, -7.8), (6.0, 6.0), (-1.6, 6.0), (-1.6, -0.6), (-5.6, -0.6)]), 0, 7.0))
    # Its chimney, at the south end of the garden front.
    p.append(part(ring([(-4.6, -7.6), (-3.6, -7.6), (-3.6, -6.6), (-4.6, -6.6)]), 7.0, 9.0))
    # Plecnik's round tower in the northwest corner, and its square roof with deep eaves.
    p.append(part(s.circle(2.6, -2.9, 3.2), 0, 7.6))
    p.append(part(ring([(-7.1, -1.5), (1.3, -1.5), (1.3, 6.8), (-7.1, 6.8)]), 7.4, 9.2, 1.4, 'hipped'))
    # The winter garden: a low glazed room with columns along the south side of the wing.
    p.append(part(ring([(-5.0, -11.0), (5.0, -11.0), (5.0, -8.2), (-5.0, -8.2)]), 0, 3.6))

    outline = [(-6.1, 6.0), (-1.6, 6.0), (-1.7, 13.6), (18.2, 14.5), (18.3, 12.9), (22.5, 13.1), (22.9, -3.2), (23.3, -3.1),
               (23.9, -11.8), (17.0, -12.2), (14.8, -12.4), (12.4, -13.0), (10.7, -13.5), (5.0, -14.2), (4.8, -11.3),
               (9.6, -10.7), (9.5, -3.4), (13.0, -3.3), (12.9, 2.5), (6.0, 2.3), (6.1, -3.9), (5.6, -3.9), (5.7, -7.8),
               (-5.2, -8.4), (-5.5, -3.8), (-4.4, -3.7), (-4.4, -2.4), (-6.0, -2.4)]
    o = [ring(outline), ring([(-5.0, -11.0), (5.0, -11.0), (5.0, -8.4), (-5.0, -8.4)])]
    # Its mark: the round tower under its broad flat roof, the wing beside it, the low winter garden.
    mark = ['#######....',
            '.#####.....',
            '.#####.####',
            '.##.##.#..#',
            '.#####.####',
            '.#####.####',
            '.##.##.#.##',
            '.#####.####']
    # Seen from the garden, looking east at the tower and the winter garden.
    return {'o': o, 'p': p, 'v': 90, 'g': mark}
