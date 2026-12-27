"""Al Fahidi Fort, the Dubai Museum: a square mud and coral fort round a court, with a tower at three of its corners.

The plan is OpenStreetMap's outline and court, checked against Esri's aerial picture; the forms are from photographs on
Flickr of the south-west tower, the entrance front on the east, the drum at the north-east corner and the court. Which
corner is which is settled by the mosque's minaret, which stands to the north. No height is published where I looked:
they are estimates from doors, people and the mapped widths: walls about 7 m, the round tower 13.7 m (15 m with
its palm shelter), the square tower 10.5 m, the drum 8.2 m. The galleries dug under the yard to the south, and the yard
itself, are left out. `along` runs east-north-east (75), `out` runs toward the south.
"""


def draw(h):
    s = h.site(75, 25.2634, 55.2972)
    part = h.part
    p = []
    # The rooms round the court, and the outer wall that stands higher than their roofs. The west side is wall alone.
    p.append(part(s.ring([(-9.5, -32.9), (21.8, -33.4), (22.1, -28), (17.1, -28.1), (-9.5, -27.1)]), 0, 5.2))
    p.append(part(s.ring([(17.1, -28.1), (22.1, -28), (21.9, 1), (16.8, 1), (16.8, -2.6)]), 0, 5.2))
    p.append(part(s.ring([(-9.5, -0.1), (16.8, -2.6), (16.8, 1.4), (-9.5, 3.6)]), 0, 5.2))
    p.append(part(s.ring([(-9.5, -33.0), (21.8, -33.4), (21.8, -32.5), (-9.5, -32.1)]), 0, 6.8))
    p.append(part(s.ring([(22.2, -33), (21.9, 1.0), (21.0, 1.0), (21.3, -33)]), 0, 7.2))
    p.append(part(s.ring([(21.9, 1.0), (-9.5, 3.7), (-9.5, 2.8), (21.9, 0.1)]), 0, 7.0))
    p.append(part(s.ring([(-14.1, -28), (-13.2, -28), (-12.6, 3), (-13.5, 3)]), 0, 6.4))
    # The gate block in the east front.
    p.append(part(s.box(17.6, 23.0, -20.5, -15.0), 0, 8.8))
    # The square tower, north-west.
    p.append(part(s.box(-14.3, -8.6, -33.4, -27.4), 0, 10.5))
    # The broad drum, north-east: it narrows a little, then a parapet stands proud.
    for r, a, b in ((4.6, 0, 2.6), (4.35, 2.6, 5.2), (4.1, 5.2, 6.6), (4.25, 6.6, 8.2)):
        p.append(part(s.circle(25.6, -32.8, r, 24), a, b))
    # The round tower, south-west: a rounded skirt, then a shaft in tapering courses, and the palm shelter on top.
    ta, to = -11.7, 4.1
    for r, a, b in ((3.9, 0, 1.6), (3.75, 1.6, 2.8), (3.45, 2.8, 3.8), (3.05, 3.8, 4.7), (2.8, 4.7, 7.2), (2.6, 7.2, 9.6), (2.42, 9.6, 11.9), (2.28, 11.9, 13.7)):
        p.append(part(s.circle(ta, to, r, 24), a, b))
    p.append(part(s.box(ta - 0.3, ta + 0.3, to - 0.3, to + 0.3), 13.7, 14.7))
    p.append(part(s.box(ta - 1.7, ta + 1.7, to - 1.5, to + 1.5), 14.7, 15.0))
    o = s.ring([(-14.3, -33.4), (21.2, -33.6), (22.9, -36.4), (25.6, -37.4), (28.2, -36.7), (30.1, -34), (29.8, -31.1), (27.6, -29), (25.6, -28.3), (22.3, -29.4),
                (21.9, 1), (-8.2, 3.6), (-8.9, 6), (-10.5, 7.7), (-12.4, 7.9), (-14.3, 7), (-15.5, 5.4), (-15.4, 3.4), (-14.5, 1.7)])
    # The round tower on its skirt, with its shelter, and the wall running from it to the square tower behind.
    mark = ['.......###.',
            '........#..',
            '.......###.',
            '.......###.',
            '###....###.',
            '###....###.',
            '#.########.',
            '##########.',
            '###########',
            '###########']
    return {'o': [o], 'p': p, 'v': 25, 'g': mark}
