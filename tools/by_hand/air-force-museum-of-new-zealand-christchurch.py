"""Air Force Museum of New Zealand (Te Whakairinga Mutu), 45 Harvard Avenue, Wigram, Christchurch, New Zealand, on the old
Wigram air base. The museum opened on 1 April 1987: a low entrance pavilion clad in ribbed metal, with a pyramid roof and
a lantern over its middle, joined to the older No. 1 Hangar (the Aircraft Hall) under a long curved roof. The wing beside
them, the Therese Angelo Wing, 6,500 square metres by Warren and Mahoney, was completed in January 2013: a long, low-gabled
hall that bends at its north end to stand square with the pavilion and ends in a wall of glass set back under the roof.

Sources: OpenStreetMap ways 292960985 (pavilion), 26599953 (Aircraft Hall), 292960992 and 292960993 (the wing and its
workshops), kept for the plan; the open 1 m lidar of Christchurch, 2020-2021 (LINZ), read in both frames below; Esri World
Imagery; the visitors' plan of Venues Otautahi, which shows what belongs to the museum; photographs of the front (Venues
Otautahi, NZ Venues, Discovery Wall, Wikimedia Commons) and of the wing's glass end (Contech).

Measured from the lidar, above the ground: pavilion 6.1 to 6.6 m, pyramid from 6.4 to 10.3, lantern to 13.4; Aircraft Hall
10.9 at the crown, about 6.4 at the eaves, its low side 3.2 to 5; the wing 9.7 at the eaves and 11.7 on the ridge, its
workshops 8.3, 5.2 and 4.0. Estimates: how far the glass end is set back (7 m), the number of its posts, and the depth of
the two canopies over the entrance. The wing's south end, which is hipped very slightly, is drawn as a plain gable.
The building tagged "Headquarters" against the hall's west side is not on the visitors' plan and is left out, as are the
hangars further south. The hall planned for the Hercules and the Orion is not drawn:
no source read shows it built.

Two frames. `n` is the pavilion's: `along` runs along its front (bearing 104, east-south-east) and `out` to the back, from
its middle, -43.546528, 172.547645. `s` is the hangars': `along` runs across them (bearing 82.4) and `out` to the south,
from -43.5473, 172.548.
"""

PAVILION = [(-23.4, -13), (-17.6, -13), (-17.6, -16.8), (-13.6, -16.8), (-13.6, -22.8), (11, -22.8), (11, -18.4), (17.6, -18.4),
            (17.6, -13), (21.6, -13), (21.6, 12.4), (12.2, 12.4), (12.2, 21.4), (8.4, 21.4), (8.8, 38.4), (-8.3, 45.3), (-8.6, 22.4),
            (-13, 22.4), (-13, 17), (-17.6, 17), (-17.6, 12.8), (-23.4, 12.8)]


def draw(h):
    n = h.site(104, -43.546528, 172.547645)
    s = h.site(82.4, -43.5473, 172.548)
    part = h.part
    p = []

    # The entrance pavilion: the middle, the set-back sides, the front box in two halves with the door between.
    p.append(part(n.box(-13.6, 12.2, -17, 21.4), 0, 6.2))
    p.append(part(n.box(-23.4, -13.6, -13, 12.8), 0, 6.5))
    p.append(part(n.box(12.2, 21.6, -13, 12.4), 0, 6.3))
    p.append(part(n.box(-17.6, -13.6, -16.8, -13), 0, 6.0))
    p.append(part(n.box(11, 17.6, -18.4, -13), 0, 6.0))
    p.append(part(n.box(-17.6, -13.6, 12.8, 17), 0, 6.0))
    p.append(part(n.box(-13.6, -5.9, -22.8, -17), 0, 6.5))
    p.append(part(n.box(3.3, 11, -22.8, -17), 0, 6.5))
    p.append(part(n.box(-5.9, 3.3, -21.6, -17), 0, 5.6))
    p.append(part(n.box(-5.9, 3.3, -24.4, -17), 5.6, 6.2))
    p.append(part(n.box(-6.3, 3.7, -26.4, -21.6), 2.7, 3.3))
    # The raised strips on its roof, along the front and down the east side.
    p.append(part(n.box(-9, 13.2, -18.9, -16.6), 6.2, 7.4))
    p.append(part(n.box(11, 13.2, -16.6, 12), 6.2, 7.4))
    # Pyramid and lantern.
    p.append(part(n.box(-13.2, 10.0, -13.2, 10.0), 6.2, 12.4, 6.2, 'pyramidal'))
    p.append(part(n.box(-5.1, 1.9, -5.1, 1.9), 9.9, 11.8))
    p.append(part(n.box(-5.7, 2.5, -5.7, 2.5), 11.8, 13.5, 1.6, 'pyramidal'))
    # The link back to the Aircraft Hall, and the low passage to the wing.
    p.append(part(n.ring([(-8.6, 21.4), (8.4, 21.4), (8.8, 38.4), (-8.3, 45.3)]), 0, 6.7))
    p.append(part(n.box(21.6, 25.8, -12, 12.4), 0, 3.4))

    # The Aircraft Hall (No. 1 Hangar), its low east side, its west annexe and the passage to the wing.
    p.append(part(s.box(-54.5, -13.2, -50, 29.8), 0, 10.9, 4.5, 'round'))
    p.append(part(s.box(-13.2, -5.4, -50, 29.8), 0, 5.0, 1.8, 'skillion'))
    p[-1][5] = 82.4
    p.append(part(s.box(-63.2, -54.5, -17.8, -4.4), 0, 3.5))
    p.append(part(s.box(-5.4, -0.2, 1.1, 6.8), 0, 3.0))

    # The 2013 wing: the bent north end, with the glass set back under its roof, and the long hall.
    glass = -13.5
    p.append(part(n.ring([(25.9, glass), (62.4, glass), (63.4, 15.5), (27.3, 22.7)]), 0, 9.7))
    p.append(part(n.box(25.8, 62.5, -20.5, glass), 8.9, 9.7))
    p.append(part(n.box(25.8, 26.6, -20.5, glass), 0, 8.9))
    p.append(part(n.box(61.7, 62.5, -20.5, glass), 3.2, 8.9))
    for i in range(1, 8):
        a = 26.6 + 35.1 * i / 8
        p.append(part(n.box(a - .15, a + .15, glass - .4, glass), 0, 8.9))
    p.append(part(n.ring([(25.8, -20.5), (62.5, -20.5), (63.4, 15.5), (27.3, 22.7)]), 9.7, 11.7, 2.0, 'gabled'))
    p[-1][6] = 1    # the ridge runs back from the glass
    p.append(part(s.box(0, 36.3, -57.8, 33), 0, 11.7, 2.0, 'gabled'))
    # Its workshops on the east.
    p.append(part(s.box(36.3, 61, -41, -32), 0, 4.0))
    p.append(part(s.box(36.3, 61, -32, 9.6), 0, 8.3, 0.9, 'gabled'))
    p.append(part(s.box(61, 70.9, -57.5, 26), 0, 5.2))
    return {
        'o': [n.ring(PAVILION),
              s.box(-54.5, -5.4, -50, 29.8),
              n.ring([(25.8, -20.5), (62.5, -20.5), (63.4, 15.5), (27.3, 22.7)]),
              s.ring([(0, -57.8), (36.3, -51.3), (36.3, -41), (61, -41), (61, -57.5), (70.9, -57.5), (70.9, 26), (61, 26), (61, 9.6),
                      (36.3, 9.6), (36.3, 33), (0, 33)])],
        'p': p,
        'v': 168,    # looking south at the entrance and the glass end of the wing, the long roofs behind
        'g': [
            '.....#.....',
            '....###....',
            '...........',
            '...#####...',
            '..#######..',
            '.#########.',
            '...........',
            '####...####',
            '####.#.####',
            '####.#.####',
        ],
    }
