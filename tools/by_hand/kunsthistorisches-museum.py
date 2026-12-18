"""Kunsthistorisches Museum, Vienna (Gottfried Semper and Carl von Hasenauer, 1871 to 1891).

OpenStreetMap outlines the palace well, with its two inner courts, and maps the dome and its four tabernacles, but
stands everything on one block 30 m high with the domes running from the ground. Here the mapped outline is kept, and
the block is rebuilt from it as ranges round the two courts, to the balustrade, with the end pavilions and the centre
pavilions a little higher; over the centre of the front the square podium, the octagonal drum, the dome and its
lantern, with the four small tabernacle domes at the podium's corners, placed where OpenStreetMap maps them.
Published: the dome about 60 m high, the front about 170 m long (the mapped outline gives 171 by 73 m). Estimated,
from the building's proportions as remembered from views across Maria-Theresien-Platz (no photograph was fetched):
the balustrade at 26 m, the pavilions at 28.5 and 31 m, the podium at 34 m, the drum to 44 m, the tabernacles to 43 m.
`along` runs north-east along the front, towards the Ring; `out` runs south-east, away from the square, from the
dome's centre: the front stands at out = -18 to -10, the back at out = 51 to 57.
"""


def draw(h):
    s = h.site(48.1, 48.203876, 16.361605)
    part = h.part
    outline = h.mapped['o']
    # The block round its two courts, to the balustrade: the front and back ranges, the ends, the middle.
    p = [part(s.box(-70.5, 70.2, -10.6, 9.8), 0, 26.0),
         part(s.box(-70.5, 70.2, 30.4, 50.6), 0, 26.0),
         part(s.box(-70.5, -64.5, 9.8, 30.4), 0, 26.0),
         part(s.box(64.3, 70.2, 9.8, 30.4), 0, 26.0)]
    # The end wings, which step forward at front and back, a little higher.
    for a0, a1 in ((-85.3, -70.5), (70.2, 84.5)):
        p.append(part(s.box(a0, a1, -15.2, 55.0), 0, 28.5))
    # The centre pavilion of the front with its attic, and the smaller one at the back.
    p.append(part(s.box(-14.8, 14.7, -17.9, 10.0), 0, 31.0))
    p.append(part(s.box(-14.5, 14.2, 50.6, 56.8), 0, 28.5))
    # The wing between the courts, behind the dome (the stair hall lies in it).
    p.append(part(s.box(-14.8, 14.3, 10.0, 50.6), 0, 27.5))
    # The square podium of the dome.
    p.append(part(s.box(-11.5, 11.5, -12.0, 11.5), 31.0, 34.0))
    # The octagonal drum and the dome, 18 m across.
    octagon = s.ring([(-3.5, -8.8), (3.7, -8.8), (8.8, -3.8), (8.8, 3.5), (3.7, 8.5), (-3.5, 8.5), (-8.9, 3.5), (-8.9, -3.8)])
    p.append(part(octagon, 34.0, 44.0))
    p.append(part(octagon, 44.0, 54.0, 10.0, 'dome'))
    # The lantern, to 60 m (the bronze Pallas Athena stands on it).
    p.append(part(s.circle(0, 0, 1.8, 12), 54.0, 60.0, 2.0, 'dome'))
    # The four tabernacles round the dome.
    for a in (-11.6, 11.6):
        for o in (-12.0, 11.7):
            p.append(part(s.box(a - 2.8, a + 2.8, o - 2.9, o + 2.9), 31.0, 43.0, 4.0, 'dome'))
    # Its mark: the long front with its end pavilions, and the dome between two tabernacles.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#.###.#..',
            '..#######..',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Maria-Theresien-Platz, looking south-east at the front.
    return {'o': outline, 'p': p, 'v': 138, 'g': mark}
