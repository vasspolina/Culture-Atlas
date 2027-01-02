"""MAR, Museo Archeologico Regionale, Piazza Roncas 12, Aosta: the former Visitandine convent and Challant barracks, three tall storeys round a court,
with a shallow pediment over the gate, a wing coming forward on the right and a lower lean-to wing on the left.

Plan: OpenStreetMap. Heights: none was measured. The region's open laser survey exists, but its index of tiles asked for a sign-in, so it was not read. They are
read by eye from a nearly square-on photograph of the front (valledaostaglocal.it), scaled on the 26 m the map gives between the two wings: eaves about 15,
tip of the pediment about 18.9 above the square, good to a metre or so (the camera looks up, and the middle bay stands forward). The front has three tall
storeys; the right wing has a fourth row of small windows under the same eaves (lastampa.it).
Roofs: ridges and hips from five dated satellite pictures; the main ridges are taken level with the pediment.
Estimated: the lean-to wing, 14.3 where it meets the front falling to 10.6 (from its slope); the rear range as high as the front, as its roof runs on; no photograph of it was seen.
Left out: small low roofs at the north end of the court and the narrow lower house on the lane behind, which the map joins to the block: no photograph seen
shows them as the museum's.

Frame: h.site(160.2, 45.73872, 7.3164): `along` runs south-south-east along the front, `out` west-south-west over the square; the front faces `out`.
"""


def draw(h):
    s = h.site(160.2, 45.73872, 7.3164)
    E, R = 15, 18.9        # eaves and ridges
    corner = (21, 22.3)    # where the front's ridge turns into the south range's
    return {
        'o': [s.ring([(-21.7, 31.9), (-12, 32.4), (-11.9, 29.7), (14.1, 29.6), (14.1, 31.8), (28.6, 30), (27.4, 20.5), (26.1, 10.1), (23.5, -3.8), (19.6, -7.3),
                      (16.2, -7.2), (16, -11.6), (-.7, -14.1), (-15.8, -16.7), (-17.4, -7.4), (-7.1, -5.3), (-8.7, .1), (11.8, .6), (12.2, 14.8), (-19.6, 14.5)])],
        'p': [
            # the front and the south range: walls, then their roof planes
            h.part(s.ring([(-11.9, 29.7), (14.1, 29.6), (14.1, 31.8), (28.6, 30), (27.4, 20.5), (26.1, 10.1), (23.5, -3.8), (19.6, -7.3), (11.8, -7.2), (12.2, 14.8), (-11.9, 14.8)]), 0, E),
            s.slope(((-11.9, 29.7), (28.4, 29.9)), ((-11.9, 22.3), corner), E, R),
            s.slope(((-11.9, 14.8), (12.2, 14.8)), ((-11.9, 22.3), corner), E, R),
            s.slope(((28.5, 29.9), (26.1, 10.1)), (corner, (19.3, 10)), E, R),
            s.slope(((26.1, 10.1), (22.6, -4.6)), ((19.3, 10), (17.4, -4.6)), E, R),
            s.slope(((12.2, 14.8), (11.8, -4.6)), (corner, (17.4, -4.6)), E, R),
            h.part(s.ring([(-5.1, 30.1), (8.4, 30.1), (8.4, 22.3), (-5.1, 22.3)]), 0, E),                              # middle bay, a little forward
            h.part(s.ring([(1.65, 30.1), (8.4, 30.1), (8.4, 22.3), (1.65, 22.3)]), E, R, R - E, 'skillion')[:5] + [160.2, 0],     # its pediment roof
            h.part(s.ring([(-5.1, 30.1), (1.65, 30.1), (1.65, 22.3), (-5.1, 22.3)]), E, R, R - E, 'skillion')[:5] + [340.2, 0],
            h.part(s.ring([(-7.9, .1), (15.8, .7), (16, -11.6), (-7.2, -15.2)]), 0, R, R - E, 'gabled'),               # rear range
            h.part(s.ring([(-17.4, -7.4), (-7.1, -5.3), (-7.1, -15.2), (-15.8, -16.7)]), 0, R - .9, R - E - .9, 'gabled'),   # its north end
            s.slope(((-21.7, 31.9), (-19.6, 14.5)), ((-12, 32.4), (-11.9, 14.5)), 10.6, 14.3),                         # lean-to wing
            h.part(s.ring([(-21.7, 31.9), (-12, 32.4), (-11.9, 14.5), (-19.6, 14.5)]), 0, 10.6),
        ],
        'v': 70,
        'g': ['.....#.....',
              '...#####...',
              '.##########',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.....#.#',
              '#.#.###.#.#',
              '###.###.###'],
    }
