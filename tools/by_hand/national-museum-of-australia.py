"""National Museum of Australia, Lawson Crescent, Acton Peninsula, Canberra (Ashton Raggatt McDougall with Robert Peck
von Hartel Trethowan, opened 11 March 2001; administration wing 2013; Main Hall rebuilt as the Gandel Atrium, 2017).

Sources: OpenStreetMap's outline of the building (way 5035476, which fits the aerial imagery to a metre or two), Esri
World Imagery at zoom 18 and 19 for where each wing's roof begins and ends, and Wikimedia Commons photographs: the aerial
from over Lake Burley Griffin ("National Museum of Australia aerial view.jpg", looking northwest to Black Mountain), the
forecourt and the Loop ("National Museum of Australia building, Canberra, December 2016, 01.jpg", "The Loop - Uluru
Line - National Museum of Australia (3073404495).jpg", "AUS Canberra, Central, National Museum of Australia 005/007/013
/029.jpg") and the entrance ("National museum of australia entrance.jpg"). The plan, as the imagery shows it: a long
gallery range on the north shore ending in the Main Hall at the peninsula's tip, a curved range wrapping round the
Garden of Australian Dreams to the south, a zigzag wing to the west, and the Uluru Line, a white ribbon that leaves the
building, runs west over the walk and rears up into the Loop.
Published: the Loop is about 30 m high (the museum's own description of its building). Measured from the imagery: every
plan position (the Loop spans about 34 m in plan). Estimated from the photographs (no heights are published): the Main
Hall 18 m, the entrance galleries 14 m, the zigzag wing 14 m, the curved range 12 m, the north range 11 m, the
administration wing 9 m, the ribbon 6 to 10 m above the ground.
`along` runs southeast along the Main Hall's lake front (bearing 126) from the pin; `out` runs square to it, to the
southwest, towards the garden.
"""
import math

# OpenStreetMap's outline of the building (way 5035476), in metres along / out of the pin.
OUTLINE = [(-62.8, 66.5), (-68.2, 76.6), (-46.6, 78.2), (-46.7, 80.5), (-62.7, 83.6), (-69.8, 101.0), (-38.6, 109.9),
           (-24.9, 99.8), (-6.4, 141.6), (-13.8, 154.5), (11.3, 156.2), (35.5, 138.0), (31.4, 134.0), (43.4, 122.6),
           (51.3, 110.2), (56.2, 98.6), (58.6, 86.8), (58.6, 77.8), (58.7, 73.3), (57.1, 68.6), (64.7, 64.8),
           (68.8, 68.5), (67.7, 59.2), (62.5, 42.4), (50.0, 23.3), (34.5, 9.1), (42.6, -2.0), (45.7, -0.2),
           (52.2, -0.1), (49.0, -13.5), (44.7, -13.0), (38.5, -14.3), (30.8, -20.4), (31.5, -24.0), (33.5, -32.2),
           (13.0, -31.4), (-42.2, -32.4), (-44.5, -32.4), (-50.1, -34.9), (-136.2, -35.1), (-137.9, -37.3),
           (-140.4, -40.6), (-143.3, -41.4), (-146.4, -41.0), (-151.4, -38.7), (-153.6, -38.9), (-158.4, -36.7),
           (-162.6, -35.7), (-166.1, -36.1), (-169.5, -37.7), (-172.5, -33.7), (-176.8, -31.0), (-182.0, -29.4),
           (-186.7, -29.7), (-186.8, -12.0), (-184.6, -10.4), (-172.6, -14.8), (-169.8, -16.8), (-164.6, -21.1),
           (-163.4, -21.3), (-159.7, -21.4), (-130.1, -21.6), (-106.9, -21.1), (-106.2, 1.3), (-113.5, 1.1),
           (-113.3, 31.4), (-68.9, 19.2), (-67.7, 13.8), (-61.4, 13.1), (-61.5, 17.0), (-45.1, 12.8), (-45.1, 16.5),
           (-45.0, 22.7), (-19.6, 23.2), (3.7, 23.7), (10.7, 23.8), (17.9, 23.3), (14.6, 32.9), (17.7, 35.3),
           (26.7, 42.5), (31.9, 48.0), (35.4, 62.1), (35.6, 66.5), (36.2, 75.2), (33.8, 75.8), (31.5, 76.4),
           (31.7, 77.5), (33.1, 85.0), (28.3, 97.7), (22.3, 106.7), (11.9, 114.6), (6.2, 109.6), (1.9, 105.8),
           (-5.8, 120.2), (-21.8, 84.3), (-19.4, 81.8), (-16.7, 79.0), (-30.8, 70.6), (-37.4, 66.8), (-37.5, 73.5),
           (-57.0, 69.9), (-54.1, 64.5), (-58.0, 62.1), (-61.5, 60.0), (-64.1, 58.7), (-66.3, 57.7), (-69.9, 56.4),
           (-71.9, 57.9), (-69.0, 62.2), (-73.0, 69.5), (-69.4, 71.8), (-65.4, 64.8)]


def draw(h):
    s = h.site(126)
    part = h.part
    p = []
    # The Main Hall (Gandel Atrium) at the tip, its white roof the tallest part.
    hall = [(-42.2, -32.4), (13.0, -31.4), (33.5, -32.2), (17.1, 20.1), (10.7, 23.8), (3.7, 23.7), (-19.6, 23.2),
            (-45.0, 22.7), (-45.1, 16.5), (-45.1, 12.8)]
    p.append(part(s.ring(hall), 0, 18.0))
    # The low white entrance piece between the hall and the entrance galleries.
    p.append(part(s.ring([(-61.4, 13.1), (-61.5, 17.0), (-45.1, 12.8), (-48.7, -2.9), (-56.7, -1.5)]), 0, 9.0))
    # The entrance galleries: the large dark-roofed block behind the brown and red walls on the forecourt.
    p.append(part(s.ring([(-113.3, 31.4), (-113.5, 1.1), (-106.2, 1.3), (-106.9, -21.1), (-47.8, -25.8), (-48.7, -2.9),
                          (-56.7, -1.5), (-61.4, 13.1), (-67.7, 13.8), (-68.9, 19.2)]), 0, 14.0))
    # The north range along the shore, and the administration wing of 2013 at its far end.
    p.append(part(s.ring([(-136.2, -35.1), (-50.1, -34.9), (-44.5, -32.4), (-42.2, -32.4), (-47.8, -25.8),
                          (-106.9, -21.1), (-130.1, -21.6)]), 0, 11.0))
    admin = [(-136.2, -35.1), (-137.9, -37.3), (-140.4, -40.6), (-143.3, -41.4), (-146.4, -41.0), (-151.4, -38.7),
             (-153.6, -38.9), (-158.4, -36.7), (-162.6, -35.7), (-166.1, -36.1), (-169.5, -37.7), (-172.5, -33.7),
             (-176.8, -31.0), (-182.0, -29.4), (-186.7, -29.7), (-186.8, -12.0), (-184.6, -10.4), (-172.6, -14.8),
             (-169.8, -16.8), (-164.6, -21.1), (-163.4, -21.3), (-159.7, -21.4), (-130.1, -21.6)]
    p.append(part(s.ring(admin), 0, 9.0))
    # The zigzag wing on the garden's west side, its blue-edged roof.
    west = [(-5.8, 120.2), (-21.8, 84.3), (-19.4, 81.8), (-16.7, 79.0), (-30.8, 70.6), (-37.4, 66.8), (-37.5, 73.5),
            (-57.0, 69.9), (-54.1, 64.5), (-58.0, 62.1), (-61.5, 60.0), (-64.1, 58.7), (-66.3, 57.7), (-69.9, 56.4),
            (-71.9, 57.9), (-69.0, 62.2), (-73.0, 69.5), (-69.4, 71.8), (-65.4, 64.8), (-62.8, 66.5), (-68.2, 76.6),
            (-46.6, 78.2), (-46.7, 80.5), (-62.7, 83.6), (-69.8, 101.0), (-38.6, 109.9), (-24.9, 99.8), (-6.4, 141.6)]
    p.append(part(s.ring(west), 0, 14.0))
    # The southwest end of the range, where it meets the zigzag.
    p.append(part(s.ring([(-6.4, 141.6), (-13.8, 154.5), (11.3, 156.2), (35.5, 138.0), (31.4, 134.0), (11.9, 114.6),
                          (6.2, 109.6), (1.9, 105.8), (-5.8, 120.2)]), 0, 10.0))
    # The curved range round the garden, facing the lake: its south and east halves.
    south = [(31.4, 134.0), (43.4, 122.6), (51.3, 110.2), (56.2, 98.6), (58.6, 86.8), (58.6, 77.8), (58.7, 73.3),
             (57.1, 68.6), (36.2, 75.2), (33.8, 75.8), (31.5, 76.4), (31.7, 77.5), (33.1, 85.0), (28.3, 97.7),
             (22.3, 106.7), (11.9, 114.6)]
    east = [(57.1, 68.6), (64.7, 64.8), (68.8, 68.5), (67.7, 59.2), (62.5, 42.4), (50.0, 23.3), (34.5, 9.1),
            (17.9, 23.3), (14.6, 32.9), (17.7, 35.3), (26.7, 42.5), (31.9, 48.0), (35.4, 62.1), (35.6, 66.5),
            (36.2, 75.2)]
    p.append(part(s.ring(south), 0, 12.0))
    p.append(part(s.ring(east), 0, 12.0))
    # The small dark pointed-roofed pavilion off the hall's southeast corner.
    p.append(part(s.ring([(34.5, 9.1), (42.6, -2.0), (45.7, -0.2), (52.2, -0.1), (49.0, -13.5), (44.7, -13.0),
                          (38.5, -14.3), (30.8, -20.4)]), 0, 9.0, 3.0, 'pyramidal'))

    def slab(a0, o0, a1, o1, z0, z1, width, thick):
        """A straight piece of ribbon from (a0, o0) at height z0 to (a1, o1) at z1."""
        da, do = a1 - a0, o1 - o0
        ln = math.hypot(da, do) or 1.0
        na, no = -do / ln * width / 2, da / ln * width / 2
        ring = s.ring([(a0 + na, o0 + no), (a1 + na, o1 + no), (a1 - na, o1 - no), (a0 - na, o0 - no)])
        return part(ring, max(0.0, min(z0, z1) - thick / 2), max(z0, z1) + thick / 2)

    # The Uluru Line: the white ribbon leaves the building at its red end and runs west over the walk to the Loop.
    ribbon = [(-62.3, 7.0, 10.0), (-73.3, 27.1, 7.5), (-82.8, 43.0, 6.0), (-98.0, 51.1, 6.0), (-110.6, 58.7, 6.0),
              (-117.6, 62.3, 6.5)]
    for (a0, o0, z0), (a1, o1, z1) in zip(ribbon, ribbon[1:]):
        p.append(slab(a0, o0, a1, o1, z0, z1, 5.0, 1.0))
    # The Loop: rising from the ribbon (white leg), over its orange crown at 30 m, down its black leg towards the garden.
    la, lo, ea, eo = -122.2, 62.6, -94.1, 81.4
    ln = math.hypot(ea - la, eo - lo)
    loop = [(0.5, 6.0), (2.5, 16.0), (5.5, 24.0), (10.5, 29.0), (18.0, 30.0), (25.0, 27.5), (29.5, 21.5), (31.5, 14.0),
            (33.0, 7.0), (ln, 0.5)]
    for (s0, z0), (s1, z1) in zip(loop, loop[1:]):
        p.append(slab(la + (ea - la) * s0 / ln, lo + (eo - lo) * s0 / ln, la + (ea - la) * s1 / ln,
                      lo + (eo - lo) * s1 / ln, z0, z1, 2.5, 1.5))
    # The ground the building covers: OpenStreetMap's outline.
    o = s.ring(OUTLINE)
    # Its mark: the Loop's crown standing over the long low building.
    mark = ['....###....',
            '..##...##..',
            '.#.......#.',
            '#.........#',
            '#.........#',
            '#.........#',
            '#.........#',
            '###########',
            '###########']
    # Seen as in the aerial from over the lake: the camera looks northwest, past the curved range to the Loop.
    return {'o': [o], 'p': p, 'v': 312, 'g': mark}
