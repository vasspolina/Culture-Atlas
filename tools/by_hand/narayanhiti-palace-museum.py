"""Narayanhiti Palace Museum, Kathmandu (Benjamin Polk, 1963 to 1969; the royal palace until 2008, a museum since 2009).

Long pink two-storey ranges on a raised ground floor face south down Durbar Marg. At the middle a wide flight of steps
climbs to the throne hall, a square tower under a two-tier pagoda roof with deep eaves; a slender white tower stands
behind it to the east. A lower range runs on eastward.

Sources: OpenStreetMap for the plan (ways 169444000, the main range, and 169443994, the east range; both kept as
mapped). Esri's aerial is taken at a slant under long shadows and only confirms where the ranges and the towers stand.
Photographs of the south front from the lawn and from the gate (wondersofnepal.com, pexels.com, dreamstime.com,
altitudehimalaya.com, the gate with the museum's sign).
Heights: none taken from a survey. Read from the front photographs: the ranges are two storeys on a raised ground
floor (10.5 m), the middle block a little higher (13), the throne tower's eaves twice the ranges (21; roof 25.5), the
white tower half as high again (34). The white tower's place, east of the throne tower and behind it, is read from its
offset in three front views and may be 8 m out.

The mapped rings are laid from a frame running due east at 27.7150, 85.3181; the towers and the middle block use
`along` east by south (bearing 96) with the front, `out` south.
"""


def draw(h):
    e = h.site(90, 27.7150, 85.3181)
    s = h.site(96, 27.7150, 85.3181)
    main = [(40.5, 17.0), (40.3, 18.9), (28.0, 17.6), (27.5, 21.8), (4.4, 19.3), (3.9, 24.0), (-3.6, 23.2),
            (-13.6, 22.1), (-13.3, 19.0), (-21.6, 18.2), (-25.1, 33.8), (-34.2, 32.9), (-34.7, 16.8), (-60.2, 14.0),
            (-59.4, 7.4), (-53.3, 8.0), (-52.0, -4.5), (-54.7, -4.8), (-54.0, -10.6), (-7.5, -5.6), (-6.7, -13.5),
            (8.4, -11.9), (7.6, -4.4), (42.2, -0.7), (42.1, 0.2), (44.0, 0.4), (43.5, 4.5), (41.0, 4.2), (39.7, 16.9)]
    east = [(123.5, 35.8), (125.5, 20.6), (82.3, 15.1), (82.5, 13.3), (67.4, 11.3), (67.9, 6.9), (63.6, 6.3),
            (63.9, 3.3), (52.1, 1.8), (51.6, 5.9), (43.7, 4.9), (42.9, 4.8), (41.3, 17.5), (42.8, 17.7), (49.8, 18.6),
            (48.7, 27.6), (62.5, 29.4), (62.7, 28.0)]
    B = lambda a0, a1, o0, o1, b, t, r=0, sh='': h.part(s.box(a0, a1, o0, o1), b, t, r, sh)
    p = [h.part(e.ring(main), 0, 10.5),
         h.part(e.ring(east), 0, 8),
         B(-30, 22, -3, 17, 0, 13, 1.5, 'hipped'),            # the higher middle block
         B(-11, 3, 3, 17, 0, 21),                             # throne hall tower
         B(-14, 6, 0, 20, 21, 23, 2, 'hipped'),               # lower roof, wide eaves
         B(-8.5, 0.5, 5.5, 14.5, 23, 25.5, 2.5, 'pyramidal'),  # upper roof
         B(21.5, 26.5, -1, 4, 0, 30),                         # the white tower
         B(22.2, 25.8, -0.3, 3.3, 30, 34, 2, 'pyramidal')]
    return {'o': [e.ring(main), e.ring(east)], 'p': p, 'v': 6, 'g': [
        '........#..',
        '...###..#..',
        '..#####.#..',
        '...###..#..',
        '...###..#..',
        '...#.#..#..',
        '####.######',
        '####.######',
        '###########']}
