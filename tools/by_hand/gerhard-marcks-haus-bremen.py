"""Gerhard-Marcks-Haus, Am Wall 208, Bremen: one of the pair of gatehouses by Friedrich Moritz Stamm at the Ostertor, a white block under a hipped tiled roof
with a portico of six Doric columns to the street; behind it the flat-roofed exhibition wing with its saw-tooth and glass roofs, and beside it the small
pavilion that the museum shows art in. The twin across the street is the Wilhelm-Wagenfeld-Haus, not drawn.

Plan: OpenStreetMap way 244772287 with its parts and columns; roof lines from Bremen's open 20 cm aerial of 2023, whose picture of the roofs lies about
1 m to the north-west of that plan.
Heights are worked out from two street photographs, each fitted to the plan (Bing image search thumbnails); the two agree within 0.7 m and the mean is used:
eaves 6.8 m, ridge 10.7, columns to 5.1, cornice 6.6, top of the pediment 8.3. No measured heights could be read: the state's surface model is
served only as shading.
Estimated from an aerial photograph and the museum's own drawing of its plans (marcks.de): the exhibition wing, about 6.5 m with the saw-tooth roof to
7.6; the glazed bay at the back 5.6; the pavilion, eaves 2.9 and ridge 5. The ground falls to the moat at the back; the drawing stands on the street.

Frame: h.site(115.6, 53.0727, 8.81462): `along` runs east-south-east with the street, `out` south-south-west to the moat; the front is on the `-out` side.
"""


def draw(h):
    B = 115.6
    s = h.site(B, 53.0727, 8.81462)
    b, r = s.box, s.ring

    def slope(ring, lo, hi, falls):
        """A roof that falls towards the bearing given."""
        q = h.part(ring, lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(falls) % 360
        return q

    P = [
        # gatehouse, the wall behind the columns set back
        h.part(r([(-12.3, -9.9), (-3.8, -9.9), (-3.8, -8.1), (5.7, -8.1), (5.7, -10), (14.2, -10), (14.2, .6), (-12.2, .6)]), 0, 6.8),
        h.part(b(-12.6, 14.6, -10.3, 1), 6.8, 10.7, 3.9, 'hipped'),
        # portico: steps, architrave, pediment
        h.part(b(-5.2, 8.1, -13.1, -8.1), 0, .2),
        h.part(b(-4.6, 7.5, -12.5, -8.1), .2, .45),
        h.part(b(-4.2, 7.1, -12.1, -8.1), 5.1, 6.6),
        slope(b(-4.7, 1.45, -12.4, -6.6), 6.6, 8.3, B + 180),
        slope(b(1.45, 7.6, -12.4, -6.6), 6.6, 8.3, B),
        # exhibition wing
        h.part(b(-9, 11.8, .6, 3.5), 0, 6.6),
        h.part(b(-10, 13.5, 3.5, 16.2), 0, 6.5),
        h.part(b(-9.2, -5.4, 4.6, 15.2), 6.5, 7.2, .7, 'hipped'),
        h.part(b(8, 12.4, 4.6, 15.2), 6.5, 7.2, .7, 'hipped'),
        h.part(b(-4, 6.6, 4.4, 15.4), 6.5, 6.9),
        h.part(b(-6.6, 10.4, 16.2, 19.3), 0, 5.6),
        # pavilion
        h.part(b(28, 33.5, -9.6, -3.4), 0, 4.8, 1.9, 'gabled'),
        h.part(b(28, 33.5, -8.8, -4.2), 0, 2.9),
        slope(b(27.8, 33.7, -8.9, -6.5), 2.9, 5, B - 90),
        slope(b(27.8, 33.7, -6.5, -4.1), 2.9, 5, B + 90),
    ]
    for i in range(6):                                                          # columns
        P.append(h.part(s.circle(-3.65 + 2.045 * i, -11.55, .47, 16), .45, 5.1))
    for i in range(5):                                                          # saw-tooth roof
        P.append(slope(b(-3.4, 5.2, 4.8 + 2 * i, 6.8 + 2 * i), 6.9, 7.6, B + 90))
    house = [(-12.3, -9.9), (-4.6, -9.9), (-4.6, -12.5), (7.5, -12.5), (7.5, -10), (14.2, -10), (14.2, .6), (11.8, .6), (11.8, 3.5), (13.5, 3.5),
             (13.5, 16.2), (10.4, 16.2), (10.4, 19.3), (-6.6, 19.3), (-6.6, 16.2), (-10, 16.2), (-10, 3.5), (-9, 3.5), (-9, .6), (-12.2, .6)]
    return {
        'o': [r(house), b(28, 33.5, -9.6, -3.4)],
        'p': P,
        'v': 190,
        'g': ['...#####...',
              '.####.####.',
              '####...####',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '###.#.#.###',
              '#.#.#.#.#.#',
              '###########'],
    }
