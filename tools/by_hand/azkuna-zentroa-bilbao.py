"""Azkuna Zentroa, formerly the Alhóndiga, Plaza Arriquíbar 4, Bilbao (Ricardo Bastida, wine warehouse, 1905-1909;
gutted and rebuilt inside the kept facades by Philippe Starck, 2001-2010).

The building fills a whole block of the Ensanche: Urquijo to the north, Recalde to the east, Fernández del Campo to the
south, Iparraguirre to the west, with its entrance front on the cut-off northeast corner over Plaza Arriquíbar. The
ground it covers is OpenStreetMap's outline (way 96337695, "Azkuna Zentroa"), which is about 103 m by 90 m and right
against the satellite picture, except that it bows the entrance front in between the turrets. Sources:
Wikimedia Commons views of the entrance front ("Alhóndiga Bilbao 2024.jpg", "Alhóndiga Bilbao (Azkuna Zentroa).jpg",
"Alhondiga Bilbao - panoramio.jpg"), the north tower beside Plaza Bizkaia, the south side seen along its length
("Bilbao - Azkuna Zentroa (29052550460).jpg"), and Esri satellite imagery for the plan of the roofs. The Spanish
Wikipedia article and press pieces on the sports centre give the corner turrets, the three four-storey blocks inside
and the pool with its sun terrace on the top floor, but no heights.

What stands: Bastida's three-storey facade all round (arcaded stone ground floor, a brick band with round windows, a
stone upper floor), about 14 m, with two round turrets at the ends of the entrance front: corbelled out above the
ground floor, a columned drum, a slate dome, a lantern and a spire, about 25 m. Above and behind the old facade
Starck's additions are set back: a glazed storey behind the entrance front (the pool floor, the sign on its roof),
about 18.5 m; to the west the tall block over the cubes, black on the north and brick with arched windows on the south,
about 25 m, its roof covered in square skylights with a glazed strip across it; in the southeast corner an open
terrace at the old roof's level, ringed by lower brick wings; low roof boxes behind the west facade. Every height is
estimated from the photographs, scaled from the 31 m entrance front and the storeys; the plan of the additions is read
off the satellite picture to within a few metres. `along` runs east along the Urquijo side (bearing 107); `out` runs
square to it, southward, toward Fernández del Campo; the pin is at 0, 0, inside the block.
"""

OUTLINE = [(-2.9366385, 43.2592568), (-2.9366955, 43.2592346), (-2.9378197, 43.2594828), (-2.9378473, 43.2595249),
           (-2.937557, 43.2602338), (-2.9375021, 43.2602562), (-2.9365899, 43.2600546), (-2.9365518, 43.2600213),
           (-2.9365423, 43.259991), (-2.936527, 43.2599421), (-2.9365005, 43.2599075), (-2.9364625, 43.2598724),
           (-2.9364288, 43.2598482), (-2.9364153, 43.2598032), (-2.9365038, 43.2595865)]


def draw(h):
    s = h.site(107)
    part = h.part
    o = [[round(x, 7), round(y, 7)] for x, y in OUTLINE]
    o = o + [o[0]]
    p = []
    # Bastida's block: the kept facades all round, the old roof line at about 14 m. The mapped outline bows in between
    # the turrets; the photographs show the entrance front straight, just behind the turrets' middles.
    p.append(part(s.ring([(-51.5, -47.0), (-48.0, -50.7), (29.3, -50.8), (30.3, -47.6), (47.8, -29.4), (51.0, -28.2),
                          (51.2, -3.0), (51.5, 35.3), (47.8, 39.0), (-47.4, 39.2), (-50.9, 35.4)]), 0, 14.0))
    # The two turrets at the ends of the entrance front, corbelled out above the arcade.
    for a, b in ((31.4, -48.6), (48.9, -30.4)):
        p.append(part(s.circle(a, b, 3.6, 20), 4.5, 14.8))
        p.append(part(s.circle(a, b, 3.2, 20), 14.8, 18.2))
        p.append(part(s.circle(a, b, 3.2, 20), 18.2, 21.6, 3.4, 'dome'))
        p.append(part(s.circle(a, b, 0.9, 12), 21.6, 23.6, 1.0, 'cone'))
        p.append(part(s.circle(a, b, 0.25, 8), 23.6, 25.5, 1.9, 'pyramidal'))
    # The glazed storey behind the entrance front: the pool floor, set back from the old facade.
    p.append(part(s.ring([(4, -47.0), (28, -47.0), (40.5, -32.0), (40.5, -6.0), (4, -6.0)]), 14.0, 18.5))
    # The tall block over the cubes, with the glazed strip across its roof.
    p.append(part(s.box(-33, 4, -41, -18), 14.0, 25.0))
    p.append(part(s.box(-33, 5, -18, -13), 14.0, 23.0))
    p.append(part(s.box(-35, 6, -13, 31), 14.0, 25.0))
    # The southeast terrace, open at the old roof's level, and the brick wings round it.
    p.append(part(s.box(6, 10, -6, 19), 14.0, 18.5))
    p.append(part(s.box(37, 41.5, -6, 32), 14.0, 18.5))
    p.append(part(s.box(6, 41.5, 19, 32), 14.0, 20.5))
    # Low roof boxes behind the west facade.
    for a0, a1, b0, b1 in ((-47.5, -40.5, -33.7, -21.0), (-47.8, -40.5, -16.0, -6.6), (-48.5, -39.5, 9.0, 25.0)):
        p.append(part(s.box(a0, a1, b0, b1), 14.0, 17.0))
    # Its mark: the entrance front, two domed turrets either side of the four arches.
    mark = ['.#.......#.',
            '###.....###',
            '###.....###',
            '###########',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # The entrance front faces east-northeast over Plaza Arriquíbar: the camera looks back at it, west-southwest.
    return {'o': [o], 'p': p, 'v': 243, 'g': mark}
