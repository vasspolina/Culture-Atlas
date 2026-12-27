"""National Museum of Japanese History (Rekihaku), Sakura (Ashihara Architects, Yoshinobu Ashihara).

A low cluster of pale tiled blocks that step up and back round a sunken court, on the site of Sakura castle, with one
tall dark storehouse whose walls lean in, and a barrel canopy at the entrance. The blocks are read off Esri World Imagery
and moved 2.5 m along and 4 m back, which brings them onto OpenStreetMap's outlines (ways 245803149, 245803154 and, for
the offices to the south-east, 245803152). Seen from the ground: four photographs of the approach and entrance on
mirutake.sakura.ne.jp and one of the south-west side at orimoto.co.jp. Estimated: the blocks at 7.5 to 8.5 m, from a person
on the steps; the canopy; the storehouse, 22 m for the five storeys a source gives. The upper steps round the court,
9 to 12.5 m, are read from their shadows only and are the least certain.

`along` runs south-east, towards the entrance approach (bearing 135), `out` runs south-west; both from the record's pin.
"""


def draw(h):
    s = h.site(135, 35.724497, 140.219081)
    b, part = s.box, h.part
    p = []
    blocks = [  # along, along, out, out, top, as they lie in the aerial picture
        # West side of the court.
        (-78, -54, -21, 27, 10.5), (-86, -78, -13, 18, 7), (-60, -54, -4, 9, 11.8),
        # North side.
        (-77, -61, -31, -21, 8), (-61, -52, -37, -21, 8.5), (-52, -38, -45, -21, 9), (-38, -7, -50, -40, 8.5), (-38, 3, -40, -22, 11.5),
        (3, 13, -36, -3, 8), (-17, 3, -22, -3, 10), (-11, -2, -13, -3, 12.5),
        # South side.
        (-76, -54, 27, 38, 8), (-54, -36, 27, 46, 8.5), (-36, -14, 27, 46, 10.5), (-40, -7, 46, 54, 7), (-14, 5, 14, 37, 11),
        (2, 12, 14, 26, 12.5), (-14, 23, 37, 48, 7.5), (6, 23, 48, 57, 6), (5, 23, 26, 37, 8.5), (12, 23, 14, 26, 8.5),
        # The entrance hall, across the axis, and the rooms north of the approach.
        (13, 24, -14, 14, 7), (24, 45, -14, 48, 7.5), (45, 76, -14, 14, 8), (50, 73, -5, 10, 10.5), (54, 81, -39, -21, 8.5),
        (81, 101, -39, 14.6, 8), (86, 96, -26, -18, 10), (13, 54, -28, -14, 5), (56, 66, -21, -14, 7)]
    for a0, a1, o0, o1, top in blocks:
        p.append(part(b(a0 + 2.5, a1 + 2.5, o0 - 4, o1 - 4), 0, top))
    # The terraces that step down into the court, and the barrel of glass that runs from it to the entrance hall.
    p.append(part(b(-51.5, -15, -25, -17), 0, 4.5))
    p.append(part(b(-51.5, -15, 14, 23), 0, 4.5))
    p.append(part(b(-16.5, 15.5, -3.6, 6), 0, 7.6, 3, 'round'))
    # The storehouse: dark walls that lean in, and the plant on its roof.
    for i, (z0, z1) in enumerate(((0, 9), (9, 13.5), (13.5, 18), (18, 22))):
        e = .8 * i
        p.append(part(b(17 + e, 51.5 - e, -60.6 + e, -30.2 - e), z0, z1))
    p.append(part(b(24, 36, -50, -40), 22, 23.6))
    # The entrance canopy: a half barrel on one thick column.
    p.append(part(s.circle(66, 19, 1.4, 12), 0, 3.2))
    for i, (e, z0, z1) in enumerate(((0, 3.2, 4.2), (.7, 4.2, 5), (1.9, 5, 5.6))):
        p.append(part(b(49, 71, 14.6 + e, 23.4 - e), z0, z1))
    # The offices to the south-east, over the road.
    p.append(part(b(114.7, 132.4, -79.5, -57.4), 0, 10))
    p.append(part(b(122.8, 137.6, -61.2, -25), 0, 10))
    p.append(part(b(117.2, 135.1, -37.9, -6.6), 0, 10))
    p.append(part(b(124, 130.5, -76, -12), 10, 10.8))
    p.append(part(s.circle(113, -46.5, 5.4, 20), 0, 7))
    outline = [s.ring([(58.8, -44.8), (103.2, -44.7), (103, 10.9), (72, 10.9), (72, 23.4), (47.4, 23.4), (47.3, 43.9), (23.9, 43.8),
                       (23.9, 53.3), (8, 53.2), (8, 50.1), (-32.5, 52), (-41.4, 47.3), (-41.4, 43.2), (-68.3, 43.1), (-68.3, 33.5),
                       (-72.6, 33.5), (-77.4, 23.4), (-77.4, 14.7), (-82.5, 14.7), (-82.4, -18.7), (-78.4, -27.9), (-73.6, -37.2),
                       (-57, -41.9), (-51.5, -45.4), (-33.2, -54.5), (-5.3, -54.5), (-5.3, -45), (17, -40.7), (17, -60.6), (51.5, -60.6),
                       (51.5, -30.2), (58.7, -30.2)]),
               s.ring([(114.6, -79.5), (132.4, -79.5), (132.5, -61.2), (137.6, -61.2), (137.6, -25), (135.1, -25), (135.1, -6.6),
                       (117.2, -6.6), (117.2, -37.9), (122.8, -37.9), (122.8, -57.4), (114.7, -57.4)])]
    # From the approach: the arched canopy before the low blocks, the dark storehouse behind.
    mark = ['......####.',
            '......####.',
            '......####.',
            '.....######',
            '..###......',
            '.#####.####',
            '##...##.###',
            '#.....#.###',
            '#..#..#.###']
    return {'o': outline, 'p': p, 'v': 305, 'g': mark}
