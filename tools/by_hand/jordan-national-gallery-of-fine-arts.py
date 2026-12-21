"""Jordan National Gallery of Fine Arts, Jabal al-Weibdeh, Amman: Building 1, the original gallery on the north side
of the park.

The gallery (Royal Society of Fine Arts, opened 1980) occupies two buildings facing each other across the Jordan
National Gallery of Fine Arts Park (Muntazah): Building 1 on the street along the park's north edge (OSM way 178988234,
"Building 1", 6 Hosni Fareez) and Building 2 on the far side of the park, about 100 m to the south-south-west (OSM way
232958482, the 1950s house extended upward and renovated by Mohammad al-Asad's Center for the Study of the Built
Environment, opened 2005). The record's pin (31.959, 35.916, rounded) falls on Beit Nouba Street about 45 m east-north-
east of Building 1, the nearer of the two, so only Building 1 is drawn.

Sources: the OSM outline (a rectangle 16.7 m along the street front by 21 m deep, the front facing south-south-west
onto the park); the Esri aerial (a flat roof covered in rows of solar panels, a small roof structure at the north-west
corner, the outline matching OSM); the Wikimedia Commons photograph "Jordan National Gallery of Fine Arts 8.jpeg"
(the front from the south-west, by the "Husni Fareez St." sign on the garden wall): a three-storey block of pale
dressed stone with a flat top, a glass-block band at the ground floor either side of the entrance, a central column
of large windows on the two upper floors, the gallery's name in Arabic and English over the entrance, a raised ground
floor reached by a short stair from the garden, and a steel calligraphic screen standing proud of the facade on its
western half. The gallery's website gives four floors for Building 1; the fourth is taken to be a lower floor below the
garden, not visible from the front.

Published: four floors (nationalgallery.org), the plan from OSM. Estimated: ground floor raised 1.2 m above the garden,
three storeys of about 4 m, parapet to 13.6 m; the roof structure 2.6 m; screen and stair sizes from the photograph.
The rooftop panels, the garden wall and the trees are left out.

`along` runs east-south-east along the front facade from its south-west corner (bearing 105); `out` runs
south-south-west, square to it, towards the park; the facade is at out = 0 and the building lies at out -21 to 0.
"""


def draw(h):
    s = h.site(105, 31.9587851, 35.9154474)
    part = h.part
    a0, a1, o0, o1 = 0.0, 16.7, -21.0, 0.0
    p = []
    # The raised ground floor's base, then the three storeys of stone up to the parapet.
    p.append(part(s.box(a0, a1, o0, o1), 0, 1.2))
    p.append(part(s.box(a0, a1, o0, o1), 1.2, 5.4))
    p.append(part(s.box(a0, a1, o0, o1), 5.4, 9.4))
    p.append(part(s.box(a0, a1, o0, o1), 9.4, 13.2))
    p.append(part(s.box(a0, a1, o0, o1), 13.2, 13.6))
    # The stair and stair-head housing on the roof, at the north-west corner.
    p.append(part(s.box(0.6, 5.2, -20.4, -15.6), 13.6, 16.2))
    # The entrance stair rising from the garden to the raised ground floor, in two flights.
    p.append(part(s.box(6.4, 9.6, 0.0, 2.8), 0, 0.6))
    p.append(part(s.box(6.4, 9.6, 0.0, 1.4), 0.6, 1.2))
    # The stone fins standing either side of the window column on the upper floors.
    p.append(part(s.box(5.6, 6.4, 0.0, 0.3), 5.4, 13.2))
    p.append(part(s.box(11.0, 11.8, 0.0, 0.3), 5.4, 13.2))
    # The steel calligraphic screen standing a little proud of the western half of the facade.
    p.append(part(s.box(0.8, 5.6, 0.5, 0.7), 4.2, 12.4))
    # The ground the building covers, as OpenStreetMap outlines it (way 178988234).
    o = [[35.915447, 31.958785], [35.915506, 31.958967], [35.915676, 31.958927], [35.915617, 31.958746]]
    # Its mark: the front, the window column over the entrance, glass-block bands either side below.
    mark = ['###########',
            '###...#####',
            '###...#####',
            '###########',
            '###.....###',
            '###.....###',
            '###########',
            '#.##...##.#',
            '#.##...##.#']
    # Seen from the park, looking north-north-east at the front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 15, 'g': mark}
