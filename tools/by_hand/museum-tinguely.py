"""Museum Tinguely, Paul Sacher-Anlage 1, Basel (Mario Botta, 1993-96; opened 1996), in the Solitude park on the Rhine.

Sources: OpenStreetMap way 317500933 (the museum, from the canton's GeoDaten), 317500934 (the glazed walkway on the
river side, the 'Barca'), its two bridges 317500937 and 317501201 and the two roofs 317500938 and 722822748; the German
Wikipedia article (ground-floor hall 30 by 60 m; the river walkway raised 2.90 m above the ground floor; the motorway
side the tallest, three gallery floors, a noise screen for the park); photographs on Wikimedia Commons: "Tinguely Museum
Rhein.jpg" and "Museum Tinguely from across the Rhine in Basel, Switzerland (August 2025).jpg" (the river front: the
long glass band of the Barca under a set-back sandstone wall, the tall block at the east end), "Basel - Museum
Tinguely1.jpg" (the north-east corner: the tall block with its overhang and the round tower) and "Basel - Museum
Tinguely3.jpg" (the street front: tower, middle hall, the low wall with the name, the passage to the park).
The plan is the mapped one. Heights are estimated from the photographs: the east block about 21.5 m, the round tower
16 m, the main hall 15.5 m, the low street front and park wing 9.5 to 12 m, the Barca's glass band from 3.5 to 9.5 m.
`along` runs with the river front from the park (west) to the motorway (east); `out` runs from Grenzacherstrasse
(out = -23) south to the Rhine (the main block ends at out = 38.3, the Barca stands at out = 42 to 52).
"""


def draw(h):
    s = h.site(71)
    part = h.part
    p = []
    # The main hall between the park wing and the motorway block; its street end is low.
    p.append(part(s.box(-19.8, 7.0, -14.0, 38.3), 0, 15.5))
    p.append(part(s.box(-19.8, 7.0, -23.0, -14.0), 0, 9.5))
    # The motorway block, the tallest: the lower storey set back under an overhang.
    p.append(part(s.box(7.0, 18.8, -22.0, 37.3), 0, 6.5))
    p.append(part(s.box(7.0, 19.8, -23.0, 38.3), 6.5, 21.5))
    # The round tower on the corner of the street and the motorway.
    p.append(part(s.circle(12.0, -27.7, 4.1, 24), 0, 16.0))
    # The park wing: its two half-round turrets on the park side.
    p.append(part(s.box(-28.9, -19.8, 13.0, 38.3), 0, 12.0))
    p.append(part(s.circle(-28.9, 19.7, 4.2, 24), 0, 12.0))
    p.append(part(s.circle(-28.9, 31.6, 4.2, 24), 0, 12.0))
    # The covered passage from the street into the park, roofed by the low front wall.
    p.append(part(s.box(-28.9, -19.8, -23.0, 13.0), 4.5, 9.5))
    p.append(part(s.box(-28.9, -15.6, -32.8, -23.0), 4.2, 5.0))
    # The Barca: the long glazed walkway along the river, on its two bridges.
    barca = [(14.9, 42.4), (8.1, 43.5), (-3.9, 45.5), (-18.7, 47.9), (-32.3, 50.1), (-24.3, 51.5), (-16.1, 52.1),
             (-8.5, 51.3), (0.1, 49.5), (7.7, 46.8), (14.5, 43.4)]
    p.append(part(s.ring(barca), 3.5, 9.5))
    p.append(part(s.ring([(-23.8, 38.3), (-27.6, 49.3), (-23.9, 48.7), (-19.9, 38.3)]), 3.5, 9.5))
    p.append(part(s.ring([(10.2, 38.3), (10.9, 43.1), (8.1, 43.5), (7.7, 38.3)]), 3.5, 9.5))
    o = [s.ring([(-28.9, -23.0), (19.8, -23.0), (19.8, 38.3), (-28.9, 38.3)])]
    mark = ['........###',
            '........###',
            '###########',
            '###########',
            '#.........#',
            '#.........#',
            '###########',
            '...#...#...']
    # Seen from across the Rhine, as in the photographs: the camera looks north-north-west at the river front.
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
