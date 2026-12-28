"""Galleria Giannoni, Novara, in the Broletto: four old civic buildings round one court, now run together as a museum. North, the brick hall of the
Arengo; east, the Palazzetto dei Paratici under its baroque loggia; south, the Palazzo del Podesta; west, the Palazzo della Referenderia. The last
two were almost entirely rebuilt in the 1930s.

Outline: Piedmont's cadastral volumes, checked on the region's aerials of 2018, 2021 and 2024 (the roofs lean differently in each).
Measured from the court, by fitting the cameras of two photographs to the plan: eaves of the Arengo 15.2 m, of the loggia 11.4 m, of the south wing
10.7 m, of the west wing about 10 m. The lean of the roofs between the 2018 and 2021 aerials gives the loggia 10.8 m and the ridge behind it 13.5 m.
The region's lidar mean for the Arengo is 17 m, which fits a ridge near 18 m.
Read off photographs: three arches under the Arengo, five in the south wing, about nine bays of loggia, the roofed stair to the great hall.
Estimated: ridges of the other wings (slope about 22 degrees), depth of the open halls and porticoes, height of the battlemented wall by the stair.

`along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90, 45.44643, 8.61968)
    part = h.part

    def plane(ring, falls, low, top):
        q = part(s.ring(ring), low, top, round(top - low, 2), 'skillion')
        q[5] = falls
        return q
    N, E, S, W = 0, 90, 180, 270
    # Arengo: the great hall over open arches; the middle one is a way through
    y = 4.4
    p = [part(s.ring([(-16.4, -23.5), (20, -25), (20, -12), (10, -11.4), (-16.4, -10.2)]), y, 15.2),
         part(s.ring([(-16.4, -23.5), (-4.4, -24), (-4.4, -17.5), (-10.2, -17.5), (-10.2, -10.5), (-16.4, -10.2)]), 0, y),
         part(s.ring([(-.4, -24.1), (20, -25), (20, -12), (5.3, -11.2), (5.3, -17.5), (-.4, -17.5)]), 0, y),
         part(s.box(-5.8, -4.4, -12, -10.7), 0, y), part(s.box(-.4, .9, -12.2, -10.9), 0, y),
         plane([(-16.8, -24.2), (20.2, -25.7), (20.2, -18.4), (-16.8, -16.8)], N, 15.2, 18),
         plane([(-16.8, -16.8), (20.2, -18.4), (20.2, -11.3), (-16.8, -9.5)], S, 15.2, 18)]
    # Paratici: two storeys of loggia before the rooms
    p += [part(s.ring([(14.4, -11.7), (24.2, -12.3), (24.3, 19.5), (15.6, 20.5)]), 0, 10.9),
          part(s.ring([(10, -11.4), (14.4, -11.7), (15.6, 20.5), (11.4, 20.7)]), 5.3, 7),
          part(s.ring([(10, -11.4), (14.4, -11.7), (15.6, 20.5), (11.4, 20.7)]), 10.3, 11.3),
          plane([(9.4, -11.3), (15.3, -11.8), (16.4, 20.4), (10.8, 20.7)], W, 11.3, 13.5),
          plane([(15.3, -11.8), (24.6, -12.3), (24.7, 19.5), (16.4, 20.4)], E, 10.9, 13.5)]
    for i in range(10):
        a, o = 10.05 + 1.35 * i / 9, -10.9 + 31.2 * i / 9
        p += [part(s.box(a, a + .55, o - .28, o + .28), 0, 5.3), part(s.box(a, a + .5, o - .25, o + .25), 7, 10.3)]
    # Podesta: a portico of five arches under the upper floor
    z = 4.7
    p += [part(s.ring([(-14.1, 22.3), (11.4, 20.7), (17, 20.4), (17, 26), (-3.1, 28.4), (-14.6, 30.1), (-20.4, 30.5), (-20.9, 22.7)]), z, 10.6),
          part(s.ring([(-14.1, 26.2), (17, 24.4), (17, 26), (-3.1, 28.4), (-14.6, 30.1), (-20.4, 30.5), (-20.9, 22.7), (-14.1, 22.3)]), 0, z),
          part(s.ring([(11, 20.7), (17, 20.4), (17, 24.4), (11, 24.8)]), 0, z)]
    for a in (6.5, 1.65, -3.6, -9.2):
        o = 21.45 - a * .063
        p.append(part(s.box(a - .37, a + .37, o - .05, o + .7), 0, z))
    p += [plane([(-13.6, 21.6), (17, 19.8), (17, 25), (-17.9, 27.1)], N, 10.6, 12.8),
          plane([(-17.9, 27.1), (17, 25), (17, 26.6), (-3.1, 29), (-14.6, 30.7), (-18, 30.8)], S, 11.2, 12.8)]
    # Referenderia
    p += [part(s.ring([(-22.7, -1), (-15.5, -1), (-15.5, 3.2), (-15.1, 8.9), (-14.1, 22.3), (-20.9, 22.7)]), 0, 10.3),
          plane([(-23.1, -1), (-18.8, -1), (-17.9, 27.1), (-18, 30.8), (-20.9, 30.8)], W, 10.6, 12.4),
          plane([(-18.8, -1), (-14.9, -1), (-14.4, 8.9), (-13.4, 21.6), (-17.9, 27.1)], E, 10.6, 12.4)]
    # roofed stair up to the great hall, against a battlemented wall
    p += [part(s.box(-16.2, -15.5, -10.2, -1), 0, 12.5), part(s.box(-15.5, -10.6, -10.2, -6.9), 0, 7),
          plane([(-15.5, -6.9), (-12.7, -6.9), (-12.7, 2.9), (-15.5, 2.9)], S, .2, 7),
          part(s.box(-15.5, -10.2, -10.2, -6.9), 10, 10.6)]
    for i in range(5):
        o = 3.3 - i * 2.04
        p.append(plane([(-15.5, o - 2.04), (-12.3, o - 2.04), (-12.3, o), (-15.5, o)], S, 4.4 + i * 1.2, 5.6 + i * 1.2))
        if i:
            p.append(part(s.box(-13.1, -12.7, o - .2, o + .2), (3.3 - o) * .66, 4.4 + i * 1.2))
    p += [part(s.box(-11.1, -10.6, -7.4, -6.9), 7, 10), part(s.box(-13.1, -12.7, 2.5, 2.9), .2, 4.4)]
    outline = [(-16.8, -24.2), (20.2, -25.7), (20.2, -12.1), (24.6, -12.3), (24.7, 19.5), (17, 20.3), (17, 26.6), (-3.1, 29), (-14.6, 30.7), (-20.9, 30.8), (-23.1, -1), (-16.4, -1)]
    court = [(-10.6, -10.4), (10, -11.4), (11.4, 20.7), (-14.1, 22.3), (-15.1, 8.9), (-15.4, 3), (-12.7, 2.9), (-12.7, -6.9), (-10.6, -6.9)]
    return {'o': [s.ring(outline), s.ring(court)], 'p': p, 'v': 340,
            'g': ['...........',
                  '###########',
                  '###########',
                  '##.##.##.##',
                  '###########',
                  '###########',
                  '#...#...#.#',
                  '#...#...#.#',
                  '#...#...#.#',
                  '#...#...#.#',
                  '...........']}
