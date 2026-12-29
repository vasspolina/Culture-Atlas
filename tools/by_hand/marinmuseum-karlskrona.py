"""Marinmuseum (Naval Museum), Stumholmen, Karlskrona: a long white hall built out over the water on a pier, open at both
ends behind four tall pillars under a low gable, with a lower red timber wing along its east side and the Submarine Hall
of 2014 (1,400 sq m, for HMS Neptun; the museum's site and TIFF 3/2014) beside it. The museum ships alongside are left out.

Sources: OpenStreetMap ways 88420620 (museum) and 90464716 (Ubatshallen) for the plan; Flickr photographs of the land
front, straight on and from the south-west, of the end over the water and of the west side with the three roof lanterns;
Esri World Imagery from above. No height is published. The hall's eaves at 11.7 m and ridge at 13.9 m are scaled from
people standing at the front and good to about 1 m; the red wing (8 m) and the lanterns (about 2.5 m clear of the roof)
from the same photographs. The Submarine Hall is seen only in part (its south-west corner behind the main front) and from
above: the stone base, the sloping metal skirt and the folded blue top are right in kind, their heights (4.5, 6.5 and
12.5 m) estimates. The low rooms on the wing's east side were seen only from above.
In the aerial photograph the hall lies about 5 m further south-west than OpenStreetMap has it, against the Submarine
Hall; the street map's position is kept.

`along` runs north-north-east with the hall, out over the water (bearing 24.4); `out` runs to the east-south-east. The
record's pin is on the hall.
"""


def draw(h):
    s = h.site(24.4)
    part, box = h.part, s.box
    p = []
    # The hall: walls set back at the two open ends, the gable carried on pillars, one long low roof with deep eaves.
    p.append(part(box(-52.5, 87.0, -11.5, 7.0), 0, 11.7))
    p.append(part(box(-57.5, 88.0, -11.5, 7.0), 9.4, 11.7))
    for a0, a1 in ((-57.5, -56.2), (86.7, 88.0)):
        for o in (-11.5, -5.8, -.05, 5.7):
            p.append(part(box(a0, a1, o, o + 1.3), 0, 9.4))
    p.append(part(box(-58.4, 88.8, -12.5, 8.0), 11.7, 13.9, 2.2, 'gabled'))
    # The three lanterns looking west over the harbour.
    for a in (-17.5, 13.5, 44.5):
        p.append(part(box(a, a + 12.5, -6.4, 1.5), 11.7, 15.3))
    # The red wing along the east side, and the lower rooms beyond it.
    p.append([[box(-47.2, 38.5, 7.0, 19.4)], 0, 8.4, 1.2, 'skillion', 114.4, 0])
    p.append(part(box(-20.0, -1.9, 19.4, 22.5), 0, 6.5))
    p.append(part(box(3.0, 18.7, 19.4, 31.5), 0, 6.5))
    p.append(part(box(7.5, 18.7, 31.5, 39.7), 0, 4.5))
    p.append(part(box(18.7, 32.1, 19.4, 23.1), 0, 6.5))
    # The Submarine Hall: stone base, metal skirt, and the folded top highest along its middle; low rooms on the south-east.
    base = s.ring([(-74.7, 15.6), (-47.2, 15.6), (-47.2, 19.4), (-20.0, 19.4), (-9.0, 27.5), (-9.3, 37.5), (-30, 40.5), (-72.3, 38.2)])
    p.append(part(base, 0, 4.5))
    p.append(part(s.ring([(-73.2, 18.5), (-32, 18.5), (-10, 27), (-10, 36.6), (-28, 38.6), (-71.8, 36.6)]), 4.5, 6.5))
    p.append(part(s.ring([(-72.2, 20.0), (-32, 20.0), (-11, 27.6), (-11, 35.6), (-28, 37.4), (-71.0, 35.6)]), 6.5, 9.6))
    p.append(part(s.ring([(-71.0, 23.5), (-32, 22.5), (-12, 28.0), (-12, 33.5), (-28, 35.5), (-70.0, 33.5)]), 9.6, 11.4))
    p.append(part(s.ring([(-69.0, 27.5), (-40, 26.5), (-14, 29.0), (-14, 31.5), (-40, 33.5), (-68.0, 31.5)]), 11.4, 12.5))
    p.append(part(box(-54.5, -42.0, 29.0, 35.0), 9.6, 12.9))
    p.append(part(box(-55.0, -27.5, 38.0, 44.5), 0, 3.6))
    hall = s.ring([(-58.4, -12.5), (88.8, -12.5), (88.8, 8.0), (38.5, 8.0), (38.5, 19.4), (32.1, 19.4), (32.1, 23.1),
                   (18.7, 23.1), (18.7, 39.7), (7.5, 39.7), (7.5, 31.5), (3.0, 31.5), (3.0, 19.4), (-1.9, 19.4), (-1.9, 22.5),
                   (-20.0, 22.5), (-20.0, 19.4), (-47.2, 19.4), (-49.4, 8.0), (-58.4, 8.0)])
    # The land front: the low gable on its four pillars.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#########.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.']
    return {'o': [hall, base], 'p': p, 'v': 48, 'g': mark}
