"""Nationalmuseum, Blasieholmen, Stockholm (Friedrich August Stüler, after a first scheme by Fredrik Wilhelm
Scholander; built 1844 to 1866; restored and its two courtyards roofed in glass by Wingårdhs with Wikerstål, reopened
2018).

A block of about 75 by 53 m at the tip of Blasieholmen, three tall storeys under low hipped roofs, round two
courtyards. Its long front faces southwest across Strömmen to the Royal Palace, with the entrance risalit in the
middle under a copper pyramid lettered NATIONALMUSEUM; the shorter southeast front faces Skeppsholmsbron.

OpenStreetMap maps it well (way 24968329 and its ten building:parts, ways 1557698820 to 1557698829): the outline, the
two ranges, the risalit and its pavilion, the cross range between the courtyards, the rear pavilion, the courtyards.
Those rings are kept here as they are mapped, written out in metres, and so are their heights (OSM: ranges 27.5 m
with 3.5 m hipped roofs, entrance pavilion 33.5 m, rear pavilion 32.5 m, cross range 30.5 m). They agree with the
photographs (Wikimedia Commons: "Nationalmuseum July 2011" from the water to the southwest, "Nationalmuseum (south
facade) september 2011", an aerial view of Blasieholmen of February 2013): measured against people and a car at the
entrance, the risalit's lettered attic tops out near 30 m and the pyramid near 33 m, the ranges' eaves near 23 m.
Changed from the mapping, from those photographs: the entrance pavilion's roof is a pyramid (OSM: hipped), and the
glass courtyard roofs are low hipped lanterns standing below the ranges' ridges (OSM: domes, 28.5 m); 27 m with a
3 m roof is an estimate. No dimension here is published; the plan figures are measured from the mapped outline.

`along` runs northwest along the water front from its south corner (bearing 321.7), 75.2 m to the west corner;
`out` runs northeast into the building, 53 m to the back. The southeast front lies at along = 0, the risalit at
along 27.7 to 48.5, standing 5 m forward of the front (out = -5).
"""


def draw(h):
    s = h.site(321.7, 59.3280732, 18.0782463)     # the south corner, on the water front
    part = h.part
    R = s.ring
    outline = R([(1, 53), (11, 53), (10.8, 48.9), (27.4, 48.7), (27.5, 52), (30.4, 52), (30.4, 53.1), (34.3, 57.2),
                 (41.3, 57.1), (45.8, 52.8), (45.8, 51.8), (48.9, 51.7), (48.9, 49.2), (65.3, 49.4), (65.4, 54),
                 (74.6, 53.9), (74.5, 49), (75.9, 49), (75.9, 30.5), (77.6, 30.5), (77.6, 17.4), (75.4, 17.5),
                 (75.3, 8.9), (75.2, 0), (48.5, 0.3), (48.5, -5), (36.7, -4.9), (27.7, -4.8), (27.7, 0.1), (0, 0),
                 (-0.4, 16.3), (-0.5, 18.5), (-2.5, 18.4), (-2.4, 31.4), (-0.2, 31.4), (-0.1, 46.9), (1, 46.9)])
    p = []
    # The southeast half of the ranges, round its courtyard (OSM way 1557698820), with the middle risalit of the
    # southeast front.
    p.append(part(R([(1, 53), (11, 53), (10.8, 48.9), (27.4, 48.7), (27.5, 38), (29.5, 38), (29.5, 35.1),
                     (10.8, 35.1), (10.8, 15.2), (29.6, 15.3), (29.6, 12.5), (27.7, 12.5), (27.7, 0.1), (0, 0),
                     (-0.4, 16.3), (-0.5, 18.5), (-2.5, 18.4), (-2.4, 31.4), (-0.2, 31.4), (-0.1, 46.9), (1, 46.9)]),
                  0, 27.5, 3.5, 'hipped'))
    # The northwest half, round the other courtyard (1557698824), with the risalit of the northwest front.
    p.append(part(R([(48.9, 38), (48.9, 49.2), (65.3, 49.4), (65.4, 54), (74.6, 53.9), (74.5, 49), (75.9, 49),
                     (75.9, 30.5), (77.6, 30.5), (77.6, 17.4), (75.4, 17.5), (75.3, 8.9), (75.2, 0), (48.5, 0.3),
                     (48.5, 12.6), (46.7, 12.5), (46.6, 15.5), (65.4, 15.6), (65.3, 35.1), (46.6, 35), (46.6, 38)]),
                  0, 27.5, 3.5, 'hipped'))
    # The entrance risalit on the water front, standing 5 m forward (1557698829), and the pavilion that rises out of
    # it to the lettered attic, under its copper pyramid (1557698821).
    p.append(part(R([(48.5, 0.3), (48.5, -5), (36.7, -4.9), (27.7, -4.8), (27.7, 0.1), (27.7, 12.5), (29.6, 12.5),
                     (29.6, -2.4), (46.7, -2.4), (46.7, 12.5), (48.5, 12.6)]), 0, 28.0))
    p.append(part(s.box(29.6, 46.7, -2.4, 12.5), 0, 33.5, 3.0, 'pyramidal'))
    # The cross range between the courtyards, from the entrance to the back: the great staircase (1557698825).
    p.append(part(R([(46.6, 38), (46.6, 15.5), (46.7, 12.5), (29.6, 12.5), (29.6, 15.3), (29.5, 35.1), (29.5, 38),
                     (30.6, 38), (45.4, 38)]), 0, 30.5, 2.5, 'gabled'))
    # The back range's middle (1557698828), its pavilion (1557698822) and the low porch behind (1557698823).
    p.append(part(R([(27.4, 48.7), (27.5, 52), (30.4, 52), (45.8, 51.8), (48.9, 51.7), (48.9, 49.2), (48.9, 38),
                     (46.6, 38), (45.4, 38), (45.3, 48.9), (30.5, 48.8), (30.6, 38), (29.5, 38), (27.5, 38)]), 0, 28.5))
    p.append(part(s.box(30.6, 45.4, 38, 48.9), 0, 32.5, 2.0, 'hipped'))
    p.append(part(R([(30.4, 52), (30.4, 53.1), (34.3, 57.2), (41.3, 57.1), (45.8, 52.8), (45.8, 51.8)]), 0, 24.5))
    # The two courtyards under their glass roofs of 2018.
    p.append(part(s.box(10.8, 29.6, 15.2, 35.1), 0, 27.0, 3.0, 'hipped'))
    p.append(part(s.box(46.6, 65.4, 15.5, 35.1), 0, 27.0, 3.0, 'hipped'))
    # Its mark: the water front, its arched storeys and the lettered pavilion with its pyramid in the middle.
    mark = ['....###....',
            '...#####...',
            '...#.#.#...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Strömmen, south-southwest of it: the water front square on, the Skeppsholmsbron front at an angle.
    return {'o': [outline], 'p': p, 'v': 30, 'g': mark}
