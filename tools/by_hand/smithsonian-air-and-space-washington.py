"""National Air and Space Museum, National Mall, 600 Independence Avenue SW, Washington (Gyo Obata, Hellmuth, Obata and
Kassabaum; built 1972-1976; facade replaced in Tennessee marble and new Mall entrance canopy, 2018-2025).

The Mall building, not the Udvar-Hazy Center: the pin (38.8881, -77.0199) stands in its middle. Sources: the
building's Wikipedia article (four marble-clad blocks joined by three steel-and-glass atria; 1988 east pavilion
demolished for the Bezos Learning Center), OpenStreetMap's outline (relation 16159112, height 25.30 m), and two
Wikimedia Commons photographs: the Mall front straight on with the new canopy ("National Air and Space Museum
(55256212753).jpg") and the blocks from the north-east ("National Air and Space Museum (2026).jpg").
Published or mapped: the 209 m by 69 m outline (OSM, matches the published 685 by 225 ft), the 25.3 m height, the
four blocks and three atria and their widths (from OSM's notches: blocks about 25.5 m, atria about 35 m on the Mall
side). Estimated from the photographs: the atria's Mall wall at about 17 m (two thirds of the blocks), their roofs
rising in steps to the full height some 21 m back; the canopy's spread and heights. The Bezos Learning Center at the
east end was still being built, so it is left out.
`along` runs east (bearing 89), `out` runs south (towards Independence Avenue), from the pin.
"""


def draw(h):
    s = h.site(89)
    part = h.part
    TOP = 25.3                  # the blocks, OSM height (83 ft)
    N, NG, S = -38.5, -33.4, 29.8   # Mall face of the blocks, Mall face of the glass atria, Independence face
    blocks = [(-98.5, -72.9), (-37.6, -12.1), (23.4, 48.8), (84.5, 110.0)]
    p = []
    # The four marble blocks, the whole depth of the building; the west one with the recess of the aircraft door.
    for i, (a0, a1) in enumerate(blocks):
        if i == 0:
            p.append(part(s.box(a0, a1, N, -12.6), 0, TOP))
            p.append(part(s.box(-95.1, a1, -12.6, 4.1), 0, TOP))
            p.append(part(s.box(a0, a1, 4.1, S), 0, TOP))
        else:
            p.append(part(s.box(a0, a1, N, S), 0, TOP))
    # The three atria between them: glass to the Mall at about 17 m, the roof stepping up to the blocks' height;
    # on Independence Avenue a marble wall between two narrow recesses.
    steps = [(NG, -26.0, 17.0), (-26.0, -19.5, 19.2), (-19.5, -12.5, 21.6), (-12.5, 24.8, TOP)]
    for (_, b1), (c0, _) in zip(blocks, blocks[1:]):
        for o0, o1, top in steps:
            p.append(part(s.box(b1, c0, o0, o1), 0, top))
        p.append(part(s.box(b1 + 6.5, c0 - 6.5, 24.8, S), 0, TOP))
    # The Mall entrance canopy (2022): a raised vault over the doors of the middle atrium and two low wings.
    p.append(part(s.box(-6.0, 17.0, -47.0, NG), 6.0, 14.0, 5.0, 'round'))
    p.append(part(s.box(-22.0, -6.0, -45.0, N), 5.0, 6.5))
    p.append(part(s.box(17.0, 33.0, -45.0, N), 5.0, 6.5))
    outline = s.ring([(109.9, 5.0), (109.9, 29.9), (84.3, 29.9), (84.3, 25.0), (77.4, 25.0), (77.4, 29.9),
                      (55.3, 29.8), (55.3, 24.8), (48.7, 24.8), (48.7, 29.8), (23.1, 29.8), (23.1, 24.8),
                      (16.7, 24.8), (16.7, 29.8), (-5.8, 29.8), (-5.8, 24.9), (-12.1, 24.9), (-12.1, 29.7),
                      (-37.5, 29.7), (-37.5, 24.8), (-44.2, 24.8), (-44.2, 29.7), (-66.6, 29.7), (-66.6, 24.8),
                      (-73.0, 24.8), (-73.0, 29.7), (-98.5, 29.7), (-98.5, 4.1), (-95.1, 4.1), (-95.1, -12.6),
                      (-98.5, -12.6), (-98.5, -38.5), (-72.9, -38.5), (-72.9, -34.1), (-37.6, -34.1),
                      (-37.6, -38.5), (-12.1, -38.5), (-12.1, -33.4), (23.4, -33.4), (23.4, -38.5), (48.8, -38.5),
                      (48.8, -33.4), (84.5, -33.3), (84.5, -38.6), (110.0, -38.5)])
    mark = ['...........',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '###########',
            '###########']
    # Seen from the Mall, as in the photographs: the camera looks south at the blocks and the glass between them.
    return {'o': [outline], 'p': p, 'v': 180, 'g': mark}
