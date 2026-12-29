"""Samuel P. Harn Museum of Art, 3259 Hull Road, University of Florida, Gainesville.

A spread of low windowless blocks in line behind a round hall, whose flat roof carries a three-sided glass pyramid. A glass
barrel vault marks the entrance on the south-east, between the galleries and a turned block to its south; west of it a
large hall has one sloping roof, and a taller block (the Asian art wing) closes the west end.

Sources: the 2018 laser survey of peninsular Florida (USGS 3DEP): every height and nearly every wall line, above the
entrance terrace (27.5 m above sea; the ground falls about 3 m to the west and north). OpenStreetMap relation 11797936
agrees with it to under 1 m, so the drawing is not moved. Esri aerial (the pyramid's three-sided base); photographs of the
entrance (Visit Gainesville, Shutterstock, Harn Museum). The gallery work of 2025-26 is inside the building
(Mainstreet Daily News, 13 Feb 2026).
Measured: round hall 8.8, pyramid 16.5, barrel vault 10.2, long galleries 6.1 with a glazed roof of 9.7 over the middle,
sloping hall 12.6 falling to 8.0, west block 12.4, south block 6.5, east block 4.5.
Estimated: the springing of the barrel vault (7.8); no photograph found shows the west block, so its shape is the survey's.
Left out: garden walls, terraces and pools, the entrance pylons, roof machinery, the low parapets.

`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 29.6369, -82.37)
    p = []

    def box(a0, a1, o0, o1, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top))

    def poly(pts, top, roof=0, shape='', base=0, falls=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        if falls is not None:
            q[5] = falls
        p.append(q)

    # west block and its lower ends
    box(-81.9, -66.6, -45, -5, 12.4)
    box(-66.6, -65, -40.2, -19.5, 11.5)
    box(-85.3, -81.9, -45, -33.3, 12.4)
    box(-85.3, -81.9, -15.5, -5, 12.4)
    box(-78.3, -66.6, -48.3, -45, 10.8)
    box(-78.3, -66.6, -5, -1, 10.8)
    # link to the galleries
    box(-66.6, -60.2, -34.6, -15, 7.1)
    poly([(-60.2, -34.6), (-56.6, -34.6), (-51.6, -29.4), (-51.6, -20.2), (-56.6, -15), (-60.2, -15)], 6.1)
    # galleries either side of a higher middle, with turned corners
    poly([(-52.6, -47.2), (-38.8, -47.2), (-38.8, -45), (-29.8, -45), (-29.8, -47.2), (-15.8, -47.2), (-15.8, -34), (-52.6, -34)], 6.1)
    box(-38.8, -29.8, -47.2, -45, 3.8)
    poly([(-56.6, -33), (-52.4, -37.6), (-49.4, -34), (-20.8, -34), (-16.2, -38.2), (-12.4, -34.6), (-12.4, -14.4), (-16.2, -10.8),
          (-20.8, -15), (-49.8, -15), (-52.4, -11), (-56.6, -15), (-51.6, -20.2), (-51.6, -29.4)], 7.7)
    # glazed roof over the middle: two slopes, the southern one standing higher
    poly([(-46.8, -31.2), (-22, -31.2), (-22, -25.2), (-46.8, -25.2)], 9.4, 1.0, 'skillion', 7.7, 0)
    poly([(-46.8, -25.2), (-22, -25.2), (-22, -17.9), (-46.8, -17.9)], 9.7, 1.2, 'skillion', 7.7, 180)
    # south galleries
    box(-52.2, -4.1, -15, -0.4, 6.1)
    poly([(-57.2, -11), (-52.2, -13), (-52.2, 5.4), (-57.2, 5.4)], 7.0)
    box(-14, -4.1, -0.4, 6.4, 6.1)
    poly([(-12.8, 6.4), (-2.4, 6.4), (-2.4, 16.3), (-17.4, 15), (-17, 12.9), (-15.4, 9.8)], 6.8)
    # east block
    poly([(-4.1, -14.8), (1.6, -14.8), (5.3, -16.8), (10.1, -20.6), (14.6, -16.2), (16.6, -12.3), (16.5, 16), (6.8, 17.2), (-2.4, 16.3),
          (-2.4, 6.4), (-4.1, 6.4)], 4.5)
    # round hall and its glass pyramid
    p.append(h.part(s.circle(-7.3, -24.7, 10.4, 40), 0, 8.8))
    poly([(-12.1, -27.4), (-2.5, -27.4), (-7.3, -19)], 16.5, 7.7, 'pyramidal', 8.8)
    # turned rooms on its east side
    poly([(-2, -35), (2.6, -39), (5.8, -33.6), (3.2, -30), (0.4, -31.6)], 7.7)
    poly([(-0.4, -41.4), (8, -49), (16.6, -40.5), (7.9, -31.2)], 6.1)
    poly([(2.6, -18.4), (5.6, -15.9), (1.8, -11.6), (-2, -15), (0.2, -17.6)], 7.7)
    # hall under one slope
    poly([(-61.2, 5.4), (-52, 5.4), (-52, 1.3), (-39.8, 3.2), (-38.9, 9), (-34.8, 9.6), (-39.6, 35.4), (-65.2, 31.3)], 12.6, 4.6, 'skillion', 0, 100)
    # passage and the barrel vault over the entrance
    poly([(-34.8, 9.2), (-17.4, 12.3), (-17.8, 21.7), (-36.2, 18.9)], 6.5)
    poly([(-17.3, 15), (7.1, 17.1), (6, 25.4), (-17.8, 22.1)], 10.2, 2.4, 'round')
    # turned block south of the entrance
    poly([(-17.8, 22.1), (6, 25.4), (18.2, 37.4), (5, 51.2), (2.6, 49.2), (0.5, 51.3), (-10.9, 39.5), (-12.7, 37.4), (-14.6, 33.6), (-17, 28.4)], 6.5)
    poly([(-10.9, 39.5), (0.5, 51.3), (-4.5, 56.3), (-16.3, 44.1)], 4.9)
    o = [(-85.3, -45), (-78.3, -45), (-78.3, -48.3), (-66.6, -48.3), (-66.6, -40.2), (-65, -40.2), (-65, -34.6), (-56.6, -34.6), (-52.6, -37.6),
         (-52.6, -47.2), (-15.8, -47.2), (-15.8, -38.2), (-12.6, -34.4), (-7.3, -35.1), (-2.2, -34.6), (2.6, -38.9), (-0.4, -41.4), (8, -49),
         (16.6, -40.5), (7.9, -31.2), (3.2, -30), (2, -29), (3.1, -24.7), (2, -20), (5.4, -16.8), (10.1, -20.6), (14.6, -16.2), (16.6, -12.3),
         (16.5, 16), (7.1, 17.2), (6, 25.4), (18.2, 37.4), (5, 51.2), (2.6, 49.2), (-4.5, 56.3), (-16.3, 44.1), (-10.9, 39.5), (-12.7, 37.4),
         (-14.6, 33.6), (-17, 28.4), (-17.8, 21.7), (-36.2, 18.9), (-39.6, 35.4), (-65.2, 31.3), (-61.2, 5.4), (-57.2, 5.4), (-57.2, -11), (-56.6, -15),
         (-66.6, -15), (-66.6, -1), (-78.3, -1), (-78.3, -5), (-85.3, -5), (-85.3, -15.5), (-81.9, -15.5), (-81.9, -33.3),
         (-85.3, -33.3)]
    return {'o': [s.ring(o)], 'p': p, 'v': 305, 'g': [
        '........#..',
        '..###...#..',
        '.#####.###.',
        '.#.#.#.###.',
        '.#####.....',
        '.#.#.######',
        '###########',
        '###########',
        '#####.#####',
        '#####.#####']}
