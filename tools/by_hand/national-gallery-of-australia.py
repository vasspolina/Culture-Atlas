"""National Gallery of Australia, Parkes Place, Canberra (Colin Madigan of Edwards Madigan Torzillo and Briggs, designed
1968 to 1972, built 1973 to 1982, opened October 1982; temporary exhibition galleries on the east side 1997; the
Australian Garden entrance and Indigenous galleries on the southwest side, opened 30 September 2010).

Sources: OpenStreetMap's outline of the building (way 27210589 with its inner courtyard 1550087446, the outer of the
building relation 21234457; it fits Esri World Imagery at zoom 19 to a few metres); that imagery for where each roof
begins and ends; Wikipedia and the Register of Significant Twentieth Century Architecture (R084) for the plan on a
triangular grid, four floors and about 23,000 m2; the Canberra Times for the height of 23 m on completion. Wikimedia
Commons photographs: "National Gallery from SW, Canberra Australia.jpg" and "National Gallery at dusk, Canberra ACT.jpg"
(the 2010 entrance and its canopy on one column, the old towers behind), "NGA extension 2010.JPG" (the stone-clad
galleries to the right of the entrance), "Western side of the NGA extension Oct 2012.JPG" (the glazed front facing the
forecourt), "National Gallery of Australia, Canberra, Australia 01.jpg" and "AUS Canberra, Central, National Gallery of
Australia 008.jpg" (the old entrance tower on piers where the bridge from the High Court lands), and "Australian
National Gallery, Canberra.jpg" (the King Edward Terrace face in the 1980s).
Published: the building stood 23 m high when completed (used for the towers). Measured from the imagery and the
outline: every plan position. Estimated from the photographs: the entrance tower 21 m, the central gallery roofs 16 and
20 m, the King Edward Terrace range 17 m, the north end 19 m, the east blocks 13 to 15 m, the 2010 entrance hall 14 m,
its glazed front 12 m, its galleries 10 m, the canopy 12.5 to 14 m. The tower positions are read from the photographs
and are approximate.
`along` runs northeast along the King Edward Terrace face (bearing 36) from the pin; `out` runs square to it, to the
southeast, into the building and on towards the car park.
"""

# OpenStreetMap's outline of the building (way 27210589), in metres along / out of the pin.
OUTLINE = [(42.9, 101.2), (36.3, 101.1), (34.2, 104.9), (56.5, 118.2), (55.4, 119.6), (53.6, 121.4), (51.6, 122.9),
           (50.0, 123.9), (50.1, 127.2), (55.4, 127.1), (55.5, 145.2), (2.5, 145.2), (2.7, 109.6), (6.0, 109.6),
           (6.1, 102.6), (20.2, 102.7), (20.2, 101.2), (19.8, 101.2), (19.8, 86.3), (18.0, 87.4), (10.7, 87.3),
           (10.7, 80.5), (7.1, 80.4), (7.3, 98.1), (-11.3, 98.0), (-11.3, 98.6), (-37.9, 98.9), (-37.8, 59.5),
           (-36.8, 59.5), (-36.7, 57.1), (-38.8, 57.1), (-38.8, 38.9), (-26.5, 39.1), (-26.4, 25.7), (14.1, 25.6),
           (22.0, 30.3), (38.6, 30.2), (38.8, 17.0), (43.8, 19.8), (43.8, 20.1), (44.8, 20.1), (46.1, 17.8),
           (74.7, 17.2), (78.3, 15.0), (78.3, 16.6), (81.6, 14.5), (90.2, 14.7), (91.4, 16.5), (94.6, 14.6),
           (95.2, 14.6), (95.1, 25.6), (95.1, 32.1), (99.4, 34.6), (92.9, 38.7), (93.0, 40.0), (84.9, 40.1),
           (84.8, 81.8), (84.3, 81.8), (84.3, 83.8), (105.6, 83.7), (105.6, 87.7), (105.7, 113.8), (88.6, 113.9),
           (81.8, 118.1), (79.3, 118.0), (79.3, 113.8), (70.2, 113.8), (70.2, 114.6), (74.4, 117.1), (74.5, 123.1),
           (63.0, 123.0), (63.2, 89.9), (64.8, 88.8), (64.9, 86.4), (61.0, 84.2), (59.8, 84.8), (42.7, 84.5)]
# The small courtyard between the old building and the 2010 wing (way 1550087446).
COURT = [(-7.0, 72.0), (-7.0, 60.0), (-5.0, 58.0), (8.0, 58.0), (8.0, 72.0)]


def draw(h):
    s = h.site(36)
    part = h.part
    box = s.box
    p = []
    # The whole footprint at the height of the lowest roofs (the 2010 galleries), round the courtyard.
    p.append([[s.ring(OUTLINE), s.ring(COURT)], 0, 10.0, 0, '', None, 0])

    # 1982: the King Edward Terrace range, facing the High Court across the road.
    p.append(part(s.ring([(14.1, 25.6), (22.0, 30.3), (38.6, 30.2), (38.8, 17.0), (74.7, 17.2), (75.0, 40.0),
                          (14.1, 40.0)]), 0, 17.0))
    # Its north end, under a low hipped roof.
    p.append(part(s.ring([(75.0, 17.2), (78.3, 15.0), (95.2, 14.6), (95.1, 32.1), (99.4, 34.6), (92.9, 38.7),
                          (75.0, 40.0)]), 0, 19.0, 2.5, 'hipped'))
    # The entrance tower where the bridge from the High Court lands: a block standing on piers over the porch.
    p.append(part(box(22.0, 38.6, 17.0, 30.3), 7.0, 21.0))
    for a in (23.0, 28.5, 32.0, 37.6):
        p.append(part(box(a - 0.6, a + 0.6, 17.0, 18.4), 0, 7.0))
    # The blank concrete towers that stand above the range: beside the entrance and at the southwest corner.
    p.append(part(box(40.0, 52.0, 30.0, 42.0), 0, 23.0))
    p.append(part(box(-24.0, -12.0, 30.0, 40.0), 0, 23.0))
    # The central galleries, and the high gallery roofs in their middle.
    p.append(part(box(14.1, 84.9, 40.0, 84.5), 0, 16.0))
    p.append(part(box(30.0, 82.0, 45.0, 75.0), 0, 20.0, 2.0, 'hipped'))
    # The gallery block between the old building and the 2010 wing.
    p.append(part(box(-10.0, 14.1, 36.0, 58.0), 0, 18.0, 2.0, 'hipped'))

    # The east side: the gallery off the courtyard, the large hipped block by the car park, and the two to the north.
    p.append(part(box(19.8, 42.9, 84.5, 101.2), 0, 15.0, 2.0, 'hipped'))
    p.append(part(box(2.5, 55.5, 104.0, 145.2), 0, 13.0, 3.0, 'hipped'))
    p.append(part(box(84.3, 105.7, 83.7, 113.8), 0, 14.0, 2.5, 'hipped'))
    p.append(part(box(63.0, 84.3, 86.0, 123.0), 0, 13.0, 2.0, 'hipped'))

    # 2010: the glazed front facing the forecourt, and the entrance hall behind its canopy.
    p.append(part(box(-26.4, 14.1, 25.6, 36.0), 0, 12.0))
    p.append(part(s.ring([(-38.8, 38.9), (-26.5, 39.1), (-26.4, 36.0), (-10.0, 36.0), (-10.0, 58.0),
                          (-38.8, 58.0)]), 0, 14.0))
    # The canopy over the forecourt corner, held on one column through its round opening.
    p.append(part(box(-46.0, -32.0, 21.0, 42.0), 12.5, 14.0))
    p.append(part(s.circle(-41.0, 30.0, 0.6, 12), 0, 12.5))

    o = s.ring(OUTLINE)
    # Its mark: the 2010 canopy on its column, the old concrete tower rising behind.
    mark = ['..##.......',
            '..###......',
            '.####......',
            '.##########',
            '.###..#..##',
            '####..#..##',
            '####..#..##',
            '####..#..##',
            '###########']
    # Seen as in the photographs from the Australian Garden: the camera looks northeast at the entrance front.
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
