"""Museum Brandhorst, Theresienstrasse 35a, Munich (Sauerbruch Hutton, competition 2002, opened May 2009).

Two closed volumes clad in 36,000 glazed ceramic rods: a long two-storey block down the west side of Tuerkenstrasse,
and at its north end, on the corner of Theresienstrasse, a taller head block that widens towards the north (a
trapezium in plan, its sides bent out into the crossing). One dark window band runs round both at about a third of
their height, so the house reads as two storeys; on the corner it opens into the glazed entrance.

Sources: the architects' statement (Sauerbruch Hutton, on museum-brandhorst.de) gives the long block as 98 m by 18 m
by 17 m high and the head block as 34 m by 17 m by 23 m high, the head matching Sep Ruf's apartment house across the
crossing. The outline is OpenStreetMap's (way 28026817, building=museum), and it agrees: 81 m of long block plus 17 m
of head make the 98 m, the long block is 17.6 m wide, the head 34 m across at Theresienstrasse. Esri World Imagery (an
aerial view) shows six glazed roof-light strips across the head and one long glazed band down the long block's roof,
opaque at its south end. Photographs on Wikimedia Commons ("Brandhorst-Museum - Muenchen.JPG", the long block from the
south-east; "GER Muenchen, Museum Brandhorst 0001.jpg", the head from the crossing) show the flat-topped boxes and the
band. Estimated: the band's height (about 5.5 to 8.5 m, measured off those photographs), its 0.3 m set-back, and the
roof lights' size and height (0.5 to 0.6 m).

`along` runs north-north-east (bearing 22.9) with Tuerkenstrasse, from the south end (along = -87) to the
Theresienstrasse front (along = 10.8); `out` runs square to it, east-south-east, from the forecourt on the museum
quarter's side (out = -17 at the head) to the Tuerkenstrasse side (out = 13.9, 17.2 at the head). The pin is the origin.
"""


def draw(h):
    s = h.site(22.9)
    part = h.part
    p = []
    # The long block, 17 m: rods below and above the recessed window band.
    a0, a1, o0, o1 = -86.8, -6.0, -3.6, 13.9
    p.append(part(s.box(a0, a1, o0, o1), 0, 5.5))
    p.append(part(s.box(a0 + 0.3, a1, o0 + 0.3, o1 - 0.3), 5.5, 8.5))
    p.append(part(s.box(a0, a1, o0, o1), 8.5, 17.0))
    # Its roof light: one long glazed band, the depot end at the south left closed.
    p.append(part(s.box(-72.0, -8.0, -0.5, 11.0), 17.0, 17.5))
    # The head block, 23 m, a trapezium widening to the north.
    head = [(-5.5, -13.1), (10.9, -17.0), (10.8, 17.2), (-6.6, 13.9)]
    inset = [(-5.5, -12.8), (10.9, -16.7), (10.8, 16.9), (-6.6, 13.6)]
    p.append(part(s.ring(head), 0, 5.5))
    p.append(part(s.ring(inset), 5.5, 8.5))
    p.append(part(s.ring(head), 8.5, 23.0))
    # Six glazed roof-light strips across the head.
    for i in range(6):
        a = -3.6 + i * 2.5
        p.append(part(s.box(a, a + 1.6, -13.0, 14.0), 23.0, 23.6, 0.6, 'gabled'))
    outline = s.ring([(-86.7, -3.7), (-86.9, 13.9), (-6.6, 13.9), (10.8, 17.2), (10.9, -17.0), (-5.3, -13.1),
                      (-5.7, -3.5)])
    # Its mark: the tall head on the corner beside the lower long block, the window band running round both.
    mark = ['.....######',
            '.....######',
            '.....######',
            '###########',
            '###########',
            '...........',
            '###########',
            '###########']
    # Seen from the crossing of Tuerken- and Theresienstrasse, looking south-west at the head and down the long block.
    return {'o': [outline], 'p': p, 'v': 220, 'g': mark}
