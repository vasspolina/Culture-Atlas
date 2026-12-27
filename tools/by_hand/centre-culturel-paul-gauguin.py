"""Centre culturel Paul Gauguin, Atuona, Hiva Oa: the exhibition pavilions and the rebuilt Maison du Jouir (opened 2003).

Plan: OpenStreetMap's outlines, which match the government of French Polynesia's map and aerial (Tefenua). The aerial
gives the lie of the ridges: four shingled pavilions stepping south-east, all with ridges running that way, a small one
beside them, and Gauguin's house with its ridge across. Shapes: a Flickr photograph of the entrance side with the
centre's sign, two Wikimedia Commons photographs of the house and its stair, and the commune's photographs of the inside.
No height is published. The house (about 8 m to the ridge, two floors) is scaled from its door, the first pavilion (about
7.5 m) from its mapped width; the other pavilions, seen only from above and from inside, are given the same pitch.
Which end of the house has the stair is read from the pavilion roofs behind it: the north-east end, probably.
`along` runs south-east with the ridges (bearing 141.2), `out` runs south-west, both from 9.803755555 S, 139.040794444 W.
"""


def draw(h):
    s = h.site(141.2, -9.803755555, -139.040794444)
    part = h.part
    p = []

    def hall(a0, a1, o0, o1, eave, ridge, over=0.8, across=0):
        p.append(part(s.box(a0 + over, a1 - over, o0 + over, o1 - over), 0, eave + 0.5))
        q = part(s.box(a0, a1, o0, o1), eave, ridge, ridge - eave - 0.2, 'gabled')
        q[6] = across
        p.append(q)

    # The pavilions, from the entrance side to the back.
    hall(-40.9, -29.5, -3.3, 6.3, 3.0, 7.5)
    hall(-35.8, -17.2, 5.0, 15.3, 3.0, 8.0)
    hall(-23.4, -5.3, 15.3, 25.0, 3.0, 8.0)
    hall(-10.6, 6.8, 23.0, 33.6, 3.0, 8.2)
    p.append(part(s.box(-38.6, -32.8, -9.5, -3.3), 2.6, 3.0))       # the open shelter on the way in
    for a in (-38.4, -33.3):
        p.append(part(s.box(a, a + 0.3, -9.3, -9.0), 0, 2.6))
    hall(0.8, 6.7, 13.9, 23.0, 2.6, 5.4, 0.5)                        # the wing at the back
    hall(-27.8, -19.6, -13.9, -4.9, 2.8, 6.2, 0.8, 1)               # the small pavilion
    # The Maison du Jouir: two floors under a thatched roof, a stair up to the carved door in the gable.
    p.append(part(s.box(-8.2, -1.0, -6.4, 5.6), 0, 2.5))
    p.append(part(s.box(-8.4, -0.8, -6.6, 5.8), 2.5, 2.8))
    p.append(part(s.box(-8.2, -1.0, -6.4, 5.6), 2.8, 5.0))
    p.append(part(s.box(-9.4, 0.2, -7.5, 6.6), 3.9, 8.0, 4.0, 'gabled'))
    for i in range(6):
        p.append(part(s.box(-5.2, -4.0, -9.6 + i * 0.5, -9.1 + i * 0.5), 0.4 * i + 0.2, 0.4 * i + 0.5))
    pavilions = [(-40.9, -3.3), (-38.6, -3.3), (-38.6, -9.5), (-32.8, -9.5), (-32.8, -3.3), (-29.5, -3.3), (-29.5, 5.0),
                 (-17.2, 5.0), (-17.2, 15.3), (-5.3, 15.3), (-5.3, 23.0), (0.8, 23.0), (0.8, 13.9), (6.7, 13.9), (6.8, 33.6),
                 (-10.6, 33.6), (-10.6, 25.0), (-23.4, 25.0), (-23.4, 15.3), (-35.8, 15.3), (-35.8, 6.3), (-40.9, 6.3)]
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..##...##..',
            '.##.....##.',
            '##.#####.##',
            '...#.#.#...',
            '...#.#.#...',
            '...####....',
            '...##.##...',
            '..##..##...']
    return {'o': [s.ring(pavilions), s.box(-27.8, -19.6, -13.9, -4.9), s.box(-9.4, 0.2, -9.6, 6.6)], 'p': p, 'v': 205, 'g': mark}
