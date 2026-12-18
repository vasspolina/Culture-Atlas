"""Oper Köln, Offenbachplatz (Wilhelm Riphahn, opened 8 May 1957; renovated 2012-2026, reopened 24 September 2026).

The opera house fronts Offenbachplatz on its east side with a long, low limestone block of tall two-storey windows over
small balconies, topped by a set-back attic band of pierced concrete; behind it the auditorium rises as a slate-clad
polygonal drum, and behind that the stage stands between the two workshop towers (Werkstatttürme), whose outer faces
slope steeply down to the north (Glockengasse) and south (Kleiner Offenbachplatz, now Dirk-Bach-Platz), banded with
workshop windows, so that from the east or west the house ends in one great trapezoid.
Sources: OpenStreetMap (way 23566809, "Oper der Stadt Köln", one outline and no heights; way 354182179, the unnamed
block in the notch on Krebsgasse, which the 2025 photograph from Krebsgasse shows as the opera's louvred west front,
centred on the towers); Esri satellite imagery (the polygonal auditorium roof, the stage block and the towers'
shadow); Wikimedia Commons photographs by Raimond Spekking and others: "Oper Köln (4202-04).jpg" (from the east-north-
east, camera position and heading recorded), "Oper Köln, Frontalansicht mit Offenbachplatz-8419.jpg" (the east front,
from Offenbachplatz), "Oper Köln, Ansicht Kleiner Offenbachplatz-8412.jpg" (the south tower's slope over the brick
south wing), "2025-12-04-Opernhaus-Koeln-Glockengasse.jpg" (the north-east corner and the north slope),
"2025-12-04-Opernhaus-Koeln-Krebsgasse.jpg" (the trapezoid from the west), "Oper Köln Rückseite (2678-80).jpg" and
"Bundesarchiv B 145 Bild-F004426-0001, Köln, Opernhaus.jpg" (1957, from the south-east).
No heights or plan dimensions are published that I could find. All heights are estimated by perspective from the
photographs whose camera positions Commons records: the front block 13 m, its attic band 15 m, the auditorium walls
about 21 m under a low polygonal roof to 25 m, the towers 35 m and the stage between them 34 m, the slopes falling at
about 60 degrees to the 13 m wings (the ratio read from the Krebsgasse elevation). The tower tops (11 m wide each) and
the stage (22 m) are estimated from the east and east-north-east photographs. Plan positions are OpenStreetMap's
outline, which matches the imagery; the auditorium polygon and the towers' extent are read from the imagery.
Frame: `along` runs east-south-east toward Offenbachplatz, square to the front (bearing 96.4); `out` runs
south-south-west, so the Glockengasse side is at out = -27 and the south side at out = 42 to 50; the origin is the pin,
which stands on the building at the auditorium's west edge.
"""
OUTLINE_LONLAT = [[6.9504845, 50.9383732], [6.9508552, 50.9383487], [6.9515768, 50.938301], [6.9515683, 50.9382535],
                  [6.9515654, 50.938237], [6.9521082, 50.9382012], [6.952156, 50.938198], [6.9521071, 50.9379239],
                  [6.9520551, 50.9376359], [6.9520406, 50.9376368], [6.9520223, 50.937638], [6.9519701, 50.9376413],
                  [6.951472, 50.9376738], [6.95146, 50.9376112], [6.9513743, 50.9376171], [6.9507724, 50.9376578],
                  [6.9503723, 50.9376863], [6.9503635, 50.937687], [6.9503904, 50.9378337],
                  # (way 354182179, the west block in the notch, taken in)
                  [6.9504597, 50.9382287], [6.9504807, 50.9383513], [6.9504845, 50.9383732]]

FRONT, TOWER, STAGE, WING = 13.0, 35.0, 34.0, 13.0


def draw(h):
    s = h.site(96.4)
    part = h.part
    north, south = 6.4, 186.4       # the bearings the two slopes fall toward
    p = []
    # The front house on Offenbachplatz, and the pierced attic band set back on it.
    p.append(part(s.box(4.5, 46.1, -20.6, 42.4), 0, FRONT))
    p.append(part(s.box(7.5, 44.6, -18.6, 40.4), FRONT, 15.0))
    # The auditorium: a polygon pointing east, slate-clad walls and a low roof.
    hall = s.ring([(-2, -7), (19, -7), (32, 7), (32, 25), (19, 38), (-2, 38)])
    p.append(part(hall, 0, 25.0, 4.0, 'pyramidal'))
    # Wings between the auditorium and the stage, to the north and south.
    p.append(part(s.box(-3, 4.5, -27.2, -7), 0, WING))
    p.append(part(s.box(-3, 4.9, 38, 49.7), 0, WING))
    # The stage between the towers.
    p.append(part(s.box(-46, -3, 0, 22), 0, STAGE))
    # The two workshop towers: flat tops, and outer faces sloping down to the wings.
    p.append(part(s.box(-46, -3, -11, 0), 0, TOWER))
    p.append(part(s.box(-46, -3, 22, 33), 0, TOWER))
    p.append([[s.box(-46, -3, -23.7, -11)], 0, TOWER, TOWER - WING, 'skillion', north, 0])
    p.append([[s.box(-46, -3, 33, 45.7)], 0, TOWER, TOWER - WING, 'skillion', south, 0])
    # The low wings at the feet of the slopes, along Glockengasse and the south side.
    p.append(part(s.box(-46, -3, -27.2, -23.7), 0, WING))
    p.append(part(s.box(-46, -3, 45.7, 49.8), 0, 12.0))
    # The west end on Krebsgasse: the louvred block in the middle and the wings beside it.
    p.append(part(s.box(-72.5, -46, -11, 33.4), 0, 15.0))
    p.append(part(s.box(-72.6, -46, -27.0, -11), 0, 15.0))
    p.append(part(s.box(-72.5, -46, 33.4, 49.9), 0, 12.0))
    # Its mark: the two sloping towers over the drum, the front block with its five tall windows.
    mark = ['..##...##..',
            '.###...###.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the east-north-east, as in the Spekking photograph: the front and the north tower's slope.
    return {'o': [OUTLINE_LONLAT], 'p': p, 'v': 250, 'g': mark}
