"""Pennsylvania Academy of the Fine Arts, Historic Landmark Building, 118 North Broad Street, Philadelphia
(Frank Furness and George W. Hewitt, 1871-1876).

Sources: the building's Wikipedia article, which quotes the 1876 description (a front of 100 ft on Broad Street, a
depth of 258 ft on Cherry Street, top-lit galleries upstairs, an arcade of arched windows along Cherry Street); the
OpenStreetMap outline (way 333931830, 31 by 79.4 m, which matches those figures); Wikimedia Commons photographs of the
Broad Street front ("Pennsylvania Academy of the Fine Arts building.jpg", taken square on, used for the heights),
of the north-east corner (the 1876 photograph "(1197359391)" and the Frank Furness series by Commons user Smallbones),
of the Cherry Street side ("... Cherry Street walkway from east/west.jpg", "... north side detail.jpg") and a postcard
of about 1910; the Esri aerial view, which is deep in shadow and was used only for the hip lines of the tower roof.
Published: the 100 ft by 258 ft plan. Estimated from the square-on photograph (facade 31 m wide as the scale): the
central pavilion 14.5 m wide, its cornice and cresting at 20.5 m, its truncated slate hip roof to 25 m; the flanking
wings 8.25 m wide with cornices at 14 m and low glazed hip roofs to 16.5 m. Estimated from the oblique views: the depth
of the pavilion (17 m) and the wings (14 m); the Cherry Street range, a ground storey of blind pointed arches to 5.8 m,
a glazed lean-to above it rising to 8.6 m, and behind that the brick clerestory wall of the top-lit galleries to
12.5 m, with a long low skylit gable over the middle to 14.8 m; the end pavilion at the west end of Cherry Street, a little taller than the range.
The south side is a party wall with the Kennedy health centre. The Samuel M.V. Hamilton Building (128 N. Broad) stands
across Cherry Street, now a walkway, and is not joined to it, so it is not drawn here.

`along` runs down Broad Street from the Cherry Street corner (0) to the party wall (31); `out` runs west from the Broad
Street front (0) along Cherry Street to the west end (79.4).
"""


def draw(h):
    s = h.site(189.5, 39.9553158, -75.1631781)   # the corner of Broad and Cherry Streets
    part = h.part
    p = []
    # The central pavilion on Broad Street: the entrance and the great pointed window, under a truncated slate hip roof.
    p.append(part(s.box(8.25, 22.75, 0, 17), 0, 25.0, 4.5, 'hipped'))
    # The two flanking wings, with low glazed hip roofs.
    p.append(part(s.box(0, 8.25, 0, 14), 0, 16.5, 2.5, 'hipped'))
    p.append(part(s.box(22.75, 31, 0, 14), 0, 16.5, 2.5, 'hipped'))
    # The galleries behind: the clerestory walls and the low skylit roofs over the top-lit rooms.
    p.append(part(s.box(3.5, 31, 14, 79.4), 0, 12.5))
    p.append(part(s.box(8, 26, 15, 78), 12.5, 14.8, 2.3, 'gabled'))
    # Along Cherry Street: the arcaded ground storey and the glazed lean-to that slopes down to the street.
    p.append(part(s.box(0, 3.5, 14, 69.5), 0, 5.8))
    p.append([[s.box(0, 3.5, 14, 69.5)], 5.8, 8.6, 2.8, 'skillion', 9.5, 0])
    # The end pavilion at the west end of Cherry Street.
    p.append(part(s.box(0, 14, 69.5, 79.4), 0, 17.0, 2.5, 'hipped'))
    # The ground it covers, as OpenStreetMap outlines it.
    o = [[-75.1640967, 39.9554332], [-75.1641555, 39.9551588], [-75.1637482, 39.9551087], [-75.1632403, 39.9550405],
         [-75.1631781, 39.9553158], [-75.1640967, 39.9554332]]
    # Its mark: the Broad Street front, the tall pavilion with its great arched window between the two lower wings.
    mark = ['...#####...',
            '..#######..',
            '..###.###..',
            '.###...###.',
            '####...####',
            '####...####',
            '###########',
            '####.#.####',
            '####.#.####']
    # Seen from Broad Street, a little north of square on, so the Cherry Street range shows as well.
    return {'o': [o], 'p': p, 'v': 260, 'g': mark}
