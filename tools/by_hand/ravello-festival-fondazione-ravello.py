"""Villa Rufolo, Piazza Duomo, Ravello: the seat and main venue of the Fondazione Ravello, which has run the Ravello
Festival since 2003 and the villa since 2007 (13th century for the Rufolo family; restored for Francis Nevile Reid
from about 1851). The festival's open-air stage over the lower garden is not drawn: it is a platform, not a building.

Sources: OpenStreetMap's outlines of the villa (way 423466547, building=villa), the Torre Maggiore (way 1364076759,
height 30) and the entrance tower (way 423466483); Esri aerial imagery, which shows the hipped tile roof of the main
house, the dark open cloister court and the flat roofs round it; photographs on Wikimedia Commons: "Fianco di Villa
Rufolo.JPG" and "Ravello Villa Rufolo.JPG" (the garden front from the south, the tower behind at the left),
"Torre Maggiore Ravello 1.JPG" and "Ravello Torre Maggiore.JPG" (the tower), "Villa Rufolo Eingangstor.JPG"
(the entrance tower). Published: the Torre Maggiore is about 30 m high (it.wikipedia, OSM). Estimated from the
photographs, with a door taken as 3.5 m: the garden front about 12 m, the main house to 18.5 m at its ridge, the house
on the east corner 16.5 m, the small pavilion with a pyramid roof at the front corner 13 m, the ranges round the cloister
8 to 10 m, the entrance tower 14 m. The site falls in terraces towards the sea; all heights are from the garden side.

`along` runs north-east along the garden front (bearing 40); `out` runs south-east towards the garden and the sea. The
origin is the record's pin, which sits by the Torre Maggiore's south-east corner, in the court the villa's outline leaves
open there. The garden front is at out = 23.5; the entrance tower on Piazza Duomo stands 60 m to the north-west.
"""


def draw(h):
    s = h.site(40)
    part = h.part
    p = []
    # The Torre Maggiore: a plain square stone shaft, the corbelled band at its head standing a little proud.
    p.append(part(s.box(-9.0, 0.6, -15.4, -6.2), 0, 28.6))
    p.append(part(s.box(-9.3, 0.9, -15.7, -5.9), 28.6, 30.0))
    # The range north-west of the cloister, behind the tower's west side.
    p.append(part(s.ring([(-29.1, -9.9), (-27.7, -17.1), (-9.0, -13.5), (-9.6, -7.1), (-15.2, -7.1), (-19.4, -8.0)]), 0, 9.0))
    # The cloister's west range, and the low west wing beyond it.
    p.append(part(s.ring([(-31.3, 1.2), (-30.3, -3.9), (-20.6, -2.0), (-19.4, -8.0), (-15.2, -7.1), (-17.0, 8.0),
                          (-29.6, 8.0)]), 0, 10.0))
    p.append(part(s.ring([(-42.1, 8.1), (-39.9, -0.6), (-31.3, 1.2), (-29.6, 11.5)]), 0, 8.0))
    # The cloister's short east range; the court itself (along -16 to -7.5, out -6 to 8) stays open.
    p.append(part(s.box(-7.6, -2.2, 1.7, 8.0), 0, 10.0))
    # The garden front's west part: the low block with the oculus and the wall with the interlaced-arch frieze.
    p.append(part(s.ring([(-32.3, 22.7), (-29.6, 11.5), (-29.6, 8.0), (-17.0, 8.0), (-17.0, 23.8), (-20.7, 24.0)]), 0, 11.5))
    # The middle of the front: the block with the pointed doorway and the one with the curved parapet, in front of the house.
    p.append(part(s.box(-17.0, 0.6, 19.5, 23.6), 0, 12.0))
    # The main house: two storeys above the front, under a hipped tile roof with the ridge along the front.
    p.append(part(s.box(-17.0, 0.6, 8.0, 19.5), 0, 18.5, 3.5, 'hipped'))
    # The house on the east corner, set back, its own hipped roof lower; the small pavilion in front of it.
    p.append(part(s.ring([(0.6, 10.4), (5.7, 11.4), (6.6, 17.5), (0.6, 17.5)]), 0, 16.5, 2.5, 'hipped'))
    p.append(part(s.ring([(0.6, 17.5), (6.6, 17.5), (7.2, 21.3), (3.9, 22.0), (0.6, 22.6)]), 0, 13.0, 2.0, 'hipped'))
    # The entrance tower on Piazza Duomo, with the pointed arch through it.
    entrance = [(-8.3, -60.4), (-8.6, -66.9), (-2.1, -67.1), (-1.8, -60.6)]
    p.append(part(s.ring(entrance), 0, 14.0))
    # The ground, as OpenStreetMap outlines the villa (with the tower) and the entrance tower.
    villa = [(1.1, -14.1), (-0.6, -5.3), (-9.9, -7.1), (-10.0, -6.2), (-15.2, -7.1), (-16.6, 0.9), (-17.8, 8.0), (-7.0, 7.9),
             (-7.7, 1.8), (-2.4, 1.6), (-2.0, 10.5), (-0.2, 10.3), (-0.3, 12.3), (5.7, 11.4), (7.2, 21.3), (3.9, 22.0),
             (-0.3, 22.9), (-15.7, 23.7), (-20.7, 24.0), (-32.3, 22.7), (-29.6, 11.5), (-42.1, 8.1), (-39.9, -0.6),
             (-31.3, 1.2), (-30.3, -3.9), (-20.6, -2.0), (-19.4, -8.0), (-29.1, -9.9), (-27.7, -17.1), (-8.6, -13.4),
             (-8.2, -15.9), (-5.5, -15.4)]
    # Its mark: the tall tower at the left, the house's hipped roofs and the low garden front to its right.
    mark = ['.##........',
            '.##........',
            '.##........',
            '.##........',
            '.##...#....',
            '.##..###...',
            '.##.#####..',
            '.##.######.',
            '###########',
            '###.#.#.###',
            '###########']
    # Seen from the garden to the south, as in the photographs: the camera looks north-north-west.
    return {'o': [s.ring(villa), s.ring(entrance)], 'p': p, 'v': 330, 'g': mark}
