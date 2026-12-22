"""Juming Museum, Jinshan, New Taipei: the main building (美術館本館) only (Ju Ming, designed by the sculptor himself; opened 1999).

The museum is mostly an outdoor sculpture park; its one landmark building is the main building at the park's west edge,
by Xishihu Road, about 200 m south-west of the record's pin. Sources: OpenStreetMap way 225807980 ("美術館本館", the
outline used here as it is), Esri World Imagery (grey metal ridge roof, a teal glass pyramid at the west corner, a white
tower at the south-east end, the plaza to the north-east), and two Wikimedia Commons photographs: "Juming Museum -
Gallery II.jpg" (taken from the north-east across the plaza: the white tower and chimney on the left, the grey roof,
the glass pyramid behind, the large bronze-coloured pyramid with a white one set into it on the right) and the 360-degree
street view "R0014831 Juming Museum Main Building.jpg" from Xishihu Road. No dimensions are published: every height is
estimated from people in the photograph (storey about 4.5 m; hall eaves about 6.5 m, ridge about 10 m; pyramid about
16 m; tower about 16 m; chimney about 27 m). `along` runs north-west to south-east along the roof ridge (bearing 119);
`out` runs to its right, south-south-west, away from the plaza (the plaza side is negative out).
"""


def draw(h):
    s = h.site(119, 25.24284, 121.60984)
    part = h.part
    p = []
    # The hall: a long block under a grey metal hipped roof, ridge along the building.
    p.append(part(s.box(-13.8, 17.8, -6.5, 6.2), 0, 10.0, 3.5, 'hipped'))
    # The lower wing on the road side of the south-east end.
    p.append(part(s.box(2.8, 17.8, 6.2, 13.7), 0, 6.0))
    # The white tower at the south-east end, its top battered, and the tall square chimney on it.
    p.append(part(s.box(9.0, 17.8, -6.5, 4.0), 0, 16.0, 5.0, 'mansard'))
    p.append(part(s.box(13.0, 15.6, -2.4, 0.2), 16.0, 27.0))
    # The large pyramid on the north corner, on the plaza: bronze-coloured, with a white one set into its back.
    p.append(part(s.box(-18.2, -0.4, -17.0, 0.8), 0, 16.0, 16.0, 'pyramidal'))
    p.append(part(s.box(-12.0, 1.5, -12.0, 1.5), 0, 15.0, 15.0, 'pyramidal'))
    # The small glass pyramid on the roof at the west corner.
    p.append(part(s.box(-13.8, -7.5, -0.3, 6.2), 8.0, 12.5, 4.5, 'pyramidal'))
    # The ground the building stands on: OpenStreetMap's outline, in along/out.
    o = s.ring([(17.8, 13.7), (17.7, -6.5), (-0.4, -6.5), (-0.4, -17.1), (-18.2, -17.0), (-18.2, 0.8),
                (-13.8, 0.8), (-13.8, 6.2), (2.8, 6.2), (2.8, 13.7)])
    # Its mark: the view from the plaza, the chimney on its tower at the left, the pyramid at the right.
    mark = ['.#.........',
            '.#.........',
            '.#......#..',
            '.#.....###.',
            '###...####.',
            '###..######',
            '###########',
            '###########',
            '###########']
    # Seen from the plaza to the north-east, as in the photograph: the camera looks south-south-west.
    return {'o': [o], 'p': p, 'v': 209, 'g': mark}
