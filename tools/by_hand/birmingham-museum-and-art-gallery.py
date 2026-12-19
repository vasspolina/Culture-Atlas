"""Birmingham Museum and Art Gallery, Chamberlain Square, Birmingham: the museum part of the Council House complex.
Two buildings joined by a bridge. (1) The museum and art gallery wing of 1881 to 1885 by H. R. Yeoville Thomason,
built onto the back of his Council House of 1874 to 1879 above the offices of the Gas Department: the range along
Edmund Street with the portico and pediment on Chamberlain Square and the clock tower "Big Brum" (1885) to its left.
(2) The Council House Extension of 1911 to 1919 by Ashley and Newman, north of Edmund Street between Chamberlain
Square, Great Charles Street and Margaret Street, with the Gas Hall and the Feeney galleries; the pin stands on it.
(3) The bridge on a broad segmental arch that joins them across the end of Edmund Street.

The line against the Council House: the museum wing ends where OpenStreetMap divides way 28288365 ("Birmingham Museum
& Art Gallery") from way 25078214 ("Council House"), and the Council House itself (Victoria Square front, its 29 m dome,
the courtyard between) is not drawn. On Chamberlain Square that line falls at out 89, a few metres right of the
portico; behind it, it runs round the north side of the Council House courtyard (out 82 to 89) and comes out at out
103 on the Eden Place end. The facade runs on unbroken across that line, so it is OpenStreetMap's division, not one
a photograph shows.

Sources: OpenStreetMap ways 28288366 (Council House Extension, 4 levels, height 20), 649726575 (its dome, top 27 m,
5 m dome), 49023587 (the bridge, 6 to 11 m), 28288365 (the museum wing, 6 levels) and 458111530 (Big Brum, height
46.4 m, 7 m pyramidal roof), whose outlines are kept; Wikipedia "Council House, Birmingham" and "Big Brum" (dates,
architects; the tower 135 ft in the infobox), Open Plaques (152 ft 4 in from the pavement, which matches the 46.4 m
mapped); the Historic England list entry 1210333 as quoted by British Listed Buildings (Extension two storeys plus
basement and attic, giant order over a rusticated ground floor; bridge on a segmental arch; museum "a tall clock
tower with tiled roof" beside a two-storeyed portico with pediment). Photographs (Wikimedia Commons, Geograph):
"Birmingham Museum and Art Gallery by Chamberlain Square" 8036190 (the Chamberlain Square front: tower, portico,
bridge) and "Birmingham Museum and Art Gallery" 8021656 (the Extension from the west, balustraded parapet and its
dome on a drum, the tower behind); Esri aerial imagery for the roofs (the Extension's slate ranges round light wells,
the museum's skylit gallery roofs).

Published: Big Brum 46.4 m (152 ft 4 in); the plans (mapped). Estimates from the photographs: museum cornice 18 m,
hipped roofs to 22.5 to 23 m; tower shaft and clock stage to 38 m, tiled pyramid to 44.5 m, lantern to 46.4 m;
portico 17 m with its pediment to 21 m; Extension parapet 17 m with slate roofs to 20.5 m, dome drum to 22 m and
dome to 27 m (the mapped top); bridge 6 to 12 m. The Extension's light wells are placed from the aerial.

`along` runs north-east (bearing 46.8) with Edmund Street, from the pin (52.48081, -1.90422); `out` runs square to
it, to the south-east. The Extension lies between out -62 (Great Charles Street) and 39 (Edmund Street), from along
-45 (Chamberlain Square) to 47 (Margaret Street); the bridge spans out 39 to 57 at along -16 to -8; the museum wing's
Edmund Street front is at out 56 to 59, its Chamberlain Square front at along -30, Big Brum at its north-west
corner, along -30 to -22, out 59 to 67.5.
"""

EXTENSION = [
    [-1.905075, 52.4810028], [-1.9050572, 52.4809928], [-1.9049035, 52.4811017], [-1.9049218, 52.4811113],
    [-1.9049078, 52.4811212], [-1.9048811, 52.4811402], [-1.904849, 52.481163], [-1.9048403, 52.4811692],
    [-1.9047587, 52.4812271], [-1.9047435, 52.4812191], [-1.9045951, 52.4813245], [-1.9046098, 52.4813322],
    [-1.9046049, 52.4813357], [-1.9044421, 52.4814519], [-1.9041825, 52.4813112], [-1.9040892, 52.4812607],
    [-1.9038896, 52.4811525], [-1.9035533, 52.4809703], [-1.9033188, 52.4808433], [-1.9033738, 52.4808118],
    [-1.9035874, 52.4806894], [-1.9037994, 52.4805679], [-1.9038359, 52.480547], [-1.903871, 52.4805268],
    [-1.9039102, 52.4805044], [-1.9040002, 52.4804528], [-1.9041175, 52.4803857], [-1.9041859, 52.4803465],
    [-1.9043581, 52.4804339], [-1.9043472, 52.4804418], [-1.9044413, 52.4804897], [-1.9044704, 52.4805046],
    [-1.9044996, 52.4805195], [-1.9045926, 52.480567], [-1.9046034, 52.4805591], [-1.9048162, 52.4806673],
    [-1.904805, 52.4806754], [-1.9048971, 52.480723], [-1.9049261, 52.480738], [-1.9049551, 52.4807529],
    [-1.9050461, 52.4807999], [-1.9050574, 52.4807919], [-1.9052413, 52.4808848], [-1.905075, 52.4810028]]

BRIDGE = [
    [-1.9040002, 52.4804528], [-1.9038195, 52.4803357], [-1.9037322, 52.4803856], [-1.9039146, 52.4804948],
    [-1.903905, 52.4805011], [-1.9039102, 52.4805044], [-1.9040002, 52.4804528]]

MUSEUM = [
    [-1.9038895, 52.480294], [-1.9038195, 52.4803357], [-1.9037322, 52.4803856], [-1.9037034, 52.4804024],
    [-1.9036635, 52.4804257], [-1.903639, 52.48041], [-1.9035989, 52.4804334], [-1.903607, 52.4804386],
    [-1.9035829, 52.4804525], [-1.9035589, 52.4804665], [-1.9035508, 52.4804613], [-1.903528, 52.4804746],
    [-1.9034561, 52.4805164], [-1.9032427, 52.4806404], [-1.9032191, 52.4806542], [-1.9032266, 52.480659],
    [-1.9032026, 52.4806729], [-1.9031786, 52.4806869], [-1.9031711, 52.4806821], [-1.9031371, 52.4807018],
    [-1.9031615, 52.4807173], [-1.9031384, 52.4807312], [-1.9031152, 52.4807451], [-1.9031199, 52.480748],
    [-1.9031132, 52.4807519], [-1.9030313, 52.4808002], [-1.9030267, 52.4807973], [-1.9029873, 52.4808211],
    [-1.9029511, 52.480818], [-1.9028594, 52.4807513], [-1.9028739, 52.4807443], [-1.90275, 52.4806518],
    [-1.9027276, 52.4806358], [-1.9027119, 52.480644], [-1.9026762, 52.480618], [-1.9026405, 52.480592],
    [-1.9026553, 52.4805842], [-1.9025377, 52.4805004], [-1.9025461, 52.4804961], [-1.9027244, 52.4804015],
    [-1.902861, 52.4804846], [-1.9029646, 52.4804255], [-1.9030404, 52.4804748], [-1.9030426, 52.4804758],
    [-1.9032929, 52.4803224], [-1.9034331, 52.4802365], [-1.903373, 52.4802001], [-1.9034358, 52.4801616],
    [-1.9036045, 52.4800664], [-1.9036348, 52.4800855], [-1.9036689, 52.4800704], [-1.9037063, 52.4800931],
    [-1.9037618, 52.4801272], [-1.9037951, 52.4801477], [-1.9038517, 52.4801951], [-1.9038708, 52.4801859],
    [-1.903895, 52.4802045], [-1.903907, 52.4802137], [-1.9039386, 52.480238], [-1.903943, 52.4802417],
    [-1.9039002, 52.4802623], [-1.9038688, 52.4802773], [-1.9038895, 52.480294]]


def draw(h):
    s = h.site(46.8, 52.48081, -1.90422)
    P = h.part
    parts = []
    # Council House Extension: perimeter ranges round light wells, parapet 17 m, slate roofs to 20.5 m
    ext = [
        [(-44.8, -53.5), (37.9, -62.4), (39.6, -44), (-43.2, -40)],      # Great Charles Street range
        [(-35.2, 26), (45.9, 26), (47.1, 39.1), (-33.6, 39.2)],          # Edmund Street range (the Gas Hall)
        [(-43.2, -40), (-29, -40), (-29, 26), (-35.2, 26)],              # Chamberlain Square range
        [(26.5, -44), (39.6, -44), (45.9, 26), (32.8, 26)],              # Margaret Street range
        [(-29, -13), (26.5, -13), (26.5, -1), (-29, -1)],                # cross range
        [(-17, -44), (-7, -44), (-7, -13), (-17, -13)],                  # inner ranges
        [(0, -44), (10, -44), (10, -13), (0, -13)],
        [(-17, -1), (-7, -1), (-7, 26), (-17, 26)],
        [(3, -1), (13, -1), (13, 26), (3, 26)],
    ]
    for r in ext:
        parts.append(P(s.ring(r), 0, 20.5, 3.5, 'hipped'))
    parts.append(P(s.circle(-30.2, -7.9, 6.6), 15, 22))                  # drum
    parts.append(P(s.circle(-30.2, -7.9, 6.2), 22, 27, 5, 'dome'))       # dome
    parts.append(P(s.circle(-30.2, -7.9, 1.2, 12), 27, 28.5))            # lantern finial
    # the bridge over Edmund Street
    parts.append(P(s.ring([(-16.4, 39.2), (-8.0, 39.2), (-8.2, 57.1), (-16.4, 57.1)]), 6, 12))
    # museum wing of 1881-85: cornice 18 m, hipped roofs
    parts.append(P(s.box(-12, 45, 56.8, 82.5), 0, 22.5, 4.5, 'hipped'))          # Edmund Street galleries
    parts.append(P(s.ring([(-29.7, 59.2), (-12, 57.1), (-12, 89), (-26.2, 88.9), (-29.1, 85.6),
                           (-29.5, 73.5)]), 0, 23, 5, 'hipped'))                     # Chamberlain Square block
    parts.append(P(s.box(-12, -4.7, 82.5, 88.9), 0, 18))
    parts.append(P(s.box(32.7, 45, 81.8, 89.5), 0, 18))
    parts.append(P(s.ring([(43, 56.6), (61.8, 56.3), (63.3, 58.2), (62.8, 67.9), (61.4, 91), (59.5, 103.2),
                           (42.8, 102.6), (42.4, 89.5), (43, 89.5)]), 0, 23, 5, 'hipped'))  # Eden Place end
    parts.append(P(s.box(-33.5, -29.5, 71, 85), 0, 21, 4, 'gabled'))              # portico and pediment
    # Big Brum
    tower = [(-22.2, 59.6), (-22.9, 67.5), (-30.3, 66.9), (-29.6, 59.0)]
    parts.append(P(s.ring(tower), 0, 38))
    parts.append(P(s.ring([(-22.6, 60.0), (-23.2, 67.1), (-29.9, 66.5), (-29.3, 59.4)]), 38, 44.5, 6.5, 'pyramidal'))
    parts.append(P(s.box(-27.4, -25.2, 62.2, 64.4), 44, 46.4))                   # lantern
    return {
        'o': [EXTENSION, BRIDGE, MUSEUM],
        'p': parts,
        'v': 50,
        'g': ['....#......',
              '...###.....',
              '...###.....',
              '...#.#.....',
              '...###.....',
              '...###..#..',
              '...###.###.',
              '.#########.',
              '.#.#.#.#.#.',
              '.#.#.#.#.#.',
              '###########'],
    }
