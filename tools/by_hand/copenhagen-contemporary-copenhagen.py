"""Copenhagen Contemporary: Svejsehallen, the former Burmeister & Wain welding hall, Refshalevej 173A, Refshaleøen.

B&W built the hall for its shipyard; a sign gives 1951 for the lower south end. The yard closed in 1996, and
Copenhagen Contemporary moved here from Papirøen in 2018 (about 7,000 m2 of exhibition space). The building is one long,
narrow hall, about 25 m wide and 230 m long, with a shallow barrel roof lit by a row of skylights along its crown,
standing just west of the far taller B&W Hallerne. The south end is a lower, slightly narrower hall of the same kind.
The entrance, a concrete portal carrying the rusted "CC" panel, is on the long west front, facing Refshalevej.

Where it stands: OpenStreetMap way 104736249 (name Svejsehallen, height 21, round roof 4.5 m) and building:part
1092337387 (Svejsehallen, 14 m, roof 3.5 m, start_date 1951). The record's pin (55.693412, 12.613598) lies inside
the north hall, about 110 m from its south end.

Sources: the OpenStreetMap outline and heights (used as they are), Esri World Imagery at zoom 19 (the outline sits on
the roof; the step between the two halls and the skylight row are visible, and the north hall throws the longer
shadow), and Wikimedia Commons photographs "Copenhagen Contemporary Refshaleøen.jpg" (the west front and the CC
portal, July 2018), "B&W Hallerne 2022.jpg" and "Refshaleøen (Copenhagen).jpg" (both from across Søndre
Refshalebassin, showing the curved south gable in front of B&W Hallerne). Published: footprint, the OSM heights
(21 m and 14 m) and roof rises. Estimated: the skylight sizes, and the portal's width (about 12 m) and height (about
15 m); where the portal stands along the west front is not certain and is put near the pin.

Frame: origin at the mapped south-west corner of the north hall; `along` runs north-north-east (bearing 18.34) with the
hall, `out` runs east-south-east across it.
"""


def draw(h):
    s = h.site(18.34, 55.6924871, 12.6129652)
    P = h.part
    o = s.ring([(-71.7, 1.3), (0, 1.3), (0, 0), (231.4, 0), (231.4, 24.8), (-71.7, 24.8)])
    parts = [
        # the north hall: 16.5 m walls, a 4.5 m barrel roof
        P(s.box(0, 231.4, 0, 24.8), 0, 21, 4.5, 'round'),
        # the lower 1951 south hall
        P(s.box(-71.7, 0, 1.3, 24.8), 0, 14, 3.5, 'round'),
        # the concrete entrance portal on the west front
        P(s.box(104, 116, -1.2, 0.5), 0, 15),
    ]
    # skylights along the crown of each roof
    for a in range(22, 200, 25):
        parts.append(P(s.box(a, a + 12, 10.4, 14.4), 20.2, 21.3))
    for a in (-56, -40, -24):
        parts.append(P(s.box(a, a + 9, 10.9, 14.2), 13.5, 14.4))
    g = ['...#####...',
         '.#########.',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '###########',
         '##.......##',
         '##.##.##.##',
         '##.#..#..##',
         '##.##.##.##',
         '##.......##']
    return {'o': [o], 'p': parts, 'v': 108, 'g': g}
