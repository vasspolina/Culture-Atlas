"""WA Museum Boola Bardip, Perth (Hassell and OMA, opened 21 November 2020; heritage buildings 1856 to 1913).

The new museum covers the whole block bounded by James Street Mall (south-west), Beaufort Street (east), Francis Street
(north) and Museum Street (west). It keeps five heritage buildings and sets a long, raised gallery box over them: white
perforated fins above a glazed level, with the open, covered City Room beneath it facing the Perth Cultural Centre,
and a cantilever over Hackett Hall. OpenStreetMap outlines the block well (relation 14256203, with the Old Gaol court
as its hole; the outline is kept here) but stands it as one flat block of four levels. Sources: Esri World Imagery of
the finished roofs, for where the box, the north wing, the gabled heritage roofs and the court lie; the museum's
architect's views (from Museum Street, Francis Street, James and Beaufort Streets, and the aerial over Hackett Hall
plaza); Commons photographs from 2023 of the box over the City Room with the gold-finned wall and the brick gable
of Hackett Hall beside it. Published: the cantilever over Hackett Hall, 17 m; galleries raised about 15 m over the
ground; the building has four levels (G to 3), each about twice an ordinary storey. Estimated from the photographs:
the City Room soffit at 15 m, the glazed level from 15 to 22 m, the white box from 22 m to a top at 32 m; the north
wing at 16 m; the heritage ranges at 14 to 15 m to the eaves and 19 to 20 m to the ridge; the Old Gaol at 8 m with
a 12 m ridge. The plan sizes come from the mapped outline and the aerial view. `along` runs west-north-west
along James Street Mall from the corner of James and Beaufort Streets; `out` runs north-north-east, up Beaufort
Street towards Francis Street. The box stands between along = 67 and 114.5 and between out = -15 and 70; the court
lies between along = 20 and 66, out = 13 and 43.
"""

OUTER = [[115.861488, -31.9489233], [115.8619798, -31.9491528], [115.862329, -31.9493158], [115.8623112, -31.9493432],
         [115.8623928, -31.9493812], [115.8624053, -31.9493619], [115.8625449, -31.9494271], [115.8624066, -31.9496404],
         [115.8621895, -31.9499755], [115.86214, -31.9499938], [115.8620769, -31.9499888], [115.8618973, -31.9498984],
         [115.8617302, -31.9498144], [115.8616943, -31.9498658], [115.8615962, -31.9498532], [115.8614994, -31.9498407],
         [115.8615156, -31.9498157], [115.861588, -31.949704], [115.8615638, -31.9496927], [115.8614934, -31.9498013],
         [115.8610523, -31.9495955], [115.8610596, -31.9495843], [115.8612647, -31.9492679], [115.861488, -31.9489233]]
COURT = [[115.8620762, -31.9497855], [115.8621186, -31.9497179], [115.8621002, -31.9497096], [115.8621249, -31.9496703],
         [115.8621419, -31.9496779], [115.8622175, -31.9495575], [115.8622267, -31.9495429], [115.8618522, -31.9493737],
         [115.861801, -31.9493506], [115.8617591, -31.9494173], [115.8616492, -31.9495926], [115.8620762, -31.9497855]]
GAOL = [[115.861708, -31.9495755], [115.8617566, -31.9495009], [115.861785, -31.9494927], [115.8618747, -31.949534],
        [115.8618806, -31.9495543], [115.8619597, -31.9495918], [115.861984, -31.9495866], [115.8619949, -31.9495755],
        [115.8620196, -31.9495706], [115.8620271, -31.9495572], [115.8620542, -31.9495682], [115.8620463, -31.9495822],
        [115.8620615, -31.9496035], [115.8619963, -31.9497138], [115.8619675, -31.9497217], [115.8619152, -31.9497036],
        [115.86191, -31.9496784], [115.8618251, -31.9496368], [115.8618032, -31.9496409], [115.8617159, -31.9495996],
        [115.861708, -31.9495755]]


def draw(h):
    # The frame's origin is the corner of James and Beaufort Streets.
    s = h.site(299.0, -31.949975, 115.862189)
    part = h.part
    p = []
    # The gallery box: white finned upper level over a glazed level, set back a little under it.
    p.append(part(s.box(67.0, 114.5, -15.0, 70.3), 22.0, 32.0))
    p.append(part(s.box(68.5, 113.0, -13.5, 68.8), 15.0, 22.0))
    # The cantilever over Hackett Hall, the box's upper level reaching 17 m east of its support.
    p.append(part(s.box(50.0, 67.0, -15.0, 7.0), 22.0, 32.0))
    # Under the box: the glazed foyer to the north, the gold-finned wall at the south-east corner; between them and
    # to the west the City Room stays open.
    p.append(part(s.box(70.0, 113.0, 30.0, 69.0), 0, 15.0))
    p.append(part(s.box(67.0, 76.0, -14.0, 4.0), 0, 15.0))
    # The link between the box and the court.
    p.append(part(s.box(62.0, 67.0, 7.0, 45.0), 0, 15.0))
    # The north wing on Francis Street.
    p.append(part(s.box(18.0, 67.0, 43.0, 70.0), 0, 16.0))
    # Hackett Hall (1913), its brick gable to the plaza, under the cantilever.
    p.append(part(s.box(45.0, 63.0, -13.0, 8.0), 0, 19.0, 6.0, 'gabled'))
    # The heritage range along James Street Mall, and the Jubilee Building (1899) along Beaufort Street.
    p.append(part(s.box(0.5, 45.0, -6.0, 8.0), 0, 19.0, 5.0, 'gabled'))
    p.append(part(s.box(-0.5, 15.0, 8.0, 67.0), 0, 20.0, 5.0, 'gabled'))
    # The lower range between the Jubilee Building and the court.
    p.append(part(s.box(15.0, 20.0, 13.0, 43.0), 0, 11.0))
    # The Old Gaol (1856) in the court: its mapped outline, and its pitched central block.
    p.append([[GAOL], 0, 8.0, 0, '', None, 0])
    p.append(part(s.box(39.0, 48.5, 16.0, 27.0), 0, 12.0, 4.0, 'gabled'))
    # Its mark: the long white box over the open City Room, the foyer at left, Hackett Hall's gable at right.
    mark = ['###########',
            '###########',
            '###########',
            '.#######...',
            '.###....#..',
            '.###...###.',
            '.###..#####',
            '.###..#####',
            '.###..#####']
    # From the Perth Cultural Centre, looking north-north-east at the box over the City Room and Hackett Hall.
    return {'o': [OUTER, COURT], 'p': p, 'v': 29, 'g': mark}
