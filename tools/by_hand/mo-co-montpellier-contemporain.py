"""MO.CO. Montpellier Contemporain (Hotel des Collections), 13 rue de la Republique, Montpellier.

The former Hotel de Montcalm, a town house between its garden and its court, with low wings at both ends, and beside the court a hall:
a stone wall as high as the ground floor with a translucent box standing behind it. OpenStreetMap names the whole for the museum (way
75278752). The architect's own plans (pca-stream.com) show which wings belong to it: the house, the end wings, the hall and the thin
wing along the far side of the court. Fitted out by PCA-Stream, Philippe Chiambaretta (pca-stream.com).

Sources: IGN LiDAR HD for every height and for the walls, the mapped outline, the IGN aerial, the architect's plans, and photographs
of the garden front, the court front and the hall (nationalgeographic.com.es, ideat.fr, france.fr, danpal.com). Measured above the
court: house 13.0 at the wall top, 14.6 at the ridge; end wings 6.2 to 8.2; hall wall 5.5, box 11.5; thin wing 6.2; glass porch on the
garden 4.4; canopy on the court 4.9 falling to 4.2. Nothing is estimated but the thickness of the canopy.
Left out: the apartment houses on the street, the restaurant's sunshades, the fountain and garden.

`along` runs north-east from the garden to the court, `out` south-east along the garden front, from the pin, which is in the house.
"""


def draw(h):
    s = h.site(27.3, 43.6063, 3.87898)
    # the house: low hipped roof behind its wall top
    p = [h.part(s.box(-4.9, 7.8, -13.9, 15.2), 0, 13.0),
         h.part(s.box(-4.6, 7.5, -13.6, 14.9), 13.0, 14.6, 1.6, 'hipped')]
    # north-west wing, two slopes
    A, B, C, D, E, F = (-6.2, -13.9), (0.7, -13.9), (8.2, -13.9), (-4.6, -24.4), (0.7, -25.1), (8.2, -26.0)
    west = h.part(s.ring([A, B, E, D]), 6.1, 7.9, 1.8, 'skillion')
    west[5] = 207.3
    p += [h.part(s.ring([A, C, F, D]), 0, 6.1), west, s.slope([C, F], [B, E], 6.1, 7.9)]
    # south-east wing, its roof rising to the court, and its link along the hall
    p += [h.part(s.box(-6.1, 8.4, 15.2, 23.4), 0, 6.2), s.slope([(-6.1, 15.2), (-6.1, 23.4)], [(1.6, 15.2), (1.6, 23.4)], 6.2, 8.0),
          h.part(s.box(1.6, 8.4, 15.2, 23.4), 6.2, 8.1), h.part(s.box(4.7, 8.2, 23.4, 32.6), 0, 8.2)]
    # the hall: its outer wall and terrace, and the box
    p += [h.part(s.box(8.2, 37.5, 13.1, 35.4), 0, 5.5), h.part(s.box(7.8, 35.4, 17.0, 33.1), 5.5, 11.5)]
    # thin wing along the court's far side
    p += [h.part(s.box(8.2, 37.6, -17.8, -13.9), 0, 6.2)]
    # glass porch on the garden, canopy on the court
    p += [h.part(s.box(-10.1, -4.9, -2.2, 3.7), 0, 4.4)]
    q = s.slope([(11.8, -2.4), (11.8, 3.1)], [(7.8, -2.4), (7.8, 3.1)], 4.2, 4.9)
    p += [h.part(s.box(7.8, 11.8, -2.4, 3.1), 4.0, 4.2), q]
    o = [s.ring([(-4.9, 15.2), (-6.1, 15.2), (-6.1, 23.4), (4.7, 23.4), (4.7, 32.6), (8.2, 32.6), (8.2, 35.4), (37.5, 35.4), (37.5, 13.1),
                 (7.8, 13.1), (7.8, -13.9), (37.6, -13.9), (37.6, -17.8), (8.2, -17.8), F, D, A, (-4.9, -13.9)])]
    return {'o': o, 'p': p, 'v': 27, 'g': [
        '..#######..',
        '..#######..',
        '..#.#.#.#..',
        '..#######..',
        '###########',
        '#.#.#.#.#.#',
        '#####.#####']}
