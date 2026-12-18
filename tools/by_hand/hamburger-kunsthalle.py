"""Hamburger Kunsthalle, Hamburg: three buildings in a row on the old Bastion Vincent by Glockengiesserwall.

The founding building (Georg Theodor Schirrmacher and Hermann von der Hude, 1863 to 1869) is red brick and terracotta
in an Italian Renaissance manner: a raised central block with a seven-arched loggia between low wings, corner pavilions
at the ends. The extension (Albert Erbe and Fritz Schumacher, 1909 to 1921) is shell limestone, with a colonnaded
rotunda and a copper dome in the middle of its south-east front. The Galerie der Gegenwart (O. M. Ungers, 1993 to 1997)
is a pale limestone cube on a sloped plinth of red granite, whose flat top is the plateau in front of the old building.

Sources: OpenStreetMap (building relation 4259123 with its parts, and the Galerie der
Gegenwart, ways 808529079 to 808529083 and 142944327), whose outlines are right and are taken here as they are; the
plan sizes come from them (old building 53 by 47 m, its central block 30 m wide, the cube 37 m square, the rotunda
20.6 m across). Heights were estimated from Wikimedia Commons photographs: the old building's front seen square-on
across the plateau (Hamburger.Kunsthalle.jpg, Hamburg_Kunsthalle_463-h.jpg), its south-west side from Glockengiesserwall
(Hamburger_Kunsthalle.jpg), the rotunda (Hamburg.Kunsthalle.Kuppel.wmt.jpg) and the cube's south-east face
(Galerie_der_Gegenwart_Hamburg-msu-2022-9663-.jpg). Scaled by the 53 m and 37 m fronts: the plateau stands about 4 m
above the street; the old building's wings rise 11.4 m above it and its central block 16.2 m; the cube 18.4 m. The
extension's 16 m and the low link buildings are OpenStreetMap's heights; the drum and dome (to 28.5 m) are estimated
from the rotunda photograph, foreshortened from below. The glazed lantern on the cube is from OpenStreetMap's mapping
of the roof, not seen in the photographs. No published heights were found.

`along` runs north-east along the old building's front, from its west corner (0) to its north corner (53); `out`
runs south-east, from the Galerie der Gegenwart (out -100 to -53) across the plateau to the old building (0 to 47)
and the extension (61 to 140), whose rotunda is centred at along 22, out 128.6.
"""

# Outlines from OpenStreetMap, in metres (along, out).
KUNSTHALLE = [(3.0, 46.9), (2.8, 50.9), (1.1, 51.4), (0.0, 52.7), (-0.2, 54.6), (0.8, 56.1), (2.4, 56.8), (2.3, 61.1),
              (-0.7, 60.9), (-4.8, 121.1), (-9.7, 120.7), (-10.3, 129.6), (-5.4, 130.0), (-5.6, 132.4), (10.9, 133.2),
              (12.6, 136.0), (15.2, 138.1), (18.2, 139.5), (21.5, 140.1), (24.4, 139.8), (27.2, 138.9), (30.0, 137.0),
              (32.3, 134.5), (48.5, 135.6), (48.6, 134.4), (52.7, 134.7), (53.4, 124.3), (49.4, 124.0), (53.4, 64.1),
              (51.0, 64.0), (52.1, 46.9), (53.0, 46.9), (53.1, 33.1), (50.8, 33.1), (50.7, 13.6), (53.3, 13.5),
              (53.3, -0.1), (0.0, 0.0), (0.2, 13.8), (2.3, 13.8), (2.6, 33.5), (0.5, 33.5), (0.5, 46.9)]
GALERIE = [(-0.7, -98.9), (27.7, -99.8), (55.1, -100.8), (55.0, -66.6), (55.8, -2.6), (-1.6, -2.2), (-2.5, -66.2),
           (-0.3, -66.2)]
ALTBAU = [(53.0, 46.9), (53.1, 33.1), (50.8, 33.1), (50.7, 13.6), (53.3, 13.5), (53.3, -0.1), (0.0, 0.0), (0.2, 13.8),
          (2.3, 13.8), (2.6, 33.5), (0.5, 33.5), (0.5, 46.9)]
NEUBAU = [(-5.6, 132.4), (-1.5, 74.0), (16.7, 75.1), (15.1, 98.1), (32.3, 99.4), (34.1, 76.0), (52.6, 77.0),
          (48.5, 135.6), (32.3, 134.5), (30.0, 137.0), (27.2, 138.9), (24.4, 139.8), (21.5, 140.1), (18.2, 139.5),
          (15.2, 138.1), (12.6, 136.0), (10.9, 133.2)]


def draw(h):
    s = h.site(43.3, 53.5552507, 10.0024339)
    part = h.part
    p = []

    # The Galerie der Gegenwart: its plinth, flat on top, sloping down on three sides (OpenStreetMap's parts) ...
    p.append(part(s.ring([(47.6, -92.5), (47.6, -53.2), (50.9, -53.1), (51.3, -2.6), (2.9, -2.2), (2.6, -52.5),
                          (5.8, -52.6), (5.7, -92.3)]), 0, 4.0))
    for ring, facing in (([(-0.7, -98.9), (5.7, -92.3), (5.8, -52.6), (2.6, -52.5), (2.9, -2.2), (-1.6, -2.2),
                           (-2.5, -66.2), (-0.3, -66.2)], 222.8),
                         ([(55.1, -100.8), (55.0, -66.6), (55.8, -2.6), (51.3, -2.6), (50.9, -53.1), (47.6, -53.2),
                           (47.6, -92.5)], 42.8),
                         ([(55.1, -100.8), (47.6, -92.5), (5.7, -92.3), (-0.7, -98.9), (27.7, -99.8)], 312.8)):
        p.append([[s.ring(ring)], 0, 4.0, 4.0, 'skillion', facing, 0])
    # ... the cube on it, and the glazed lantern over its central hall.
    p.append(part(s.box(8.1, 45.1, -90.2, -53.5), 4.0, 22.4))
    p.append(part(s.box(21.6, 32.0, -77.0, -66.7), 22.4, 24.6, 2.2, 'hipped'))

    # The founding building: the wings to their parapet, the central block higher, the four corner pavilions.
    p.append(part(s.ring(ALTBAU), 0, 15.4))
    p.append(part(s.box(11.6, 41.9, 0.0, 46.9), 0, 20.2))
    for a, o in ((0.3, 0.0), (50.3, 0.0), (0.5, 43.9), (50.1, 43.9)):
        p.append(part(s.box(a, a + 3.0, o, o + 3.0), 0, 16.0))
    for a in (11.6, 39.0):
        p.append(part(s.box(a, a + 2.9, 0.0, 2.9), 0, 20.7))

    # The links between the two (OpenStreetMap's heights).
    p.append(part(s.box(11.9, 41.9, 46.9, 63.0), 0, 4.0))
    p.append(part(s.ring([(52.1, 46.9), (51.0, 64.0), (41.2, 63.4), (41.9, 46.9)]), 0, 13.0))
    p.append(part(s.ring([(3.0, 46.9), (11.9, 46.9), (11.4, 61.8), (2.3, 61.1)]), 0, 12.0))
    # The extension: its front range, the U around the inner hall, the hall with its glazed ridge, two small annexes.
    p.append(part(s.ring([(-1.5, 74.0), (-0.7, 60.9), (53.4, 64.1), (52.6, 77.0)]), 0, 16.0))
    p.append(part(s.ring(NEUBAU), 0, 16.0))
    p.append(part(s.ring([(16.7, 75.1), (34.1, 76.0), (32.3, 99.4), (15.1, 98.1)]), 0, 9.0))
    p.append(part(s.ring([(31.7, 77.4), (30.1, 97.1), (17.6, 96.4), (19.3, 76.7)]), 9.0, 13.0, 4.0, 'gabled'))
    p.append(part(s.ring([(48.6, 134.4), (49.4, 124.0), (53.4, 124.3), (52.7, 134.7)]), 0, 11.0, 1.0, 'gabled'))
    p.append(part(s.ring([(-4.8, 121.1), (-5.4, 130.0), (-10.3, 129.6), (-9.7, 120.7)]), 0, 8.0, 1.0, 'gabled'))
    # The rotunda: the colonnade to the cornice, the drum above it, the copper dome.
    p.append(part(s.circle(22.0, 128.6, 10.3), 0, 16.0))
    p.append(part(s.circle(22.0, 128.6, 9.0), 16.0, 21.0))
    p.append(part(s.circle(22.0, 128.6, 9.0), 21.0, 28.5, 7.5, 'dome'))

    # Its mark: the founding building's front, the central block with its seven arches between the low wings.
    mark = ['..#.....#..',
            '..#######..',
            '#.#######.#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from Glockengiesserwall, looking north-east along the row: the cube, the brick building, the dome.
    return {'o': [s.ring(KUNSTHALLE), s.ring(GALERIE)], 'p': p, 'v': 45, 'g': mark}
