"""The Potter Museum of Art, University of Melbourne, Swanston Street at the corner of Masson Road, Parkville
(Katsalidis Architects, Nonda Katsalidis, opened 1998; extended into the older brick annex at its south end by Wood
Marsh Architecture, reopened 2025).

The 1998 museum faces Swanston Street with a long clad box carrying Christine O'Loughlin's relief "Cultural Rubble"
over a glazed ground floor, a recessed level above it, and on top a clad gallery tower whose north-east corner is cut
away inside a projecting square frame; a lower wing runs behind it to the west. At the south end, on Masson Road, the
Wood Marsh work takes in the heritage brick annex: a band along Swanston Street (the main foyer), clad on the street
front, and a Gothic brick wing (the cafe) behind it with gabled roofs, corner pinnacles and a chimney; the new entry is
a polished stainless-steel portal with an arched opening on the Masson Road side.

Sources: OpenStreetMap's way "The Potter Museum of Art" (the whole outline, annex included, one height of 11 m); the
Wood Marsh drawings published on ArchDaily (1:200 ground floor plan with north point, south, east and west elevations,
sections A-A and B-B) and Fergus Floyd's photographs of the portal there; and the Wikimedia Commons photograph
"Ian_potter_museum_of_art.jpg" (2006) of the Swanston Street front. No height is published. Every height here is read
off the 1:200 drawings with their scale bar: the foyer band 10.3 m to the eaves, 11.3 m to its low hipped roof; the
Gothic wing 12.3 m to the parapet, gables to 14.5 m, pinnacles 16.7 m, chimney 16.8 m; the portal 7.3 m; the relief
box from 2.6 m to 6.75 m; the recessed level to 9.9 m; the tower to 19.3 m, its cut corner from about 14.6 m up. The
depth of the tower and the height of the rear wing (16.4 m, a floor line in section A-A) are estimated from the 2006
photograph. Plan positions are the mapped outline, which matches the plan; the annex split (foyer band 21 m along the
street and 8.5 m deep, cafe wing 12.6 m by 19 m) is scaled from the plan.

`along` runs north-north-east (bearing 8) up the Swanston Street front, from the south-east corner on Masson Road
(along = 0) to the north end (along = 39); `out` is negative into the site, west, to the laneway at out = -28.7. The
1998 building starts at along = 21. The record's pin (-37.797, 144.962) is about 190 m west of the building; it stands
at about -37.79746, 144.96412.
"""

ANNEX = 21.0      # where the 1998 building begins along the street
FOYER = -8.5      # back of the foyer band; the cafe wing runs west from here
BOX_LO, BOX_HI = 2.6, 6.75
DECK = 9.9        # the recessed level's top, the tower's underside
TOWER = 19.3
CUT = 14.6        # where the tower's north-east corner is cut away


def draw(h):
    s = h.site(8, -37.7977073, 144.9642726)
    part = h.part
    outline = s.ring([
        (0.0, 0.0), (39.2, 0.0), (39.1, -9.1), (37.5, -9.1), (37.3, -28.7), (38.0, -28.6), (37.9, -33.5),
        (26.9, -33.4), (27.0, -28.7), (14.0, -28.7), (14.0, -27.7), (1.1, -27.6), (1.2, -8.4), (-0.1, -8.4)])
    p = []

    # The annex: the foyer band along Swanston Street, clad on the street, low hipped roof.
    p.append(part(s.box(-0.1, ANNEX, 0, FOYER), 0, 11.3, 1.0, 'hipped'))
    # The Gothic brick wing behind it, the cafe, with two gabled roofs running east-west behind the parapet.
    p.append(part(s.box(1.1, 14.0, FOYER, -27.7), 0, 12.3))
    p.append(part(s.box(2.0, 7.2, -9.5, -26.8), 12.3, 14.5, 2.2, 'gabled'))
    p.append(part(s.box(8.0, 13.2, -9.5, -26.8), 12.3, 14.5, 2.2, 'gabled'))
    # Pinnacles at the ends of its Masson Road front, and the chimney.
    for o in (-8.0, -27.2):
        p.append(part(s.box(1.1, 1.8, o - 0.35, o + 0.35), 12.3, 16.7))
    p.append(part(s.box(6.8, 8.0, -27.7, -26.5), 12.3, 16.8))
    # The stainless-steel portal on Masson Road, the new entry, standing proud of the brick.
    p.append(part(s.ring([(0.0, -4.0), (-1.2, -4.4), (-1.6, -5.2), (-1.6, -8.2), (-1.2, -8.9), (0.0, -9.2)]), 0, 7.3))

    # The 1998 museum: glazed ground floor and the recessed level, over its outline but standing back 3 m from the
    # street under the box and the tower.
    p.append(part(s.ring([
        (ANNEX, -3.0), (39.2, -3.0), (39.1, -9.1), (37.5, -9.1), (37.3, -28.7), (38.0, -28.6), (37.9, -33.5),
        (26.9, -33.4), (27.0, -28.7), (ANNEX, -28.7)]), 0, DECK))
    # The rear wing to the west, behind the tower.
    p.append(part(s.ring([(ANNEX, -15.0), (37.4, -15.0), (37.3, -28.7), (38.0, -28.6), (37.9, -33.5),
                          (26.9, -33.4), (27.0, -28.7), (ANNEX, -28.7)]), DECK, 16.4))
    # The long box with "Cultural Rubble", floating over the glazing and running on across the annex's front.
    p.append(part(s.box(5.2, 36.1, 0.5, -3.0), BOX_LO, BOX_HI))
    # The tower: whole up to the cut, then an L with its north-east corner taken out.
    p.append(part(s.box(23.4, 36.8, -1.0, -15.0), DECK, CUT))
    p.append(part(s.ring([(23.4, -1.0), (31.0, -1.0), (31.0, -7.0), (36.8, -7.0), (36.8, -15.0), (23.4, -15.0)]),
                  CUT, TOWER))
    # The square frame round the cut corner, standing a little out from the faces.
    p.append(part(s.box(30.6, 37.3, -0.4, -7.4), 18.5, TOWER))
    p.append(part(s.box(30.6, 37.3, -0.4, -7.4), CUT, CUT + 0.6))
    p.append(part(s.box(36.7, 37.3, -0.4, -7.4), CUT + 0.6, 18.5))
    p.append(part(s.box(30.6, 37.3, -0.4, -1.0), CUT + 0.6, 18.5))

    mark = [
        '.....######',
        '.....#.#..#',
        '.....#.####',
        '.....######',
        '.....######',
        '..#########',
        '###########',
        '#.##..#####',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 265, 'g': mark}
