"""The Museum of Art, Kochi (1993): long gabled halls round a water court, with the dark theatre tower above them.

By Nihon Sekkei with a group of other offices. The museum's annual report for 2023 gives the
architects, the building years, the floor and roof plans, the full height of 26 m and eaves at 20.6 m; its photographs, two
more on the museum's site and artagenda.jp show the pond side, the court and the car-park side. Every roof is placed by
the aerial picture of Japan's mapping agency, checked against the plans and OpenStreetMap's outline. Both figures are
given to the stage tower. The other heights are estimated from the photographs: house of the theatre 21 m, exhibition halls
17 m with eaves at 12 m, stores 19.5 m, offices 14.5 m, foyers and court galleries 8 to 9 m, covered approach 4 m.
The city's 3D model (Project PLATEAU) stops short of the site.
`along` runs east (91 degrees), `out` runs south; the ground is drawn flat at the level of the pond.
"""

def draw(h):
    s = h.site(91, 33.5611, 133.573)

    def hall(a0, a1, o0, o1, eave, ridge, across=0, over=1.2):
        """Walls under a gabled roof whose eaves stand out by `over`."""
        q = h.part(s.box(a0, a1, o0, o1), eave - 0.5, ridge, round(ridge - eave, 2), 'gabled')
        q[6] = across
        return [h.part(s.box(a0 + over, a1 - over, o0 + over, o1 - over), 0, eave), q]

    p = []
    # The four exhibition halls and the cross wing on the west side.
    p += hall(-58.5, -22.5, -26, -6, 12, 17)
    p += hall(-19.8, 16.5, -28, -9.5, 12, 17)
    p += hall(-67, -26, 7, 27, 12, 17)
    p += hall(-33.5, -17, 1.5, 39, 12, 16.4)
    p.append(h.part(s.box(-24, -18.5, -24.5, -9.5), 0, 9))
    # The two-storey galleries round the court.
    p += [
        h.part(s.box(-25, -12, -9.5, 15), 0, 8),
        h.part(s.box(-12, 21, -9.5, -6.8), 0, 8),
        h.part(s.box(-17, 35, 15.3, 21), 0, 8),
        h.part(s.box(16.5, 21, -13.8, -6.8), 0, 5),
    ]
    # The offices and the stores on the south.
    p += hall(-13.5, 0.5, 20, 39, 10.5, 14.5, 1)
    p += hall(5, 31.5, 20, 38.5, 15, 19.5)
    p += hall(35, 60.5, 20.5, 38, 15, 19.5)
    p += [h.part(s.box(-1, 6.5, 21, 36.5), 0, 9), h.part(s.box(30, 36.5, 21, 34.5), 0, 12), h.part(s.box(59, 77, 19, 28.5), 0, 7)]
    # The theatre: the foyers on the north and west, the house, the stage tower and the stage store.
    p += [
        h.part(s.ring([(21, -18.4), (53.7, -20.2), (53.8, -15.5), (68.8, -16.2), (73, -14.1), (75.6, -11), (21, -11)]), 0, 9),
        h.part(s.box(21, 27, -11, 18), 0, 9),
    ]
    p += hall(25.5, 48, -11.5, 18.5, 12.5, 21, 1)
    p += hall(47, 67.5, -13.5, 20, 20.6, 26)
    p += hall(66.5, 83.5, -12, 19, 12, 17, 1)
    # The covered approach over the pond, with its glass pyramid and the arched porch at the car park.
    p += [
        h.part(s.ring([(17, -26.8), (46.3, -28.3), (46.7, -22.2), (17, -20.8)]), 3.5, 4.1),
        h.part(s.ring([(46.3, -28.6), (53.8, -29), (54.2, -21.6), (46.7, -21.2)]), 3.8, 7.2, 3, 'pyramidal'),
        h.part(s.ring([(53.8, -28.4), (81.6, -30), (81.8, -24.2), (54.1, -22.6)]), 3.5, 4.1),
        h.part(s.ring([(81.5, -30), (103.5, -31.3), (104.1, -22.6), (81.9, -21)]), 3.4, 5.4, 1.6, 'round'),
    ]
    for a in (20, 28, 36, 47.2, 53, 62, 71, 82.8, 92, 102):
        for o in (-26.4, -22.2) if a < 45 else (-27.6, -24.2):
            o -= max(0, a - 54) * 0.06 if o < -25 else max(0, a - 54) * 0.02
            p.append(h.part(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 0, 3.9))
    o1 = [(-58.5, -26), (-22.5, -26), (-19.8, -28), (16.5, -28), (16.5, -20), (21, -18.4), (53.7, -20.2), (53.8, -15.5), (68.8, -16.2), (73, -14.1), (75.6, -12), (83.5, -12),
          (83.5, 19), (77, 19), (77, 28.5), (60.5, 28.5), (60.5, 38), (35, 38), (31.5, 38.5), (-13.5, 39), (-33.5, 39), (-33.5, 27), (-67, 27), (-67, 7), (-33.5, 7),
          (-33.5, 1.5), (-25, 1.5), (-25, -6), (-58.5, -6)]
    court = s.box(-12, 21, -6.8, 15.3)
    o2 = [(17, -26.8), (103.5, -31.3), (104.1, -22.6), (17, -20.8)]
    mark = ['...#.......',
            '..###......',
            '.#####.....',
            '.######....',
            '.#######.#.',
            '.##########',
            '###########',
            '.#.########',
            '.#.########']
    return {'o': [s.ring(o1), court, s.ring(o2)], 'p': p, 'v': 160, 'g': mark}
