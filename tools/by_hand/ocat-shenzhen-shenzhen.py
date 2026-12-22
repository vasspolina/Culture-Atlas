"""OCAT Shenzhen (OCT Contemporary Art Terminal), Hall B10, OCT-LOFT north district, Nanshan, Shenzhen. OCAT is an
organisation, but since 2022 its Shenzhen museum fills the whole of Loft B10 (the published plans show every floor
as OCAT's: galleries, cafe, library, offices, plant), so the drawing is of that building. Its earlier home, the
F2 warehouse in the south district, is no longer its main hall. No other drawing in tools/by_hand covers B10.

B10: a two-storey tape and disc factory of the early 1990s, converted by URBANUS (Meng Yan, project architect Rao
Enchen) from 2007, opened 2022, about 6,109 m2. The factory shell was kept and painted white; its middle was cut
out and a tall-walled central gallery inserted, open to the sky at the top; a third level of double-height halls
(up to 8.4 m) and roof galleries sits inside a perimeter screen of stretched metal mesh that carries the big OCAT
letters; low white drums mark the entrances on the west and south.
Sources: OpenStreetMap way 435827468 (Loft B10, a 54.9 by 49.5 m rectangle) and node 13270362162 (OCAT, at the pin);
the URBANUS project text and drawings on uni.xyz (photographs by TAL / Right Angle Image): the 1F, mezzanine, 2F and
roof plans, two cut-away sections and an exploded axonometric, an aerial view from the south-west over the trees,
and street views of the white facade under the mesh band with the OCAT letters.
Published: the 6,109 m2 area, the 8.4 m halls, the layout. From the OSM outline: 54.9 m east-west by 49.5 m
north-south. Estimated by scaling the sections against the figures drawn in them: the white factory body to 15 m,
the mesh screen and the central gallery's walls to 21 m, the east plant block to 20 m, the stair tower to 19.5 m,
the entrance drums 3.5 to 4.5 m. Positions of the central court, east block and stair tower are scaled from the
roof plan onto the OSM rectangle.
`along` runs east along the south facade from the south-west corner; `out` runs south, so the building lies at
out = -49.5 to 0 (north edge at -49.5).
"""


def draw(h):
    sw = (113.9883587, 22.5423373)              # south-west corner of B10 (OSM)
    s = h.site(85.6, sw[1], sw[0])
    part = h.part
    o = [[113.9883224, 22.5427811], [113.9883587, 22.5423373], [113.9888907, 22.5423744],
         [113.9888544, 22.5428182], [113.9883224, 22.5427811]]
    A, N = 54.9, -49.5                          # east end, north edge
    p = []
    # The white factory body, kept and repainted, to its roof terraces.
    p.append(part([list(c) for c in o], 0, 15))
    # The perimeter screen of metal mesh round the top level (carrying the OCAT letters).
    t = 0.6
    p.append(part(s.box(0, A, -t, 0), 15, 21))           # south
    p.append(part(s.box(0, A, N, N + t), 15, 21))        # north
    p.append(part(s.box(0, t, N, 0), 15, 21))            # west
    p.append(part(s.box(A - t, A, N, 0), 15, 21))        # east
    # The inserted central gallery: tall white walls round a court open to the sky.
    a0, a1, c0, c1, w = 12, 41, -36.6, -13.6, 1.2
    p.append(part(s.box(a0, a1, c0, c0 + w), 15, 21))
    p.append(part(s.box(a0, a1, c1 - w, c1), 15, 21))
    p.append(part(s.box(a0, a0 + w, c0, c1), 15, 21))
    p.append(part(s.box(a1 - w, a1, c0, c1), 15, 21))
    # Lower roof rooms between the court and the screen (stairs, landings) on its west and south sides.
    p.append(part(s.box(6, a0, -34, -16), 15, 17.5))
    p.append(part(s.box(16, 37, c1, -9), 15, 16.5))
    # East block: toilets, lift and plant rising to the top of the screen.
    p.append(part(s.box(47, A - t, -38, -20), 15, 20))
    # North stair tower with the spiral stair, and the lift cores on the court's north side.
    p.append(part(s.box(29, 36, -46, c0), 15, 19.5))
    p.append(part(s.box(18, 22, c0 - 3, c0), 15, 19.5))
    # The low white entrance drums: main entrance on the west, cafe on the south.
    p.append(part(s.circle(0, -26, 3.0, 24), 0, 4.5))
    p.append(part(s.circle(26, 0.5, 3.4, 24), 0, 3.5))
    # Its mark: the mesh band with the big O and triangle over the white body, the entrance drum below.
    mark = ['###########',
            '#...######.',
            '#...#####..',
            '#...####...',
            '###########',
            '#.#..#.#..#',
            '#.........#',
            '#.##.#.##.#',
            '##.......##',
            '#...###...#',
            '#..#####..#']
    # The main entrance front faces west onto the park's pedestrian street: the camera looks east.
    return {'o': [o], 'p': p, 'v': 90, 'g': mark}
