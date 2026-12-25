"""Kunsthistorisches Museum, Vienna (Gottfried Semper and Carl von Hasenauer, 1871 to 1891).

The plan is OpenStreetMap's outline with its two inner courts, which agrees with the city of Vienna's building model
(Baukoerpermodell, open data) to about half a metre. The heights are measured: from that model and from the city's
laser surface survey (Oberflaechenmodell, 0.5 m grid), above the ground at 24.0 m on the city's datum. The balustrade
stands at 28 m all round, the end wings no higher than the ranges; behind it a glazed roof runs round both courts, its
ridge at 31.3 m and nearer the court than the street; the podium of the dome is at 31.4 m; the drum's cornice is at
46 m, the dome closes at 55.4 m, the lantern at 60 m, and the bronze Pallas Athena on it reaches 65 m; the four
tabernacles stand 41 m to their cornice and 44 m to the top. The wing between the courts has a low roof (31 m) and, where it
meets the back range, a raised strip with machinery on it (32.2 m).
Photographs from Maria-Theresien-Platz, from the west and from the south-west, and the city's aerial photograph, agree
with this. Simplified: the round roofs of the tabernacles, the balustrade and its statues, the roof lights.
`along` runs north-east along the front, towards the Ring; `out` runs south-east, away from the square, from the
dome's centre: the front stands at out = -18 to -10, the back at out = 51 to 57.
"""


def draw(h):
    s = h.site(48.1, 48.203876, 16.361605)
    part = h.part
    outline = h.mapped['o']
    # The block round its two courts, to the balustrade: the front and back ranges, the ends, the middle.
    p = [part(s.box(-70.5, 70.2, -10.6, 9.8), 0, 28.0),
         part(s.box(-70.5, 70.2, 30.4, 50.6), 0, 28.0),
         part(s.box(-70.5, -64.5, 9.8, 30.4), 0, 28.0),
         part(s.box(64.3, 70.2, 9.8, 30.4), 0, 28.0)]
    # The end wings, which step forward at front and back, at the same height.
    for a0, a1 in ((-85.3, -70.5), (70.2, 84.5)):
        p.append(part(s.box(a0, a1, -15.2, 55.0), 0, 28.0))
    # The roof round the courts, behind the balustrade: four runs that meet at the corners.
    for a0, a1, o0, o1 in ((-79.3, 79.3, -4.0, 9.8), (-79.3, 79.3, 30.4, 44.0),
                           (-79.3, -64.5, -4.0, 44.0), (64.3, 79.3, -4.0, 44.0)):
        p.append(part(s.box(a0, a1, o0, o1), 28.0, 31.3, 3.3, 'hipped'))
    # The centre pavilion of the front, up to the dome's podium, and the one at the back.
    p.append(part(s.box(-14.8, 14.7, -17.9, 14.6), 0, 31.4))
    p.append(part(s.box(-14.5, 14.2, 50.6, 56.8), 0, 28.0))
    # The wing between the courts, behind the dome (the stair hall lies in it), its low roof, and the raised strip.
    p.append(part(s.box(-14.8, 14.3, 14.6, 30.4), 0, 27.8))
    p.append([[s.box(-14.8, 14.3, 14.6, 31.5)], 27.8, 31.0, 3.2, 'gabled', None, 1])
    p.append(part(s.box(-14.8, 14.3, 31.5, 36.5), 28.0, 32.2))
    # The roof over the back pavilion, falling from the ridge to the back front.
    p.append([[s.box(-14.5, 14.2, 37.0, 55.4)], 28.0, 31.2, 3.2, 'skillion', 138.1, 0])
    # The octagonal drum and the dome, 18 m across.
    octagon = s.ring([(-3.5, -8.8), (3.7, -8.8), (8.8, -3.8), (8.8, 3.5), (3.7, 8.5), (-3.5, 8.5), (-8.9, 3.5), (-8.9, -3.8)])
    p.append(part(octagon, 31.4, 46.0))
    p.append(part(octagon, 46.0, 55.4, 9.4, 'dome'))
    # The lantern, and the bronze Pallas Athena on it.
    p.append(part(s.circle(0, 0, 2.1, 12), 54.8, 60.0, 1.6, 'dome'))
    p.append(part(s.circle(0, 0, 0.7, 8), 60.0, 65.0))
    # The four tabernacles round the dome.
    for a in (-11.6, 11.6):
        for o in (-12.0, 11.7):
            p.append(part(s.box(a - 2.9, a + 2.9, o - 2.9, o + 2.9), 31.4, 44.0, 3.0, 'dome'))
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
