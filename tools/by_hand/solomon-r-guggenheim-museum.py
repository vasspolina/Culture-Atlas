"""Solomon R. Guggenheim Museum, 1071 Fifth Avenue (Frank Lloyd Wright, 1959; annex Gwathmey Siegel, 1992).

From the view from Fifth Avenue and 88th Street (Wikimedia Commons, "Solomon R. Guggenheim Museum (48059131351).jpg"),
views across the Central Park reservoir, and the dimensions in the building's Wikipedia article: a bowl-shaped main
gallery to the south, a four-storey monitor to the north and a ten-storey annex to the northeast; the skylight at about
29 m; the annex 9.8 m deep and 41 m tall. The rotunda's place and its top width (39 m) are the circle that the curved
side of OpenStreetMap's footprint fits. `along` runs up Fifth Avenue from 88th Street to 89th; `out` runs away from the
avenue; the frontage is at out = -12.8, the lot from along = -28.5 to 33.
"""


def draw(h):
    s = h.site(28.5, 40.782993, -73.958925)
    part = h.part
    ra, ro = -9.0, 2.5            # the rotunda's middle
    p = []
    # The ground: the glazed drum under the rotunda, set back, and the low wing that runs north to the monitor.
    p.append(part(s.circle(ra, ro, 13.0), 0, 4.6))
    p.append(part(s.box(-4, 33, -10.5, 7.4), 0, 4.6))
    # The long band at the first floor: a wide ring round the rotunda that runs on up the avenue as a bridge to the monitor.
    p.append(part(s.circle(ra, ro, 17.6), 4.6, 9.4))
    p.append(part(s.box(-9, 26, -12.8, -2), 4.6, 9.4))
    # The bowl: four bands, each wider than the one below, with a shadowed gap under each.
    z = 9.4
    for radius, height in ((16.3, 3.6), (17.4, 3.6), (18.5, 3.6), (19.5, 4.2)):
        p.append(part(s.circle(ra, ro, radius - 1.6), z, z + 0.8))
        p.append(part(s.circle(ra, ro, radius), z + 0.8, z + 0.8 + height))
        z += 0.8 + height
    # The roof: a low drum and the skylight's dome, to 29 m.
    p.append(part(s.circle(ra, ro, 9.4), z, 29.0, 29.0 - z - 0.6, 'dome'))
    # Behind the bowl on 88th Street: the service block and the stair tower that stands beside the bands.
    p.append(part(s.box(-28.5, 2.5, 15.5, 21.7), 0, 13.0))
    p.append(part(s.box(-28.5, -17.5, 16.5, 21.7), 13.0, 21.0))
    # The monitor: a small drum with one projecting ring, on the corner of 89th Street.
    ma, mo = 24.0, -4.0
    p.append(part(s.circle(ma, mo, 7.6, 24), 9.4, 11.4))
    p.append(part(s.circle(ma, mo, 8.8, 24), 11.4, 13.4))
    p.append(part(s.circle(ma, mo, 7.6, 24), 13.4, 16.6))
    # The annex: a thin slab behind the monitor, its broad face to the avenue.
    p.append(part(s.box(4, 33, 7.4, 17.2), 0, 41.0))
    # The ground the building stands on, as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(21.4, 26.0), (30.9, 20.6), (23.7, 7.5), (16.2, -5.9), (20.5, -8.2), (19.0, -10.9), (11.1, -25.2), (5.4, -35.4),
               (2.8, -32.8), (1.6, -33.0), (-12.3, -25.2), (-15.7, -22.5), (-18.4, -19.1), (-22.2, -16.4), (-23.6, -13.9),
               (-24.1, -11.1), (-23.3, -7.6), (-21.6, -6.5), (-20.5, -2.0), (-19.0, 1.0), (-16.2, 4.7), (-12.6, 7.5),
               (-9.6, 9.1), (-2.9, 21.6), (4.5, 35.1)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # Its mark on the map: the same view as a few cells, the annex behind the bowl's widening bands.
    mark = ['##.........',
            '##.########',
            '##.........',
            '##..######.',
            '##.........',
            '##...####..',
            '##.........',
            '###########',
            '#####.#####']
    # Seen from Fifth Avenue, as in the photographs: the camera looks east across the avenue at the bowl.
    return {'o': [o + [o[0]]], 'p': p, 'v': 80, 'g': mark}
