"""Villa Müller (Müllerova vila), Nad Hradním vodojemem 642/14, Prague-Střešovice: Adolf Loos with Karel Lhota,
1928 to 1930, for František and Milada Müller; a museum of the Museum of Prague since 2000.

Sources: OpenStreetMap way 31985572 ('Müllerova vila', the RÚIAN cadastral outline, Wikidata Q1468582), the Museum of
Prague's architecture page (a cuboid on a north-facing slope that falls 11 m; entrance and garage niches below road
level, on the street front and on the side by the public stair; a bay window and a framed opening at roof-terrace level
on the second front; full parapets round the living-room terrace on the Střešovická side), and Wikimedia Commons
photographs: the street front straight on and from both street corners ('Střešovice Müllerova vila 1' to '9',
'Villa-Mueller-Prag'), the north-west front from the public stair ('Villa-Mueller-Prag-4', 'Müllerova vila 2003-11-28
02'), the garden front from Střešovická ('Villa-Mueller-Prag-3', '2003-11-28 01'), the ivy-covered south-east front
('Müller villa', 'Villa Müller'), and a drone view and a view through the frame from the roof terrace ('Veduta aerea
Villa Müller', 'Inquadramento Villa Müller'). Esri imagery shows the house under a temporary roof (2025 repair), so
it gives the position only.

Plan: the cadastral outline, 18 m from the street front back towards Střešovická and 12.5 m across, with a low wing
3.3 m by 4.2 m at the north corner. No heights are published; all are estimated from the photographs, measured from the
garden and garage level beside the house (the street pavement is about 2.5 m higher): the street end rises 16 m (about
13.5 m above the pavement, as wide as it is tall); the roof terrace over the north-east third of the house is at
12 m, with a 1 m parapet on the north-west and garden sides; the attic room on the street side, the chimney beside it
(16.8 m) and the south-east wall with its framed opening (sill 13.1 m, lintel 15.3 m) rise to 16 m; the living-room
terrace in front of the garden front is 6.4 m to its parapet top, and the low wing 3.8 m. The bay window on the
south-east front (5 to 9 m, 0.8 m deep), the depth of the living-room terrace (2.8 m, outside the cadastral outline but
in the photographs) and where the frame wall ends (14.5 m from the street) are estimates.

Frame: origin at the west corner of the outline, on the street front; `along` runs north-east, from the street front
towards the garden (bearing 36.7); `out` runs south-east across the house, from the north-west front (0) to the
south-east front (12.5).
"""


def draw(h):
    s = h.site(36.7, 50.092537, 14.3783044)
    P = h.part
    p0, p1, p2 = [14.3783044, 50.092537], [14.3784513, 50.0926669], [14.3784549, 50.0926651]
    p3, p4, p5 = [14.378489, 50.0926854], [14.3785362, 50.0926627], [14.3785019, 50.0926424]
    p6, p7, p8, p9 = [14.3785962, 50.0925967], [14.3784403, 50.0924658], [14.3783119, 50.0925283], [14.3783158, 50.0925315]
    house = [p0, p1, p2, p5, p6, p7, p8, p9, p0]
    wing = [p2, p3, p4, p5, p2]
    # living-room terrace, in front of the garden front on the south-east side
    a6, o6 = s.of(p6)
    terrace = s.ring([(a6 - 0.2, 5.0), (a6 + 2.8, 5.0), (a6 + 2.8, o6), (a6 - 0.2, o6)])
    outline = [p0, p1, p2, p3, p4, p5, s.at(a6 - 0.2, 5.0), s.at(a6 + 2.8, 5.0), s.at(a6 + 2.8, o6), p6, p7, p8, p9, p0]
    def nw(a, o=0.0):    # a point `o` m in from the north-west front, `a` m from the street front
        (a0, o0), (a1, o1) = s.of(p0), s.of(p1)
        return (a, o0 + (o1 - o0) * (a - a0) / (a1 - a0) + o)

    def se(a, o=0.0):    # the same from the south-east front
        (a0, o0), (a1, o1) = s.of(p7), s.of(p6)
        return (a, o0 + (o1 - o0) * (a - a0) / (a1 - a0) - o)

    def strip(a0, a1, side, o0, o1):
        return s.ring([side(a0, o0), side(a1, o0), side(a1, o1), side(a0, o1)])

    E = s.of(p6)[0]     # the garden front, 17.6 m from the street front
    parts = [
        P(house, 0, 12.0),                                                        # the cube up to the roof terrace
        P(s.ring([s.of(p9), s.of(p8), s.of(p7), se(11.5), nw(11.5), s.of(p0)]), 12.0, 16.0),   # attic room, street side
        P(strip(11.0, 12.4, nw, 0, 1.4), 12.0, 16.8),                             # chimney
        P(strip(11.5, E, nw, 0, 0.3), 12.0, 13.0),                                # roof-terrace parapet, north-west
        P(s.ring([nw(E - 0.3), se(E - 0.3), se(E), nw(E)]), 12.0, 13.0),          # roof-terrace parapet, garden side
        P(strip(11.5, E, se, 0, 0.3), 12.0, 13.1),                                # south-east wall: frame sill, parapet
        P(strip(14.1, 14.5, se, 0, 0.3), 13.1, 16.0),                             # post closing the frame
        P(strip(11.5, 14.5, se, 0, 0.3), 15.3, 16.0),                             # lintel over the frame
        P(strip(12.0, 16.5, se, 0, -0.8), 5.0, 9.0),                              # bay window, south-east front
        P(terrace, 0, 6.4),                                                       # living-room terrace, full parapets
        P(wing, 0, 3.8),                                                          # low wing at the north corner
    ]
    g = [
        '###########',
        '###########',
        '#######...#',
        '#######...#',
        '###########',
        '#.#.###.#.#',
        '###########',
        '##.####.###',
        '#########..',
        '#..#.##.#..',
        '#########..',
    ]
    return {'o': [outline], 'p': parts, 'v': 350, 'g': g}
