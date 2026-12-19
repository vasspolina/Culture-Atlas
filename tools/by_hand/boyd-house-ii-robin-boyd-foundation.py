"""Boyd House II (Walsh Street House), 290 Walsh Street, South Yarra (Robin Boyd, designed 1958, lived in from 1959).

A narrow brick house on a lot of 40 by 126 feet (12.2 by 38.4 m): a two-storey block for the parents at the street, a
glazed courtyard, and a one-storey block for the children at the lane behind, all under one roof of felt on timber
decking slung on steel cables between a frame at the front and one at the back. The roof sags from the street front
down to the rear wall, and an opening in it lights the courtyard.

Sources: the plans, section and axonometric drawing on Wikipedia's "Walsh Street House" (Commons files
Boyd_House_II_img_plans2.jpg, Boyd_House_II_section.jpg, Boyd_House_II_img_3ddwg.jpg); the article's text (two storeys
at the front, one at the back, draped roof on cables); OpenStreetMap way 626303744 (290-292 Walsh Street, a Vicmap
footprint of 28.0 by 8.6 m). The footprint is right: the plan, scaled to the published lot, gives the house 28.1 m long
and 8.2 m wide, set back 5.3 m from the street. Published: the lot size and the storey counts. Estimated from the
drawings, scaled to the 28 m footprint: the front block 8.4 m deep, the courtyard 11.7 m, the rear block 7.9 m; the roof
7.4 m above the ground floor at the street front, 5.4 m at the back of the front block, about 4.3 m over the middle of
the courtyard and 3.6 m at the rear wall, lowest (3.5 m) near the back; the opening about 7 by 3.6 m. The curve is
drawn as slices 1.4 m deep. The fall of the ground (the street a little above the ground floor, a lower level under the
rear bedrooms) is left out; every part stands on 0.

`along` runs from the street front east to the lane, with the house's long side walls (bearing 99); `out` runs south
across the lot from the north wall. The origin is the house's north-west corner on the street front.
"""


def draw(h):
    s = h.site(99, -37.8312169, 144.9863104)
    part = h.part
    L, W = 28.0, 8.6
    front, court = 8.4, 20.1          # the back of the front block, the back of the courtyard

    # The roof's sag, read off the section: (along, height above the ground floor).
    sag = [(0.0, 7.4), (1.4, 7.1), (4.0, 6.3), (8.4, 5.4), (11.0, 4.9), (14.0, 4.3), (17.0, 3.95),
           (20.1, 3.75), (23.0, 3.6), (24.8, 3.5), (28.0, 3.6)]

    def roof(a):
        for (a0, z0), (a1, z1) in zip(sag, sag[1:]):
            if a0 <= a <= a1:
                return round(z0 + (z1 - z0) * (a - a0) / (a1 - a0), 2)
        return sag[-1][1]

    # The opening over the courtyard: along 11.2 to 18.2, out 2.5 to 6.1.
    hole_a, hole_o = (11.2, 18.2), (2.5, 6.1)
    p = []
    n = 20
    for i in range(n):
        a0, a1 = L * i / n, L * (i + 1) / n
        z = roof(a0) if i == 0 else roof((a0 + a1) / 2)   # the front slice carries the street wall's full height
        if a0 >= hole_a[0] - 1e-6 and a1 <= hole_a[1] + 1e-6:
            # Under the opening: only the roof's two side strips and the glazed walls beneath them.
            p.append(part(s.box(a0, a1, 0, hole_o[0]), 0, z))
            p.append(part(s.box(a0, a1, hole_o[1], W), 0, z))
        else:
            p.append(part(s.box(a0, a1, 0, W), 0, z))

    # The ground the house covers: OpenStreetMap's footprint.
    o = s.box(0, L, 0, W)
    # Its mark: the house from the side, the roof sagging from the tall street front down to the low rear block.
    heights = [11, 10, 9, 8, 7, 7, 6, 6, 5, 5, 5]
    mark = [''.join('#' if hgt >= r else '.' for hgt in heights) for r in range(11, 0, -1)]
    # The street front with the north side wall beside it: the camera looks south-east from Walsh Street,
    # so the sag of the roof shows along the side.
    return {'o': [o], 'p': p, 'v': 140, 'g': mark}
