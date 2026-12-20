"""Hudson River Museum, 511 Warburton Avenue, Yonkers (Glenview, Charles W. Clinton, 1877; museum wing, Richard Kaeyer of
Sherwood, Mills & Smith, 1969; entrance portal and lobby, 2000s; West Wing, Archimuse, 2023).

Sources: the Wikimedia Commons photographs "Hudson River Museum 5BBC jeh.jpg", "Hudson River Museum (53566424013).jpg"
and "Hudson River Museum and Glenview Mansion, 2009.jpg" (the entrance front from the car park to the south: a long low
board-marked concrete wall, a free-standing white square portal before the glass lobby, the planetarium dome and two
sloping glazed roof lanterns over the wall, Glenview's stone tower and slate roofs behind); "Hudson River Museum 01.JPG"
(the west side over the slope: the dome on the gallery block); the museum's rendering of the West Wing (a white block
with a glass room cantilevered towards the river); Esri satellite imagery (the courtyard between the wing and Glenview,
the dome, the West Wing's white roof, which OpenStreetMap does not map yet); OpenStreetMap's outlines of the museum
(way 654088901) and of Glenview (way 654088902). Published: the planetarium's 40-foot (12 m) dome. Estimated from the
photographs: the wall about 7 m over the entrance court, the dome's top about 15 m, the portal about 9.6 m, Glenview's
eaves 11 m and ridge 17 m, its tower to 19 m and spire to 27 m, the West Wing 10 to 13 m. The ground falls to the river
on the west, so the west side stands taller there than the model shows. `along` runs east along the entrance front
from the museum's south-west corner as mapped; `out` runs south, so the buildings lie at negative out.
"""


def draw(h):
    s = h.site(103, 40.9540862, -73.8967572)
    part = h.part
    box = s.box
    p = []
    # The 1969 wing: the long range behind the entrance wall, the east block on Warburton Avenue's side, the link north to
    # Glenview, and the west block that carries the planetarium dome.
    p.append(part(box(0, 54, 0, -20), 0, 7.0))
    p.append(part(box(54, 67.5, 0.5, -44), 0, 7.0))
    p.append(part(box(17, 22.5, -20, -47), 0, 7.0))
    p.append(part(box(-6, 17, 0, -21), 0, 8.0))
    p.append(part(s.circle(5, -12.5, 7.6), 8.0, 15.0, 6.5, 'dome'))
    # The glazed roof lanterns that show over the wall, sloping up towards the north, and two narrow skylight ridges.
    p.append(part(box(16, 25, -6, -13), 7.0, 10.0, 3.0, 'skillion'))
    p.append(part(box(36, 46, -8, -16), 7.0, 10.0, 3.0, 'skillion'))
    p.append(part(box(46, 48, -2, -15), 7.0, 8.2))
    p.append(part(box(50, 52, -2, -15), 7.0, 8.2))
    # The entrance: the glass lobby set forward of the wall, and the white portal standing before it.
    p.append(part(box(42.5, 52.5, 0, 3.5), 0, 6.0))
    p.append(part(box(40.5, 43, 4, 6.5), 0, 9.6))
    p.append(part(box(52, 54.5, 4, 6.5), 0, 9.6))
    p.append(part(box(40.5, 54.5, 4, 6.5), 8.0, 9.6))
    # The West Wing (2023): a white block on the old wing's north-west side, its taller half towards the river, with
    # a glass room thrust out from its upper floor.
    p.append(part(box(-23, 12, -21, -51), 0, 10.0))
    p.append(part(box(-23, -5, -24, -51), 10.0, 13.0))
    p.append(part(box(-27.5, -23, -40, -50), 7.0, 11.0))
    # Glenview: the stone house as mapped, its slate roof, the square tower with its tall spire on the courtyard side, and
    # the round corner turret.
    ring = [[-73.8962884, 40.9546006], [-73.8962109, 40.9545886], [-73.896124, 40.9545728], [-73.8960348, 40.9545628],
            [-73.8960038, 40.9545444], [-73.8960232, 40.9544836], [-73.8960557, 40.9544895], [-73.8960757, 40.954427],
            [-73.8960625, 40.9544082], [-73.8960967, 40.9543619], [-73.8962122, 40.9543828], [-73.8962209, 40.9543554],
            [-73.8962854, 40.9543671], [-73.8963268, 40.95438], [-73.896354, 40.9543985], [-73.8963321, 40.9544702],
            [-73.8963613, 40.9544956], [-73.8963373, 40.9545254], [-73.8963122, 40.9545299]]
    ring = ring + [ring[0]]
    p.append(part(ring, 0, 11.0))
    p.append(part(box(25, 48, -43, -64), 11.0, 17.0, 6.0, 'hipped'))
    p.append(part(box(33.5, 39.5, -40.5, -46.5), 0, 19.0))
    p.append(part(box(33.5, 39.5, -40.5, -46.5), 19.0, 27.0, 8.0, 'pyramidal'))
    p.append(part(s.circle(23.8, -53.5, 2.6, 16), 0, 15.0, 4.0, 'cone'))
    # The ground covered: the museum and Glenview as OpenStreetMap outlines them, and the West Wing, not mapped there.
    museum = [s.at(a, o) for a, o in ((0, 0), (0, -18), (-8, -18), (-8, -21), (-23, -21), (-23, -51), (12, -51),
                                      (18, -48), (18, -46), (25, -46), (25, -43), (17, -43), (17, -19), (22, -20),
                                      (22, -24), (41, -24), (41, -19), (54, -19), (54, -44), (67.5, -44), (67.5, 0.5))]
    museum.append(museum[0])
    # Seen from the car park, as in the photographs: the camera looks north at the portal, the dome and the tower.
    mark = ['.......#...',
            '.......#...',
            '......###..',
            '......###..',
            '.##..#####.',
            '####.#####.',
            '###########',
            '####.....##',
            '####.###.##',
            '####.###.##',
            '####.###.##']
    return {'o': [museum, ring], 'p': p, 'v': 13, 'g': mark}
