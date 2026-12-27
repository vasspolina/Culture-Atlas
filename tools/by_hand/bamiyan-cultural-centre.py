"""Bamiyan Cultural Centre, Bamiyan (M2R Arquitectos; 2015-2021).

Two brick volumes with pointed-arch openings, cut into the edge of the plateau south of the river and facing the Buddha
cliffs: the exhibition building along the edge, the performance building behind, a sunken plaza between them open to the
view, wide stairs climbing from it and a long walled ramp coming down to it.

The record's pin was the map marker printed by ArchDaily, on the old airfield 1.4 km to the south. The building stands at
34.8219, 67.8252 (map of Arquitectura Viva; the plan of plaza, ramp and roofs is plain in Esri's aerial view).

Measured: plaza, ramp and performance building from OpenStreetMap (ways 1084376547, 1084376548); the exhibition building,
which is not mapped, from the aerial view moved to fit them. Published: levels on the architects' site plan, plaza 2547.7 m
and roofs 2555.2 m, so 7.5 m, which the photographs confirm. Estimated: openings from photographs; the slope of the stairs.

The ground is drawn flat at the level of the plaza. In reality the plateau behind is level with the roofs, so the stairs, the
ramp walls and the south sides stand free here where they are cut into earth. `along` runs north-east with the edge of the
plateau (bearing 53.6), `out` runs south-east, away from the cliffs.
"""


def draw(h):
    s = h.site(53.6, 34.8218875, 67.8251719)
    part, box = h.part, s.box
    p = []

    def b(a0, a1, o0, o1, z0, z1):
        p.append(part(box(a0, a1, o0, o1), z0, z1))

    # The exhibition building: body, then the north wall with three pointed windows and the east wall with the great arch.
    n, top = -15.7, 7.5
    b(-38, -10.2, n + 1.2, 17.9, 0, top)
    b(-69, -38, n + 1.2, -3, 0, top)
    x = -7.4
    for a0, a1 in ((-69, -47), (-43.5, -41.8), (-38.3, -26.5), (-23.5, x)):
        b(a0, a1, n, n + 1.2, 0, top)
    for a0, a1 in ((-47, -43.5), (-41.8, -38.3), (-26.5, -23.5)):
        b(a0, a1, n, n + 1.2, 0, 1.2)
        b(a0, a1, n, n + 1.2, 5.6, top)
        b(a0, a0 + .9, n, n + 1.2, 3.9, 5.6)
        b(a1 - .9, a1, n, n + 1.2, 3.9, 5.6)
    # East wall on the plaza, from the valley end: solid, long window, solid, arch, solid.
    e0, e1 = -10.2, x
    b(e0, e1, n + 1.2, -8.7, 0, top)
    b(e0, e1, -8.7, -2.5, 2.3, top)
    b(e0, e1, -2.5, 4.2, 0, top)
    b(e0, e1, 12, 17.9, 0, top)
    b(e0, e1, 4.2, 12, 6.2, top)
    for w, z in ((.7, 2.8), (1.7, 4.2), (2.8, 5.3)):
        z1 = {.7: 4.2, 1.7: 5.3, 2.8: 6.2}[w]
        b(e0, e1, 4.2, 4.2 + w, z, z1)
        b(e0, e1, 12 - w, 12, z, z1)
    # Parapet and the long roof lights.
    b(-69, x, n, n + .5, top, top + .5)
    b(x - .5, x, n + .5, 17.9, top, top + .5)
    for q in ((-34, -12, -1.3, -.5), (-34, -20, 8.5, 9.3), (-37, -36.2, -12, 3)):
        b(*q, top, top + .4)
    # The performance building, its low window to the plaza, and its three roof lights.
    b(8.3, 26.2, 13.6, 49.7, 0, top)
    b(8.3, 11.5, 11.6, 13.6, 0, top)
    b(20, 26.2, 11.6, 13.6, 0, top)
    b(11.5, 20, 11.6, 13.6, 2.5, top)
    b(8.3, 26.2, 11.6, 12.1, top, top + .5)
    for a in (12.2, 17.2, 22.2):
        b(a - .4, a + .4, 17, 44, top, top + .4)
    # The low wall of the plaza towards the valley, the stairs, and the ramp between its walls.
    b(x, 26, n, n + .5, 0, .9)
    for i in range(6):
        b(x - 5 * (i + 1), x - 5 * i, 17.9, 33, 0, 1.25 * (i + 1))
    for i in range(6):
        b(-1.1, 6.6, 49.7 + 8.4 * i, 49.7 + 8.4 * (i + 1), 0, 1.25 * (i + 1) - .8)
    b(-1.7, -1.1, 33, 100.3, 0, top)
    b(6.6, 7.3, 49.7, 100.3, 0, top)

    outline = s.ring([(-69, n), (26.1, n), (26.1, 1.7), (8.3, 1.7), (8.3, 11.6), (26.2, 11.6), (26.2, 49.7), (7.3, 49.7), (7.3, 100.4),
                      (-1.7, 100.4), (-1.7, 33), (-37.4, 33), (-37.4, 17.9), (-38, 17.9), (-38, -3), (-69, -3)])
    # The pointed arch in the long brick wall.
    mark = ['###########',
            '####.######',
            '###...#####',
            '##.....####',
            '##.....#..#',
            '##.....#..#',
            '##.....####']
    return {'o': [outline], 'p': p, 'v': 205, 'g': mark}
