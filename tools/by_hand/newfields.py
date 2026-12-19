"""Newfields (Indianapolis Museum of Art), Indianapolis: the museum building at 4000 North Michigan Road.

Krannert Pavilion 1970 (campus plan Ambrose M. Richardson), Clowes Pavilion 1972, Showalter Pavilion 1973, Hulman
Pavilion 1990 (Edward Larrabee Barnes); in 2005 Jonathan Hess of Browning Day Mullins Dierdorf added three wings: the
Efroymson entrance pavilion (the round glass drum with its stacked steel sunshade rings, the building's face), the Wood
Gallery Pavilion (the tall limestone block behind it, over the Sutphin Fountain) and the Deer-Zink events pavilion (the
low glass arm running east to a rounded end). The record stands for the whole Newfields campus; the museum building is
its main building and the pin falls on it (OpenStreetMap way 58253291, wikidata Q1117704).

Sources: the OpenStreetMap outline (kept as `o`, it matches the aerial view), Esri World Imagery at zoom 19 for the
roofs, their levels and shadows, and Wikimedia Commons photographs of the entrance drum and the Wood block from the
south-east drive and from the Sutphin Mall (east). No heights are published; every height here is estimated: the drum
is "three-story" (ground floor plus three glass levels under a sunshade canopy, about 21 m), the Wood block shows a
glass ground floor and five stone bands under a thin overhanging roof (about 27 m), the older pavilions from aerial
shadows (Krannert about 20 m with a raised centre, Hulman about 20 m, Clowes about 15 m). The site falls away west to
the White River, so the whole outline stands as a 5 m podium carrying the west and north terraces.

Two frames, both at the pin: `A` (along bearing 96.3) for the 1970 to 1990 pavilions, which stand turned about 6
degrees off the compass; `B` (along due east) for the 2005 wings, which square with the compass. In both, `along` runs
east and `out` runs south.
"""

# The OpenStreetMap outline in frame B (along east, out south), metres from the pin.
OUTLINE = [(-52.5, -44.6), (-22.6, -41.3), (-18.0, -71.5), (6.3, -68.9), (8.4, -86.2), (14.4, -85.5), (43.8, -81.7),
           (42.9, -71.3), (40.4, -47.4), (55.5, -47.2), (62.9, -47.1), (64.4, -47.1), (114.6, -46.3), (114.7, -43.1),
           (114.7, -42.5), (118.1, -42.4), (119.8, -39.0), (121.4, -34.7), (121.8, -29.8), (121.4, -26.3),
           (120.4, -24.3), (118.3, -22.2), (115.6, -21.0), (112.8, -20.4), (108.8, -20.3), (108.7, -23.2),
           (103.5, -23.3), (103.3, -17.2), (96.9, -17.7), (68.5, -18.0), (57.9, -18.9), (57.8, 33.6), (56.8, 34.4),
           (58.1, 35.1), (59.2, 35.7), (60.1, 36.5), (61.5, 38.3), (62.1, 39.3), (62.5, 40.5), (62.8, 41.9),
           (62.9, 44.1), (62.7, 46.1), (62.5, 47.9), (62.1, 49.7), (61.3, 51.9), (60.5, 53.8), (59.3, 55.6),
           (58.4, 57.1), (57.0, 58.9), (55.5, 60.0), (53.9, 61.5), (52.5, 62.5), (50.7, 63.6), (48.9, 64.6),
           (46.9, 65.3), (45.1, 65.8), (42.8, 65.9), (40.6, 66.0), (38.9, 65.8), (37.2, 65.5), (35.8, 64.8),
           (34.5, 64.1), (33.3, 63.3), (32.0, 61.9), (31.3, 60.9), (30.8, 59.7), (30.5, 58.3), (30.2, 56.8),
           (30.2, 54.9), (28.2, 54.6), (24.8, 79.3), (17.6, 78.3), (18.6, 72.0), (-12.1, 67.7), (-11.2, 60.8),
           (-4.8, 61.6), (-3.5, 50.8), (-30.5, 47.0), (-31.6, 57.9), (-60.5, 53.4), (-57.0, 25.4), (-61.0, 25.1),
           (-60.0, 17.7), (-53.4, -37.1)]


def draw(h):
    A = h.site(96.3)
    B = h.site(90)
    part = h.part
    outline = [B.ring(OUTLINE)]
    p = []
    # The podium: the outline with the drum's arc cut off through its centre (the drum stands on its own).
    podium = OUTLINE[:32] + [(45, 48)] + OUTLINE[69:]
    p.append(part(B.ring(podium), 0, 5))

    # Krannert Pavilion (1970): a square ring of galleries round a raised centre.
    p.append(part(A.box(-42, 14, -25.5, 19), 0, 20))
    p.append(part(A.box(-39, -1, -18, 10), 0, 24))
    # Clowes Pavilion (1972), south-west, round its covered limestone court.
    p.append(part(A.box(-57.5, -25.5, 25, 60), 0, 15))
    # The low south wings between Clowes and the drum (Showalter, the lecture hall), flat roofs.
    p.append(part(A.box(-30, -2, 20, 50), 0, 9))
    p.append(part(A.box(-5, 34, 32, 70), 0, 12))
    # Hulman Pavilion (1990), north, with a higher north block and a roof plant room.
    p.append(part(A.box(-1.3, 34.8, -86.5, -33), 0, 19))
    p.append(part(A.box(4, 33, -80, -65), 0, 21.5))
    p.append(part(A.box(12, 22, -58, -42), 0, 23))

    # The 2005 wings, square with the compass.
    # The link between Krannert and the Wood block.
    p.append(part(B.box(14, 27, -25, 35), 0, 20))
    p.append(part(B.box(16, 24, -4, 6), 20, 22.5))
    # Wood Gallery Pavilion: the tall limestone block facing the Sutphin Fountain, under a thin overhanging roof.
    p.append(part(B.box(26, 57.9, -19, 33.5), 0, 26))
    p.append(part(B.box(24.5, 59.4, -20.5, 35), 26, 27.5))
    # The dark panelled wall the drum stands against.
    p.append(part(B.box(28, 44, 33, 50), 0, 22))
    # Efroymson entrance pavilion: a glass drum, its ground-floor ring and its wide sunshade canopy.
    p.append(part(B.circle(45, 48, 14.5), 0, 20))
    p.append(part(B.circle(45, 48, 17.5), 4.6, 5.2))
    for z in (9.4, 14.0):
        p.append(part(B.circle(45, 48, 16.5), z, z + 0.5))
    p.append(part(B.circle(45, 48, 18.0), 19.5, 21.5))
    # Deer-Zink events pavilion: a low glass arm running east to a rounded end, with a plant block where it meets
    # the museum.
    p.append(part(B.box(57.9, 68, -47.2, -18.5), 0, 16))
    p.append(part(B.ring([(68, -47.1), (110, -46.4), (110, -20.3), (68, -18.0)]), 0, 11))
    p.append(part(B.circle(108, -33.5, 13.5), 0, 11))

    # Its mark: the ringed glass drum and the stone block beside it.
    mark = ['.........##',
            '#######..##',
            '.#####...##',
            '#######..##',
            '.#####...##',
            '#######..##',
            '.#####...##',
            '#######..##',
            '.#####...##',
            '.#####...##']
    # Seen from the entrance drive, south-east of the drum, looking north-west at the drum and the Wood block.
    return {'o': outline, 'p': p, 'v': 315, 'g': mark}
