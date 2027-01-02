"""Musee departemental d'art moderne, collection Zervos (Maison Romain Rolland), 14 rue Saint-Etienne, Vezelay.

Romain Rolland's house, run back from the street to a terrace over the valley. On the street stands a low stone entrance pavilion with a
flat green copper roof on a band of glass; behind a small court comes the house, its hipped end to the street and its long roof, with
dormers, ending in a gable over the terrace. A glazed passage leads along the terrace to the gardener's house, used for temporary shows
(artsixmic.fr, josefapricoupenko.com): a low flat-roofed range with a small gabled upper floor. All stand on plot AB 270.

Sources: IGN LiDAR HD for every height and for the walls, the land register's plot, the mapped outline, the IGN aerial, and photographs
of the street front with its sign, of the terrace side and of the whole from the garden below (monumentum.fr, musees-bfc.fr,
josefapricoupenko.com, tourisme-yonne.com). Measured above the pavement at the door, which is level with the terrace: pavilion 3.2,
house eaves 7.8, ridge 11.4, stair tower 11.2, passage 3.4, gardener's house 3.6, 4.0 and 7.6 at its gable. Rougher: the
little roof at the corner of the passage (2.4 to 4.0) and the height where the tower's walls end (10.2), read from a photograph.
The garden below the terrace lies 5 m lower: the wall and the vaulted rooms under the terrace are not drawn. The stair tower stands on
the plot next door in the land register, but shares the house's roof. Left out: chimneys, balcony, signs.

`along` runs north-east along the street, `out` south-east from the street to the terrace, from the pin, which is beside the pavilion.
"""


def draw(h):
    s = h.site(45, 47.4638, 3.74329)
    L, M, R, F, K, B = -0.8, 3.6, 8.6, 4.3, 8.7, 23.7     # long walls and ridge; front eave, start of the ridge, gable
    # entrance pavilion
    p = [h.part(s.box(0.4, 7.7, -2.8, 1.5), 0, 3.2)]
    # the house: walls, hipped front, two long slopes
    p += [h.part(s.ring([(0, F), (R, F), (R, B), (L, B), (L, 10.7), (-0.3, 8)]), 0, 7.8)]

    def plane(ring, low, high, falls):
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    p += [plane([(-0.3, F), (R, F), (M, K), (L, K)], 7.8, 11.4, 315), plane([(R, F), (R, B), (M, B), (M, K)], 7.8, 11.4, 45),
          plane([(L, K), (M, K), (L, 12.9)], 7.8, 11.4, 135),
          s.slope([(L, K), (L, B)], [(M, K), (M, B)], 7.8, 11.4)]
    # stair tower at the inner corner
    p += [h.part(s.box(-3.6, -0.6, 7.5, 10.7), 0, 11.2, 1.0, 'pyramidal')]
    # dormers over the terrace
    for o in (13, 16.2, 19.6):
        p += [h.part(s.box(-0.4, 1.6, o - 0.6, o + 0.6), 7.8, 9.7)]
    # bay with a small roof, glazed passage, corner of the gardener's house
    p += [h.part(s.box(-2.3, L, 12.3, 15.7), 0, 3.2), s.slope([(-2.3, 12.3), (-2.3, 15.7)], [(L, 12.3), (L, 15.7)], 3.2, 4.5),
          h.part(s.box(-7.2, L, 11.1, 13.7), 0, 3.4),
          h.part(s.box(-11.4, -7.2, 13.7, 17.3), 0, 2.4), s.slope([(-7.2, 13.7), (-7.2, 17.3)], [(-11.4, 13.7), (-11.4, 17.3)], 2.4, 4.0)]
    # gardener's house
    p += [h.part(s.ring([(-21.1, 14), (-11.4, 14), (-11.4, 17.9), (-21.1, 17.9)]), 0, 4.0),
          s.slope([(-16, 14.1), (-16, 16.7)], [(-12.7, 14.1), (-12.7, 16.7)], 4.0, 5.0),
          s.slope([(-11.4, 14.1), (-11.4, 16.7)], [(-12.7, 14.1), (-12.7, 16.7)], 4.0, 5.0),
          h.part(s.box(-18.6, -11.4, 17.9, 25.3), 0, 3.6), h.part(s.box(-26.4, -18.6, 24.4, 25.3), 0, 3.3),
          h.part(s.box(-26.4, -18.6, 18.5, 24.4), 0, 5.0),
          s.slope([(-26.4, 18.5), (-18.6, 18.5)], [(-26.4, 21.5), (-18.6, 21.5)], 5.0, 7.6),
          s.slope([(-26.4, 24.4), (-18.6, 24.4)], [(-26.4, 21.5), (-18.6, 21.5)], 5.0, 7.6)]
    o = [s.box(0.4, 7.7, -2.8, 1.5),
         s.ring([(0, F), (R, F), (R, B), (L, B), (L, 15.7), (-2.3, 15.7), (-2.3, 13.7), (-7.2, 13.7), (-7.2, 17.3), (-11.4, 17.3), (-11.4, 25.3),
                 (-26.4, 25.3), (-26.4, 18.5), (-21.1, 18.5), (-21.1, 14), (-11.4, 14), (-11.4, 13.7), (-7.2, 13.7), (-7.2, 11.1), (L, 11.1),
                 (L, 10.7), (-3.6, 10.7), (-3.6, 7.5), (-0.3, 7.5)])]
    return {'o': o, 'p': p, 'v': 135, 'g': [
        '....###....',
        '...#####...',
        '..#######..',
        '..#.#.#.#..',
        '..#######..',
        '###########',
        '#.#.###.#.#',
        '####...####',
        '####...####',
        '####...####']}
