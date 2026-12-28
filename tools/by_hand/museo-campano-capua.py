"""Museo Provinciale Campano, Palazzo Antignano, Via Roma 68, Capua: one long whitewashed range on Via Roma that bridges Via Duomo on an arch, with
the museum library behind it on one side of that lane, and on the other a grass court with an arcaded open stair and a second court under glass. The
palace was rebuilt in the mid-15th century for Francesco Antignano, bombed in 1943 and reopened in 1956; Panstudio of Bologna refitted it in 2008-2011.

Plan and heights are read off Panstudio's floor plans and sections (panstudioarchitetti.it), scaled and laid on the Esri aerial (they agree to about
1.5 m; the scale is from the aerial). Ridge over Via Roma 18.8 m in the long sections, though the cross section draws it nearer 17; other heights good
to 1 m. Estimated: the low roofs behind the bridge and the glass roof's edge. The house on the north-west corner is blank on the plans, so it is left
out, as is the bell tower in the architects' garden view, which no aerial shows on this building. The glazed court is drawn as a closed block.

`along` runs down Via Roma to the east-south-east (bearing 115.6); `out` runs away from the street, to the south-south-west.
"""


def draw(h):
    s = h.site(115.6, 41.11103, 14.212427)
    part, b, S, N, E = h.part, s.box, 205.6, 25.6, 115.6

    def lean(ring, base, top, rise, way):                # one slope, falling towards `way`
        q = part(ring, base, top, rise, 'skillion')
        q[5] = way
        return q

    p = [part(b(-10.7, 6.9, -12.2, 0), 0, 7.2), part(b(13.6, 64.9, -12.2, 0), 0, 7.2),                        # Via Roma, either side of the lane
         part(b(-10.7, 64.9, -12.2, 0), 7.2, 18.8, 3.2, 'gabled'),                                          # and over it
         part(b(6.9, 13.6, 0, 8.8), 7.2, 16.6, 1.6, 'gabled'),                                              # room over the lane
         part(b(13.6, 20.7, 0, 10.9), 0, 7.2), lean(b(13.6, 20.7, 0, 10.9), 7.2, 18.2, 2.6, E),             # hall of inscriptions
         part(b(37.7, 47.5, 0, 18.7), 0, 15.2), part(b(47.5, 65.6, 0, 1.2), 0, 15.0),                        # between the courts
         part(s.ring([(47.5, 12.8), (66.3, 8.9), (67.0, 12.4), (53.8, 15.2), (54.4, 19.0), (46.8, 20.8), (46.4, 18.7), (47.5, 18.7)]), 0, 13.0),
         part(s.ring([(47.5, 1.2), (65.6, 1.2), (66.3, 8.9), (47.5, 12.8)]), 0, 15.0),
         part(s.ring([(48.3, 1.8), (63.3, 1.8), (63.7, 8.8), (48.3, 12.0)]), 15.0, 16.6)]                    # glass
    for a in (20.7, 26.1, 31.5, 36.9):
        p.append(part(b(a, a + 0.8, 3.0, 3.8), 0, 12.0 if a < 30 else 9.0))                                 # open stair on arches
    p += [part(b(20.7, 26.9, 0, 3.8), 5.6, 7.2), part(b(20.7, 26.9, 0, 3.8), 11.6, 13.2),
          lean(b(26.9, 37.7, 0, 3.8), 9.0, 13.2, 3.8, E), lean(b(26.9, 37.7, 0, 3.8), 3.0, 7.2, 3.8, E)]
    p += [part(b(-15.3, -4.5, -1.5, 25.2), 0, 15.9, 2.2, 'gabled'), lean(b(-4.5, 6.9, 0, 10.5), 0, 15.6, 2.4, S),   # library, round its yard
          part(b(-14.5, 8.0, 17.6, 25.2), 0, 15.9, 2.2, 'hipped'), part(b(4.8, 7.6, 10.5, 17.6), 0, 12.5)]
    p += [lean(b(-30.3, -10.7, -12.2, -7.2), 0, 16.4, 2.4, N), lean(b(-30.3, -10.7, -7.2, 0), 0, 16.4, 3.4, S),     # ticket hall and rooms over
          lean(b(-30.1, -15.3, 0, 6.6), 0, 11.6, 2.0, S),
          part(b(-41.8, -30.3, -12.2, -3.5), 0, 17.3, 2.6, 'gabled'), part(b(-59.8, -41.8, -12.2, -3.5), 0, 16.3, 2.6, 'gabled'),  # picture gallery
          part(b(-55.5, -30.3, -3.5, -0.7), 5.9, 7.4)]                                                      # its arcade on the garden
    for a in (-55.5, -49.4, -43.3, -37.2, -31.1):
        p.append(part(b(a, a + 0.8, -1.6, -0.7), 0, 5.9))
    p += [part(b(-58.5, -55.5, -3.5, 25.3), 0, 6.2), part(b(-55.5, -49.7, 8.5, 23.5), 0, 4.0),              # cafe in the garden
          part(b(-68.6, -58.5, 9.8, 25.3), 0, 15.6, 2.2, 'hipped')]                                         # offices
    o = [s.ring([(-59.8, -12.2), (64.9, -12.2), (67.0, 12.4), (53.8, 15.2), (54.4, 19.0), (46.8, 20.8), (46.4, 18.7), (37.7, 18.7), (37.7, 3.8), (20.7, 3.8),
                 (20.7, 10.9), (13.6, 10.9), (13.6, 8.8), (6.9, 8.8), (7.6, 17.6), (8.0, 25.2), (-15.3, 25.2), (-15.3, 6.6), (-30.1, 6.6), (-30.1, -0.7),
                 (-55.5, -0.7), (-55.5, 8.5), (-49.7, 8.5), (-49.7, 23.5), (-55.5, 23.5), (-55.5, 25.3), (-68.6, 25.3), (-68.6, 9.8), (-58.5, 9.8),
                 (-58.5, -3.5), (-59.8, -3.5)]),
         b(-4.5, 4.8, 10.5, 17.6)]
    mark = ['..#..#..#..',
            '..#.###.#..',
            '..#######..',
            '.#########.',
            '.###...###.',
            '###.....###',
            '###.....###',
            '.##.....##.',
            '.##.....##.',
            '.##.....##.',
            '.##.....##.']
    # From behind and above, over the courts: the street side is one long wall, so the arcaded stair and the bridge show best from the south.
    return {'o': o, 'p': p, 'v': 350, 'g': mark}
