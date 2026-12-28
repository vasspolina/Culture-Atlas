"""Holmsbu Kunstmuseum (Holmsbu Billedgalleri), Holmsbu: four flat-roofed cubes of red granite stepping up a wooded slope in an L.
Architect Bjart Mohr, built 1963-1973 (lokalhistoriewiki.no, snl.no).

Plan: OpenStreetMap, which agrees with the architect's plan and section (National Museum of Norway) and with the national lidar.
Measured (lidar, above the ground at the entrance, 45.9 m above sea): entrance cube 5.8 m, long gallery 7.9, corner room 9.1, south gallery 8.1.
The ground climbs about 4 m from the entrance to the far corner, so the back walls show less of their height in reality than here.
Photographs show the entrance side and the inner side of the L. From them: the doorway recess, 2.6 m high; its depth is estimated.

`along` runs north-north-west (bearing 337) with the long arm, `out` uphill, away from the entrance side.
"""


def draw(h):
    s = h.site(337, 59.5521, 10.4237)

    def box(a0, a1, o0, o1, top, base=0):
        return h.part(s.box(a0, a1, o0, o1), base, top)
    p = [box(1.1, 6, -4.4, 3.05, 5.8),                                # entrance cube, behind the doorway
         box(1.1, 6, -5.7, -4.4, 5.8, 2.6), box(5.1, 6, -5.7, -4.4, 2.6),
         box(-13.2, 1.1, -7.05, 1.6, 7.9),                            # long gallery
         box(-21.25, -13.2, -7.8, .4, 9.1),                           # corner room
         box(-23.2, -14.2, -20.2, -7.8, 8.1)]                         # south gallery
    o = [(1.1, -5.7), (1.1, -7.05), (-13.2, -7.05), (-13.2, -7.8), (-14.2, -7.8), (-14.2, -20.2), (-23.2, -20.2), (-23.2, -7.8),
         (-21.25, -7.8), (-21.25, .4), (-13.2, .4), (-13.2, 1.6), (1.1, 1.6), (1.1, 3.05), (6, 3.05), (6, -5.7)]
    return {'o': [s.ring(o)], 'p': p, 'v': 100,
            'g': ['.......####',
                  '...########',
                  '...########',
                  '###########',
                  '###########',
                  '#..########',
                  '#..########']}
