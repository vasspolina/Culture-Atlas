"""Jarnvagsmuseet, the Swedish Railway Museum, Ralsgatan 1, Gavle: the old engine sheds of the Uppsala to Gavle railway,
open again in 2024 after years of rebuilding.

A brick roundhouse, over a third of a full ring round its turntable yard, with a low roof sloping both ways. At its
southwest end a flat link joins it to a hall under one broad barrel roof, with an old red timber house at the hall's far
corner. On the car park side is the entrance: a red timber arch with a glass wall, and a long canopy to each side
of it where railcars stand.

Sources: OpenStreetMap ways 88427721 (roundhouse) and 1006116462 (hall, link and house), outlines only; an aerial view
(Esri World Imagery) for the roofs, taken while the canopies were being built; photographs on bahndampf.de (the entrance
front and the hall's west end) and jarnvagsmuseet.se (the arch). Reopening: visitgavle.se and jarnvagsmuseet.se.
Changed from OpenStreetMap: the hall reaches 5.4 m farther south, as the aerial view shows; the arch and canopies are added.
No height is published. Estimated from doors and railcars: hall crown 7.9 m, arch 7.4 m, canopies 4.4 m, roundhouse walls
4.4 m and ridge 6.8 m, house ridge 7 m. Less certain: the length of the south canopy, taken equal to the north one, and
the roundhouse's inner wall, seen only from above. The turntable, the stations in the park and the separate Train Hall
in another part of town are not drawn.

Three frames: the roundhouse from its centre; the hall, `along` east-southeast to the entrance (bearing 103.7), `out`
south, from its mapped southeast corner; the house, `along` northeast (bearing 52.5).
"""
import math


def draw(h):
    part = h.part
    c = h.site(90, 60.6623929, 17.1712278)      # the roundhouse's centre: along east, out south

    def pt(r, t):
        t = math.radians(t)
        return (r * math.cos(t), -r * math.sin(t))

    p = []
    RI, RM, RO = 33.7, 46.5, 59.2
    seams = [249.9, 267, 287, 308, 329.5, 351, 366.5, 381.6]     # anticlockwise from east
    for t0, t1 in zip(seams, seams[1:]):
        tm = (t0 + t1) / 2
        for r0, r1, eave, down in ((RI, RM, 4.8, 270 - tm), (RM, RO, 4.4, 90 - tm)):
            q = part(c.ring([pt(r0, t0), pt(r0, tm), pt(r0, t1), pt(r1, t1), pt(r1, tm), pt(r1, t0)]), 0, 6.8, 6.8 - eave, 'skillion')
            q[5] = round(down % 360, 1)
            p.append(q)
    ringshed = c.ring([pt(RO, seams[0] + (seams[-1] - seams[0]) * i / 24) for i in range(25)] +
                      [pt(RI, seams[-1] - (seams[-1] - seams[0]) * i / 24) for i in range(25)])

    k = math.cos(math.radians(h.pin[0])) * 111320
    s = h.site(103.7, h.pin[0] + 16.7 / 111320, h.pin[1] - 75.7 / k)
    b = s.box

    def vault(a0, a1, o0, o1, base, top, rise):
        q = part(b(a0, a1, o0, o1), base, top, rise, 'round')
        q[5] = (103.7 + 90) % 360
        return q

    # The hall under its barrel roof with the plant box on it; the link to the roundhouse and its raised middle.
    p.append(vault(-22.0, 0.8, -11.0, 5.4, 0, 7.9, 4.4))
    p.append(part(b(-19.0, -13.5, -5.5, -2.0), 6.5, 8.9))
    p.append(part(b(-27.1, 0.0, -21.5, -10.0), 0, 5.0))
    p.append(part(b(-21.0, -14.5, -29.0, -8.0), 0, 6.4))
    # The entrance: glass wall under the arch, and the canopies on their posts.
    p.append(vault(0.8, 3.0, -14.6, -0.6, 0, 6.9, 4.2))
    p.append(vault(3.0, 6.0, -15.5, 0.3, 3.0, 7.4, 4.4))
    for o0, o1 in ((-19.7, -15.5), (0.3, 4.9)):
        p.append(vault(1.0, 23.0, o0, o1, 3.7, 4.5, 0.8))
        edge = o0 + 0.2 if o0 < -5 else o1 - 0.5
        for a in (2.0, 7.0, 12.0, 17.0, 22.3):
            p.append(part(b(a, a + 0.4, edge, edge + 0.3), 0, 3.7))
    for o in (-15.5, -0.3):
        p.append(part(b(5.3, 6.0, o, o + 0.6), 0, 3.4))
    # The old house and its small wing.
    r = h.site(52.5, h.pin[0] + 4.1 / 111320, h.pin[1] - 113.7 / k)
    p.append(part(r.box(0, 24.5, -11.7, 0), 0, 7.0, 3.1, 'hipped'))
    q = part(r.box(5.7, 11.2, -15.4, -9.0), 0, 5.6, 1.9, 'gabled')
    q[5] = 52.5
    p.append(q)
    hall = s.ring([(-27.1, -21.5), (0.0, -21.5), (0.0, -15.5), (6.0, -15.5), (6.0, 0.3), (0.8, 0.3), (0.8, 5.4), (-22.0, 5.4),
                   (-22.0, -8.0), (-27.1, -8.0)])
    house = r.ring([(0, 0), (0, -11.7), (5.7, -11.7), (5.7, -15.4), (11.2, -15.4), (11.2, -11.7), (24.5, -11.7), (24.5, 0)])
    # Its mark: the entrance arch with its canopies.
    mark = ['...#####...',
            '..#######..',
            '.###...###.',
            '####...####',
            '#.##...##.#',
            '#.##...##.#',
            '#.##...##.#']
    # From the car park southeast of the entrance.
    return {'o': [ringshed, hall, house], 'p': p, 'v': 300, 'g': mark}
