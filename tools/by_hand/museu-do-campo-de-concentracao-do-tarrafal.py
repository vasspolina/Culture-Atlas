"""Museu do Campo de Concentracao do Tarrafal (Museu da Resistencia), Chao Bom, Tarrafal, Santiago, Cape Verde. The
penal colony the Portuguese dictatorship opened in 1936, closed in 1954, reopened from 1961 to 1974 for prisoners from
Angola, Guinea and Cape Verde; a museum since 2000, kept by the Instituto do Patrimonio Cultural.

A walled and moated rectangle of about 200 m by 170 m with the buildings in its middle: a battlemented gatehouse with
an arch on the south-east wall, two long pavilions (A and D) either side of the lane behind it, two more (B and C)
across the far end, a small white post between those two, and a few sheds. All are of one storey, rendered yellow,
the pavilions under pitched sheet roofs. Sources: OpenStreetMap (site way 40921367 named for the museum; Pavilhao A,
B, C, D ways 183217375 to 183217378, the post 183217379, the gatehouse 740927856 with its three parts, the sheds
739610629, 740927222, 740929152, 740929427; all used as mapped), Esri aerial imagery, and photographs of the gate,
the lane and the camp from the air (rdpafrica.rtp.pt, expressodasilhas.cv of 23 Mar 2026, bantumen.com,
santiagomagazine.cv, vozdoarchipelago.cv, flickr.com/photos/100954775@N03).

Published: none of the dimensions. From the mapped outlines: every plan. Read from the photographs against people in
the lane and at the gate: the pavilions' eaves 3.8 m and ridges about 6.2 m, their lower end blocks by the gate 5 m,
the gatehouse wings 4.5 m and its arch block 7.5 m, the post 5 m. The sheds are seen only from the air and are taken
as one low storey. The perimeter wall, its corner watch posts, the moat and the walled yard inside the gate are left
out.

`along` runs east and `out` south from the record's pin, which is in the lane between pavilions A and D.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    p, o = [], []

    def add(pts, top, roof=0, shape='', base=0):
        r = s.ring(pts)
        p.append(part(r, base, top, roof, shape))
        o.append(r)
    # Pavilions A and D along the lane, each with a narrower end block towards the gate.
    add([(-20.9, 15.0), (-1.9, 51.5), (-12.5, 57.1), (-31.5, 20.5)], 6.2, 2.4, 'gabled')
    add([(-1.9, 51.5), (2.9, 60.7), (-3.2, 63.9), (-7.9, 54.7)], 5.0, 1.5, 'gabled')
    add([(-11.0, 9.8), (0.3, 4.0), (19.6, 41.2), (8.3, 47.0)], 6.2, 2.4, 'gabled')
    add([(14.3, 43.9), (18.8, 52.5), (12.7, 55.6), (8.2, 47.0)], 5.0, 1.5, 'gabled')
    # Pavilions C and B across the far end, and the small post between them.
    add([(-16.3, -8.3), (-22.9, -21.2), (2.7, -34.3), (9.3, -21.4)], 6.5, 2.7, 'gabled')
    add([(-39.6, -12.5), (-33.1, 0.3), (-58.5, 13.4), (-65.1, 0.5)], 6.5, 2.7, 'gabled')
    add([(-34.1, -15.0), (-29.0, -17.6), (-24.9, -9.6), (-30.0, -7.0)], 5.0, 1.2, 'gabled')
    # The gatehouse: two wings and the taller block with the arch.
    add([(13.6, 66.2), (22.2, 61.8), (25.2, 67.6), (16.6, 72.0)], 4.5)
    add([(1.7, 72.3), (10.1, 68.0), (13.1, 73.8), (4.7, 78.1)], 4.5)
    add([(10.1, 68.0), (13.1, 73.8), (16.6, 72.0), (13.6, 66.2)], 7.5)
    # Sheds.
    add([(26.8, -8.2), (31.9, -10.7), (37.8, 1.4), (32.8, 3.9)], 4.0, 1.0, 'gabled')
    add([(51.3, 28.0), (59.6, 23.6), (61.7, 27.5), (53.4, 31.9)], 4.0, 1.0, 'gabled')
    add([(-78.8, 44.1), (-73.5, 41.6), (-63.7, 62.8), (-69.1, 65.3)], 4.0, 1.0, 'gabled')
    add([(-91.5, 14.6), (-87.1, 12.5), (-84.1, 18.8), (-88.5, 20.9)], 3.5)
    g = [
        '...........',
        '...#.#.#...',
        '...#####...',
        '...#####...',
        '#.###.###.#',
        '####...####',
        '#.##...##.#',
        '####...####',
        '####...####',
        '...........',
        '...........',
    ]
    return {'o': o, 'p': p, 'v': 332, 'g': g}
