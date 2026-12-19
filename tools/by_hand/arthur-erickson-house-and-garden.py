"""Arthur Erickson House and Garden, 4195 West 14th Avenue, Point Grey, Vancouver (a garage of about 1917-24, converted
and joined to a neighbouring single garage by Arthur Erickson, who lived there from 1957 to 2009).

Sources: Erickson's own account, quoted in a University of Oregon paper on the house (scholarsbank.uoregon.edu): a lot of
66 by 120 feet with the house on the lane and the whole garden to the south of it; a garage built to be lived in, a single
garage added next door, and the gap between them later built over as one skylit structure. The plan of the house in
Barbara Plumb, Houses Architects Live In (1977), reproduced in that paper, gives the layout: the living room at the
west end with a fireplace bay, a bathroom and kitchen strip, the dining room and the east wing reaching further into the
garden, and a greenhouse in front of the east wing. Photographs: Selwyn Pullan, 1959, from the garden (a low hipped block
with a band of windows, a gable end set behind it to the east), and Simon Scott, about 2010 (Heritage Site Finder): the
hipped block, a low flat-roofed glazed front, the east gable behind it, the cedar fence on the east side. Floor area is
published as 600 to 970 square feet; the plan drawn here is about 90 square metres. Plan sizes are measured off the 1977
plan, scaled by its furniture; heights (one storey, eaves 2.6 m, ridges 4.2 and 4.6 m) are estimated from the photographs.
OpenStreetMap maps only a small 6.6 m square at the east end. Position: the city's address point for 4195, the lane
centre line about 24 m north of it, the lot's east line about 10 m east of it (the next house, 4187, starts 2 m beyond).
`along` runs east, parallel to West 14th Avenue and the lane; `out` runs south, towards the avenue; the lane property line
is at out = -21, the east lot line at along = 10.
"""


def draw(h):
    s = h.site(91.5, 49.2602952, -123.1998473)
    part = h.part
    p = []
    # The living room: the converted garage at the west end, on the lane, with a low hipped roof running east-west.
    p.append(part(s.box(-4.7, 2.05, -21.0, -16.25), 0, 4.2, 1.6, 'hipped'))
    # The fireplace bay on its west wall.
    p.append(part(s.box(-5.2, -4.7, -19.3, -17.7), 0, 2.6))
    # The bathroom and kitchen strip, and the dining room in front of it: the built-over gap, flat-roofed and glazed.
    p.append(part(s.box(2.05, 6.0, -21.0, -17.4), 0, 2.8))
    p.append(part(s.box(-0.1, 6.0, -17.4, -14.2), 0, 2.7))
    # The east wing: the single garage next door, its gable end to the garden.
    p.append(part(s.box(6.0, 10.0, -21.0, -14.2), 0, 4.6, 1.8, 'gabled'))
    # The greenhouse in front of the east wing, low and flat.
    p.append(part(s.box(6.0, 10.0, -14.2, -11.6), 0, 2.4))
    o = s.ring([(-4.7, -21.0), (10.0, -21.0), (10.0, -11.6), (6.0, -11.6), (6.0, -14.2), (-0.1, -14.2), (-0.1, -16.25),
                (-4.7, -16.25), (-4.7, -17.7), (-5.2, -17.7), (-5.2, -19.3), (-4.7, -19.3)])
    # Its mark: the garden front, the hipped living room on the left, the low glazed link, the east gable on the right.
    mark = ['........#..',
            '.####..###.',
            '######.####',
            '#....######',
            '#....#.#..#',
            '###########']
    # Seen from the garden, as in the photographs: the camera looks north across the pond at the south front.
    return {'o': [o], 'p': p, 'v': 2, 'g': mark}
