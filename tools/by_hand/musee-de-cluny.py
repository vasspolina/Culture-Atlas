"""Musée de Cluny, Paris: the Hôtel de Cluny (built for the abbots of Cluny, about 1485 to 1510), the Gallo-Roman baths
(Thermes de Cluny, about 200 AD) it was built against, and the entrance pavilion by Bernard Desmoulin (2018).

OpenStreetMap maps the whole group as one building, cut into building parts (ways 41874779 and 1132441554 to
1132441568, the pavilion 1174834795) with no heights; the outline and the parts line up with Esri satellite imagery,
so their rings are kept. Heights are estimates from photographs (Wikimedia Commons: the garden front with the chapel,
the cour d'honneur with its arcaded east wing and stair turret) and from the satellite view, except the frigidarium,
whose vault is published at 14.5 m inside (Ministère de la Culture); its outer roof is put at 19 m.

The Hôtel is laid out by hand in a frame at the west corner of its main block's court front: `along` runs east-south-
east (bearing 105.7) along the logis, `out` runs south-south-west into the cour d'honneur and toward rue du Sommerard.
Logis: along -5.6 to 32, out -9.7 to 0, two storeys (eaves about 10 m) under a tall slate roof (ridge about 17 m).
East wing (the arcaded gallery): along 32 to 42, out -9.7 to 10. The chapel stands out into the garden on the north,
along 0 to 9.3, out -24 to -9.7. The stair turret stands on the court front. The crenellated wall closes the court
on rue du Sommerard. West of the Hôtel, from the parts: the frigidarium hall under its roof, a tiled hall south of it,
the low ruin walls of the west caldarium along boulevard Saint-Michel, and Desmoulin's pavilion at the corner of
boulevard Saint-Michel and rue du Sommerard (3 levels, metal roof; about 12 m, estimated).
"""

OUTLINE = [[2.344405, 48.850329], [2.344466, 48.850473], [2.34404, 48.850556], [2.344037, 48.850571], [2.344068, 48.850627], [2.344087, 48.850633], [2.344087, 48.85064], [2.344079, 48.850646], [2.344094, 48.850681], [2.344085, 48.850684], [2.344078, 48.850675], [2.343997, 48.850697], [2.344004, 48.850708], [2.343993, 48.850711], [2.343987, 48.850701], [2.343974, 48.850704], [2.34397, 48.850699], [2.343914, 48.850714], [2.343912, 48.850723], [2.343682, 48.850783], [2.34373, 48.850867], [2.343718, 48.850869], [2.343699, 48.850836], [2.343567, 48.85087], [2.343585, 48.850904], [2.34357, 48.850908], [2.343523, 48.850827], [2.343389, 48.85086], [2.343335, 48.850768], [2.343316, 48.850734], [2.343093, 48.850782], [2.34305, 48.85069], [2.343169, 48.850661], [2.343191, 48.850699], [2.343216, 48.850693], [2.34324, 48.850726], [2.343343, 48.850699], [2.343324, 48.850667], [2.343357, 48.850657], [2.343271, 48.850508], [2.343391, 48.850474], [2.343448, 48.850458], [2.34356, 48.850425], [2.343542, 48.850395], [2.34371, 48.850331], [2.343774, 48.85032], [2.343863, 48.850321], [2.343864, 48.850344], [2.343793, 48.850344], [2.343884, 48.850494], [2.344145, 48.850446], [2.344137, 48.850427], [2.344148, 48.850412], [2.344168, 48.850408], [2.344193, 48.850415], [2.344203, 48.850436], [2.344304, 48.850415], [2.344298, 48.850398], [2.344308, 48.850395], [2.344279, 48.850327], [2.344405, 48.850329]]

# Building parts from OpenStreetMap, [lon, lat].
FRIGIDARIUM = [[2.343473, 48.850839], [2.343396, 48.85071], [2.343576, 48.850665], [2.343684, 48.850638], [2.343757, 48.850763], [2.343682, 48.850783], [2.343711, 48.850833], [2.343699, 48.850836], [2.343567, 48.85087], [2.34355, 48.850874], [2.343523, 48.850827], [2.343473, 48.850839]]
TILED_HALL = [[2.343576, 48.850665], [2.343448, 48.850458], [2.34356, 48.850425], [2.343684, 48.850638], [2.343576, 48.850665]]
LINK_SOUTH = [[2.343668, 48.850612], [2.343846, 48.850568], [2.34381, 48.850508], [2.343792, 48.850476], [2.34371, 48.850331], [2.343542, 48.850395], [2.34356, 48.850425], [2.343668, 48.850612]]
LINK_STRIP = [[2.343684, 48.850638], [2.343922, 48.850582], [2.343907, 48.850553], [2.343668, 48.850612], [2.343684, 48.850638]]
NORTH_ANNEX = [[2.343757, 48.850763], [2.343684, 48.850638], [2.343922, 48.850582], [2.343987, 48.850701], [2.343757, 48.850763]]
WEST_WING = [[2.343792, 48.850476], [2.343866, 48.850463], [2.343793, 48.850344], [2.343774, 48.85032], [2.34371, 48.850331], [2.343792, 48.850476]]
WEST_WING_END = [[2.343793, 48.850344], [2.343864, 48.850344], [2.343863, 48.850321], [2.343774, 48.85032], [2.343793, 48.850344]]
WEST_WING_LINK = [[2.34381, 48.850508], [2.343792, 48.850476], [2.343866, 48.850463], [2.343884, 48.850494], [2.34381, 48.850508]]
CORNER_HOUSE = [[2.343191, 48.850699], [2.343169, 48.850661], [2.34305, 48.85069], [2.343093, 48.850782], [2.34322, 48.850755], [2.343191, 48.850699]]
RUIN_EAST = [[2.343367, 48.850717], [2.343316, 48.850734], [2.343389, 48.85086], [2.343473, 48.850839], [2.343396, 48.85071], [2.343367, 48.850717]]
RUIN_WEST = [[2.34322, 48.850755], [2.343191, 48.850699], [2.343216, 48.850693], [2.34324, 48.850726], [2.343343, 48.850699], [2.343324, 48.850667], [2.343357, 48.850657], [2.343335, 48.850667], [2.343367, 48.850717], [2.343316, 48.850734], [2.34322, 48.850755]]
BUTTRESSES = [[[2.34357, 48.850908], [2.34355, 48.850874], [2.343567, 48.85087], [2.343585, 48.850904], [2.34357, 48.850908]],
              [[2.343718, 48.850869], [2.343699, 48.850836], [2.343711, 48.850833], [2.34373, 48.850867], [2.343718, 48.850869]]]
PAVILION = [[2.343448, 48.850458], [2.3435, 48.850541], [2.343544, 48.850612], [2.343477, 48.850628], [2.343357, 48.850657], [2.343317, 48.850588], [2.343271, 48.850508], [2.343391, 48.850474], [2.343448, 48.850458]]


def draw(h):
    part = h.part
    s = h.site(105.7, 48.850494, 2.343884)
    p = []
    # The Hôtel: logis, east gallery wing, chapel, stair turret.
    p.append(part(s.box(-5.6, 32, -9.7, 0), 0, 17.0, 7.0, 'gabled'))
    p.append(part(s.box(32, 42, -9.7, 10), 0, 16.0, 6.0, 'gabled'))
    p.append(part(s.box(0, 9.3, -24, -9.7), 0, 18.5, 6.5, 'gabled'))
    p.append(part(s.circle(19, 1.6, 2.6, 8), 0, 22.0, 5.5, 'pyramidal'))
    # West wing on the court, and its ends.
    p.append(part(WEST_WING, 0, 15.0, 5.5, 'half-hipped'))
    p.append(part(WEST_WING_END, 0, 12.0, 3.0, 'hipped'))
    p.append(part(WEST_WING_LINK, 0, 10.0))
    # The crenellated wall and gate on rue du Sommerard, closing the court.
    st = h.site(89.0, 48.850321, 2.343863)
    p.append(part(st.box(0.5, 30.5, -1.0, 0), 0, 6.5))
    p.append(part(st.box(12, 17, -1.2, 0.2), 0, 8.0, 1.5, 'gabled'))
    # Lower 19th and 20th century links between the Hôtel and the baths.
    p.append(part(LINK_SOUTH, 0, 10.0))
    p.append(part(LINK_STRIP, 0, 9.0))
    p.append(part(NORTH_ANNEX, 0, 10.0))
    # The baths: the frigidarium under its roof, the tiled hall south of it, the caldarium ruins.
    p.append(part(FRIGIDARIUM, 0, 19.0, 3.0, 'hipped'))
    for b in BUTTRESSES:
        p.append(part(b, 0, 12.0))
    p.append(part(TILED_HALL, 0, 15.0, 4.0, 'hipped'))
    p.append(part(RUIN_EAST, 0, 10.0))
    p.append(part(RUIN_WEST, 0, 9.0))
    p.append(part(CORNER_HOUSE, 0, 9.0, 2.5, 'hipped'))
    # Desmoulin's entrance pavilion, 2018.
    p.append(part(PAVILION, 0, 12.0, 3.0, 'gabled'))
    # Its mark: the logis with its dormers and stair turret behind the crenellated court wall.
    mark = ['..#........',
            '..#........',
            '.###.#..#..',
            '.##########',
            '###########',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#####.#####',
            '####...####']
    # From rue du Sommerard, looking north-north-east into the cour d'honneur.
    return {'o': [OUTLINE], 'p': p, 'v': 16, 'g': mark}
