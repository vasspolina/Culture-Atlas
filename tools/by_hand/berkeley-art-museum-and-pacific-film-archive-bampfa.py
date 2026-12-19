"""Berkeley Art Museum and Pacific Film Archive, 2155 Center Street, Berkeley (the University of California printing
plant, 1939; converted and extended by Diller Scofidio + Renfro, opened 31 January 2016).

The block runs from Center Street (south) to Addison Street (north), with Oxford Street and the campus on its east. The
1939 plant is an L: a long single-storey hall with a north-lit sawtooth roof of three bays along Center Street, and a
three-storey office bar at the corner, running up Oxford Street. Diller Scofidio + Renfro cut one bay out of the bend of
the L and put a torqued volume clad in stainless steel into the gap: its south end is a wedge that cantilevers over the
main entrance on Center Street and holds the cafe; it runs north between the hall and the bar and comes out on Oxford
Street north of the bar, where it holds the 232-seat theatre and ends towards Addison Street in a face carrying the
outdoor LED screen. Behind the hall, to the north, a lower block with plant on its roof.

Sources: the photographs by Iwan Baan published by Dezeen (1 February 2016: the Center Street front with the cafe
wedge, the corner of Center and Oxford, the Oxford Street front, the screen end from Addison and Oxford, an aerial view
from the campus side), Esri World Imagery for the plan (the three sawtooth bays, the steel roof, the bar's roof), and
OpenStreetMap's outline (way 396383943, tagged as approximate), which agrees with the aerial and is used as `o`.
Published: 1939 and 2016; the plant 48,000 sq ft and the new building 35,000 sq ft; galleries 18 to 28 ft (5.5 to
8.5 m) high inside, 28 ft at the top of the sawtooth trusses; the screen about 31 by 17 ft. Estimated from the
photographs: the bar 12.5 m, the hall's front 5 m and its sawtooth ridges 8.8 m, the cafe wedge from 4.6 to 11.5 m,
the steel volume about 2 m above the bar where they meet (14.5 m) and falling to 10 m at the Addison end; the block to
the north 7.5 m (not seen in a photograph from the street: from the aerial only). Plan positions from the aerial and
the mapped outline.

`along` runs north up the block, square to Center Street (bearing 351), from the pin; `out` runs east, towards Oxford
Street. The Center Street front is at along = -34 (the cafe overhangs it to -38.3), the Addison end at 36.
"""


def draw(h):
    s = h.site(351, 37.87095, -122.2664)
    part = h.part
    p = []

    def east(a):
        # the Oxford Street front is not quite square to Center Street
        return 23.7 + (a + 34) * 0.067

    # The printing hall: three sawtooth bays, each rising to the north and dropping at a north-facing skylight.
    for a0 in (-34.0, -21.4, -8.8):
        a1 = a0 + 12.6
        p.append(part(s.box(a0, a1, -35.5, 6.0), 0, 5.0))
        for i, top in enumerate((6.3, 7.5, 8.8)):
            p.append(part(s.box(a0 + 4.2 * i, a0 + 4.2 * (i + 1), -35.5, 6.0), 5.0, top))
    # Behind the hall: the lower block with the building's plant on its roof.
    p.append(part(s.box(3.8, 28.2, -16.5, 9.5), 0, 7.5))
    # The three-storey office bar at the corner of Center and Oxford.
    p.append(part(s.ring([(-34, 15.0), (-34, east(-34)), (4, east(4)), (4, 15.0)]), 0, 12.5))
    # The steel volume, south end: the glazed lobby under the cafe wedge, the wedge cantilevered over Center Street,
    # and the strip between the hall and the bar, rising to the north.
    p.append(part(s.box(-34, -28, 6.0, 15.0), 0, 4.6))
    p.append(part(s.box(-38.3, -28, 6.0, 15.0), 4.6, 11.5))
    p.append(part(s.box(-28, -14, 6.0, 15.0), 0, 12.5))
    p.append(part(s.box(-14, 4, 6.0, 15.0), 0, 13.5))
    # North of the bar it fills the frontage on Oxford Street: highest where it meets the bar, falling to the screen end.
    for a0, a1, top in ((4, 13, 14.5), (13, 21, 13.6), (21, 28, 12.4), (28, 33, 11.2), (33, 36.2, 10.0)):
        p.append(part(s.ring([(a0, 9.5), (a0, east(a0)), (a1, east(a1)), (a1, 9.5)]), 0, top))

    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[-122.2662689, 37.8706582], [-122.2667486, 37.870598], [-122.2667953, 37.8709341], [-122.2665933, 37.8709588],
         [-122.2666343, 37.871177], [-122.2663461, 37.8712125], [-122.2663451, 37.8712829], [-122.2663163, 37.871287],
         [-122.2661976, 37.8713039], [-122.2661451, 37.8713114], [-122.2660736, 37.8706837], [-122.2661958, 37.8706682],
         [-122.2661977, 37.8706489], [-122.2662, 37.870626], [-122.2662661, 37.8706188], [-122.2662677, 37.8706407],
         [-122.2662689, 37.8706582]]
    # Its mark: the Oxford Street front, the windowed bar on the left and the steel volume falling away to the right.
    mark = ['.....##....',
            '.....#####.',
            '####.######',
            '#..#.######',
            '####..#####',
            '#..#..#####',
            '####...####',
            '###########']
    # Seen from the corner of Addison and Oxford, looking south-west at the steel volume, its screen end and the bar.
    return {'o': [o], 'p': p, 'v': 215, 'g': mark}
