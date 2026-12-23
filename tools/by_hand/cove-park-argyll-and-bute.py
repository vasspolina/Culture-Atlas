"""Cove Park, Peaton Hill, Rosneath peninsula: the Jacobs Building (Cameron Webster Architects, opened July 2016).

Cove Park is a residency site of scattered cubes (shipping containers under turf roofs) and pods on a hillside above
Loch Long. Its one main building, the hub, is the Jacobs Building, the Artists Centre that replaced the old centre
building: offices, a meeting room, the common room, library, snug, kitchen and dining room, with two accommodation
units and their studios (Gigha and Haslam) at the top of the site. OpenStreetMap maps it as way 1324500067
("Cove Park", amenity=arts_centre), the only building there; the cubes and pods are not mapped and are not drawn.

Sources: the Cove Park development blog (coveparkdevelopment.blogspot.com, 2016), with the architects' finished
photographs and construction photographs: single-storey timber-frame sheds, larch-clad, with steep black metal pitched
roofs, gable ends; the common room under one wide pitched roof with glazed gables toward the loch; rooflights on the
long east range. Clark Contracts and Urban Realm reports (GBP 1.4m, timber kit, larch). The plan is traced from Esri
World Imagery: a narrow range running north (accommodation and studios), a wide range to the south-east (the common
room and offices) and a splayed wing to the south-west, its west wall turned about 21 degrees. The OSM outline has the
same parts but is drawn tighter than the roofs seen from above; the drawing follows the roofs.
No heights are published: eaves of about 3 m and roofs pitched at roughly 45-50 degrees are estimated from the
photographs (ridges 7 to 8.6 m). `along` runs north, `out` runs east, from the pin, which sits on the building.
"""


def draw(h):
    s = h.site(0, 56.034536, -4.854864)
    part = h.part
    p = []
    # North range: two accommodation units and their studios.
    p.append(part(s.box(4.4, 27.8, -11.2, -3.4), 0, 7.0, 4.0, 'gabled'))
    # South-east range: entrance, offices, common room, dining room; the widest roof.
    p.append(part(s.box(-27.8, 4.6, -3.6, 10.7), 0, 8.6, 5.4, 'gabled'))
    # South-west wing, splayed off the main range toward the loch.
    # Its frame starts at its north-west corner and runs SSW along the west wall; out -8 is its east wall.
    w = h.site(201, 56.034536 + 0.5 / 111320, -4.854864 - 11.2 / (111320 * 0.55937))
    p.append(part(w.box(0.0, 16.0, -8.0, 0.0), 0, 7.0, 4.2, 'gabled'))
    # The low glazed link where the three ranges meet.
    p.append(part(s.box(0.0, 6.0, -11.0, -2.0), 0, 3.4))
    # The wedge between the wing and the main range, under a low roof between the two valley gutters.
    p.append(part(s.ring([(-1.0, -3.6), (-17.0, -3.6), (-17.0, -9.6)]), 0, 3.2))
    o = [s.ring([(27.8, -11.2), (27.8, -3.4), (4.6, -3.4), (4.6, 10.7), (-27.8, 10.7), (-27.8, -3.6),
                 (-17.0, -3.6), (-17.0, -9.6)] + [s.of(w.at(16.0, 0.0)), s.of(w.at(0.0, 0.0))])]
    mark = ['...........',
            '.......#...',
            '..#...###..',
            '.###.#####.',
            '#####.#####',
            '#####.#####',
            '#.#.#.#...#',
            '#####.#####']
    # Looking north-east: the south gables and the splayed wing, as from the slope below toward the loch.
    return {'o': o, 'p': p, 'v': 40, 'g': mark}
