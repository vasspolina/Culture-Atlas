"""LWL-Museum für Kunst und Kultur, Münster, Domplatz 10: Hermann Schaedtler's sandstone museum on the cathedral square (opened
March 1908) with its later dark overhanging roof, and Volker Staab's pale stone building of 2009-14 with the sharp corner beside it
(German Wikipedia, lwl.org). The Westfälischer Kunstverein has a room inside the new building.

Measured: North Rhine-Westphalia's open surface model (0.5 m) and 20 cm aerial; the outline of the new building is read from that aerial,
since OpenStreetMap lacks it there. Heights are above the cathedral square (60.1 m above sea): new roof 14.9 m, glass roof 15.8 m, old roof
17.9 m, its corner 20.7 m, roof lights 19.2 to 19.9 m. The square on the west side lies about 2 m lower, so that side is taller in truth.
Photographs seen: both fronts on the cathedral square, the long street wall, the west side from above and from the ground, an oblique aerial.
Estimated from them: top of the old stone walls 14.6 m (corner 17.4 m), depth of the old roof's overhang, underside of the
passage from the west square into the court (3.7 m), and the two recesses under the sharp corner (4.5 m high).
Left out: steps on the west square, roof plant, solar panels, wall reliefs.

Frames: n = h.site(15, 51.961345, 7.6243) for the new building, m = h.site(5.5, 51.9619, 7.624732) for the old one, whose west
end holds the record's pin; in both `along` runs north to the cathedral square and `out` runs east.
"""


def draw(h):
    n, m = h.site(15, 51.961345, 7.6243), h.site(5.5, 51.9619, 7.624732)
    r, q, b = n.ring, m.ring, m.box
    H = 14.9
    body = [(-41, -31), (31.5, -32.2), (47, -33), (47.5, -17.3), (48.3, -5), (44.6, 3.5), (45, 8.3), (-46.3, 10.2), (-46.5, 35.5), (-60.3, 35.3),
            (-67, 19), (-67, 1.6), (-41, -5.9), (-33, -7.3), (0, -8), (0, -21.3), (-33, -21), (-33, -13), (-41, -12.5)]
    P = [h.part(r(body), 0, H),                                                                     # new building round its court
         h.part(r([(-41, -12.5), (-33, -13), (-33, -7.3), (-41, -5.9)]), 3.7, H),                   # over the passage
         h.part(r([(47, -33), (76, -24.3), (47.5, -17.3)]), 4.5, H),                                # sharp corner
         h.part(r([(47, -33), (48.5, -32.5), (59.3, -26.2), (60, -29.1), (76, -24.3), (70, -22.8), (69.3, -24.6), (58, -22), (57, -19.6),
                   (47.5, -17.3)]), 0, 4.5),
         h.part(r([(-67, 19), (-60.3, 35.3), (-66, 35.3)]), 0, 11.6),
         h.part(n.box(9, 41.6, -16.8, -3.5), H, 15.8),                                              # glass roof
         h.part(n.box(1.6, 8.2, -20, -6), H, 15.5),                                                 # roof lights
         h.part(n.box(-18.3, -2.5, -2.8, 6.3), H, 15.6),
         h.part(n.box(-35, -26.5, -2.3, 6.8), H, 15.5),
         h.part(n.box(10.5, 20.8, -1.4, 6), H, 15.4)]
    walls = [(-16, -20.5), (1.8, -20.5), (1.8, -21.8), (18, -21.8), (18.2, 9), (-20.7, 9), (-20.7, -11.8), (-16, -11.8)]
    attic = [(-14.5, -18.8), (16.2, -19.8), (16.4, 9), (-19, 9), (-19, -10.5), (-14.5, -10.5)]
    roof = [(-17, -21.6), (1, -21.6), (1, -23), (19, -23), (19.3, 9), (-21.7, 9), (-21.7, -12.6), (-17, -12.6)]
    P += [h.part(q(walls), 0, 14.6),                                                                # old building: stone walls
          h.part(q(attic), 14.6, 17.3),                                                             # glazed storey set back
          h.part(q(roof), 17.3, 17.9),                                                              # its overhanging roof
          h.part(b(-17, 1.5, 9, 18), 0, 14.6),
          h.part(b(-16, 1.5, 9, 16.5), 14.6, 17.3),
          h.part(b(-18, .7, 9, 19), 17.3, 17.9),
          h.part(m.circle(-18.6, 13.2, 3.2), 0, 18.9),                                              # round stair
          h.part(b(-18.6, -13, 10, 16.4), 0, 18.9),
          h.part(b(1.5, 18.9, 9, 22.9), 0, 17.4),                                                   # corner pavilion
          h.part(b(3.2, 17.2, 10.6, 21.2), 17.4, 20),
          h.part(b(.6, 20, 8.4, 24), 20, 20.7)]
    P += [h.part(b(-18, 1.5, o, o + 4.5), 17.9, 19.9) for o in (-7.4, -2.6, 2.3)]                   # roof lights
    P += [h.part(b(2.2, 6.2, o, o + 3.8), 17.9, 19.3) for o in (-7.2, -2.3, 2.4)]
    P += [h.part(b(3.2, 10.6, -20.5, -12.8), 17.9, 19.2), h.part(b(-13, -.5, -17.6, -13.5), 17.9, 19.6), h.part(b(-11.5, -1, 12.2, 15.9), 17.9, 19.6)]
    return {
        'o': [r(body[:3] + [(76, -24.3)] + body[3:10] + [(-66, 35.3)] + body[10:13] + [(-41, -12.5)]),
              q([(-16, -20.5), (1.8, -20.5), (1.8, -21.8), (18, -21.8), (18.2, 9), (18.9, 9), (18.9, 22.9), (1.5, 22.9), (1.5, 18), (-17, 18), (-17, 16.4),
                 (-20.3, 15.9), (-21.8, 13.2), (-20.7, 10.5), (-20.7, -11.8), (-16, -11.8)])],
        'p': P,
        'v': 205,
        'g': ['..........#',
              '.........##',
              '#######..##',
              '#######.###',
              '.#####..###',
              '.#.#.#.#.##',
              '.#####.####',
              '.#.#.#.####',
              '.#####.#.##',
              '.##.##.#.##'],
    }
