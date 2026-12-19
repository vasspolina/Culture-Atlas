"""The Photographers' Gallery, 16-18 Ramillies Street, Soho: a brick Edwardian warehouse (about 1910) converted and
extended upward for the gallery by O'Donnell + Tuomey, reopened in May 2012.

On the corner of Ramillies Street (east) and Ramillies Place (north), at the foot of the steps down from Oxford
Street. The warehouse keeps its red brick and big multi-pane windows for three storeys over a ground floor faced in
black stone with a glazed cafe front; a black-rendered steel-framed extension of two tall gallery floors sits on top
and steps forward a little from the brick face. The render also runs down the corner as a pier carrying the gallery's
name, and down the south bay of the Ramillies Street front (the stair). A two-storey glazed slot lights the top
floors at the corner of the north front; a timber-slatted screen rises behind the parapet over the south part of the
Ramillies Street front. Read from photographs: the corner from the foot of the Oxford Street steps (Wikimedia Commons,
"The Photographers' Gallery, London.jpg" and "The Photographers Gallery(2).jpg") and the view along Ramillies Street
("The Photographers Gallery from Oxford Street.jpg"); the floors (basement shop, ground cafe, offices, gallery,
education, two new gallery floors) and the two-storey extension from Dezeen (May 2012).

Published: no heights or plan sizes in metres. The outline is OpenStreetMap's (way 65489529, named The Photographers'
Gallery, six levels): a rectangle 23.3 m along Ramillies Street and 10.4 m deep; it is kept. Estimated from the
photographs, against doors and storeys: the stone ground floor to 4.6 m, the brick to 15.8 m, the extension to 25.5 m
(level with the parapet of the neighbouring office on Ramillies Place), its overhang 0.4 m, the corner pier 3.2 m
wide, the south bay 4.8 m, the slatted screen 2.8 m high and set back 0.6 m; the window frames' sizes and places, read from the corner photograph.

`along` runs south-south-east (bearing 157.1) down the Ramillies Street front from the corner with Ramillies Place;
`out` runs west of that, into the building, so the Ramillies Street front is at out = 0 and the Ramillies Place front
at along = 0. The pin stands inside the building.
"""

BASE = 4.6        # the black stone ground floor
BRICK = 15.8      # the top of the warehouse brick
TOP = 25.5        # the top of the rendered extension
L, D = 23.3, 10.4


def draw(h):
    s = h.site(157.13, 51.515041, -0.1390143)
    part = h.part
    outline = s.box(0, L, 0, D)
    p = []
    # The warehouse: the stone ground floor and the three brick storeys above it.
    p.append(part(s.box(0, L, 0, D), 0, BASE))
    p.append(part(s.box(0, L, 0, D), BASE, BRICK))
    # The black render pier down the corner, standing a little proud of the brick on both fronts.
    p.append(part(s.box(-0.3, 3.2, -0.3, 3.0), BASE, BRICK))
    # The rendered south bay of the Ramillies Street front (the stair), full height.
    p.append(part(s.box(L - 4.8, L, -0.3, 4.0), 0, TOP))
    # The extension: two tall gallery floors, stepping forward over the brick on both street fronts.
    p.append(part(s.box(-0.4, L, -0.4, D), BRICK, TOP - 2.8))
    p.append(part(s.box(-0.4, 11.0, -0.4, D), TOP - 2.8, TOP))
    # Over the south part of the Ramillies Street front the parapet is a timber-slatted screen, set back.
    p.append(part(s.box(11.0, L - 4.8, 0.2, D), TOP - 2.8, TOP))
    # The pale frames of the windows set into the render, standing just proud of it: the two-storey glazed slot at
    # the top of the north front, beside the corner, and two tall windows in the south bay of the Ramillies Street front.
    p.append(part(s.box(-0.65, -0.4, 3.6, 6.4), TOP - 9.5, TOP))
    p.append(part(s.box(L - 4.5, L - 2.7, -0.55, -0.3), 10.5, 14.5))
    p.append(part(s.box(L - 2.2, L - 0.4, -0.55, -0.3), 10.5, 14.5))
    # Seen from the foot of the Oxford Street steps: the camera looks south-west at the corner.
    return {'o': [outline], 'p': p, 'v': 205,
            'g': ['###..######',
                  '###..######',
                  '###..######',
                  '###########',
                  '###.##.##.#',
                  '###.##.##.#',
                  '###########',
                  '###.##.##.#',
                  '###########',
                  '#.....#####',
                  '#.....###.#']}
