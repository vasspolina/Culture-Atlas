"""Fuller Craft Museum, 455 Oak Street, Brockton, Massachusetts, by J. Timothy Anderson and Associates, with Doris Cole as lead
architect; building began in 1967 and it opened in January 1969 as the Brockton Art Center (Wikipedia).

A village of low flat-roofed blocks around courts and pools at the edge of Upper Porter Pond. What marks it are the shingled
lean-to monitors that rise from the flat roofs, most of them in facing pairs, three in a row over the great room by
the water. An upper gallery bridges the patio on posts between the two pond-side blocks, and one enters from
the drive through a tall slanted gatehouse and along a roofed footbridge.

Measured, from the USGS laser scan of 2021 (MA_CentralEastern_1_2021), in metres above the courts: roofs 3.3 to 6.7, monitors 7 to 9,
gatehouse 6.6 to 8.6, footbridge roof 6.4, and every plan line. OpenStreetMap maps only the studio block (way 212257075), about 1 m
from the scan. The order of rooms and the footbridge were checked against the architects' plan (schwartzsilver.com). The ground
rises 2 m towards the drive, so the gatehouse stands shorter in life. Estimated from photographs: the undersides of the bridges, their
posts, the thickness of the gatehouse. A storage addition is planned on the south-west; it is not drawn.

`along` runs north-east towards the pond (bearing 45.5), `out` runs south-east.
"""


def draw(h):
    s = h.site(45.5, 42.102611, -71.045361)
    part, box = h.part, s.box
    OUT, IN, UP, DOWN = 135.5, 315.5, 45.5, 225.5      # the bearing a monitor's roof falls towards

    def lean(a0, a1, o0, o1, eave, top, fall, base=None):
        q = part(box(a0, a1, o0, o1), eave - .2 if base is None else base, top, top - eave, 'skillion')
        q[5] = fall
        return q

    p = [
        # The studios at the north-west end.
        part(box(-35, -23.2, -50.2, -33.6), 0, 5),
        lean(-35, -25.8, -50.2, -46.7, 5.2, 7.5, IN),
        lean(-35, -25.8, -36.7, -33.6, 5.2, 7.4, OUT),
        # The low hall with offices, and its porch.
        part(box(-26.3, -9.8, -34.1, -23.6), 0, 3.4),
        part(box(-28.3, -26.3, -32.4, -29.7), 2.9, 3.3),
        # The great room by the pond and its three monitors.
        part(box(-9.8, 6, -34.3, -9.2), 0, 6.7),
        lean(-9.8, 6, -34.3, -26, 6.8, 8.9, OUT),
        lean(-6.5, 6, -25.7, -19, 6.8, 9, OUT),
        lean(-6.5, 6, -18.8, -12.2, 6.8, 9, OUT),
        lean(-14.3, -9.2, -13.6, -9, 6.5, 8.9, DOWN, 0),
        # The gallery that bridges the patio.
        part(box(-9.8, -6.1, -9.2, 5.6), 3.2, 6.3),
        # The block across the patio, with one large monitor.
        part(box(-9.8, 2.5, 5.6, 22.2), 0, 6.3),
        lean(-6.6, 2.5, 13.6, 22.2, 6.5, 9.2, UP),
        # The gallery wing along the south-east side.
        part(box(-35, -9.8, 13.6, 22.2), 0, 6.3),
        part(box(-42.7, -35, 13.7, 22.2), 0, 5.3),
        part(box(-35, -32.8, 13.6, 22.2), 6.3, 8.5),
        lean(-32.8, -26.3, 13.6, 16.6, 6.5, 8.5, IN),
        lean(-32.8, -26.3, 19, 22.2, 6.5, 8.6, OUT),
        lean(-24.2, -13.5, 13.6, 16.6, 6.5, 8.5, IN),
        lean(-24.2, -13.5, 19, 22.2, 6.5, 8.6, OUT),
        # The middle block, and the block between it and the studios.
        part(box(-42.9, -22.2, -9.4, 6.6), 0, 5),
        lean(-35.1, -26, -9.4, -6.6, 5.2, 7.4, IN),
        lean(-35.1, -26, 3.5, 6.6, 5.2, 7.3, OUT),
        part(box(-42.8, -23.2, -24.1, -15.3), 0, 5),
        lean(-35, -26, -24.1, -21, 5.2, 7.4, IN),
        lean(-35, -26, -18.4, -15.3, 5.2, 7.3, OUT),
        # Low links between the blocks.
        part(box(-39.8, -34.8, -15.3, -9.4), 0, 4.2),
        part(box(-26.3, -23.3, -15.3, -9.4), 0, 3.4),
        part(box(-39.8, -34.8, 6.6, 13.7), 0, 4.2),
        part(box(-26.8, -23.6, 6.6, 13.7), 0, 3.9),
        # The roofed footbridge and the gatehouse on the drive.
        part(box(-9.8, -6, 22.2, 40.3), 6.1, 6.4),
        part(box(-9.8, -6, 22.2, 40.3), 2.5, 2.9),
        lean(-12.1, -11.3, 40.3, 45.3, 6.5, 8.7, IN, 0),
        lean(-5.7, -4.9, 40.3, 45.3, 6.5, 8.7, IN, 0),
        part(box(-11.3, -5.7, 40.3, 45.3), 0, 2.2),
    ]
    # The gatehouse roof, a thin slope cut in strips so that the passage stays open under it.
    p += [part(box(-11.3, -5.7, 40.3 + i / 2, 40.8 + i / 2), 6.3 + .22 * i, 6.61 + .22 * i) for i in range(10)]
    for o in (-6.6, -3.6, -.6, 2.4):
        p += [part(box(a, a + .3, o, o + .3), 0, 3.2) for a in (-9.7, -6.5)]
    for o in (26.6, 31, 35.4, 39.7):
        for a in (-9.7, -6.4):
            p += [part(box(a, a + .3, o, o + .3), 0, 2.5), part(box(a, a + .3, o, o + .3), 2.9, 6.1)]
    outline = [s.box(-35, -23.2, -50.2, -34.1), s.box(-26.3, 6, -34.1, -24.1), s.box(-42.9, -22.2, -24.1, 22.2), s.box(-22.2, 6, -24.1, 22.2),
               s.box(-9.8, -6, 22.2, 40.3), s.box(-12.1, -4.9, 40.3, 45.3)]
    # Three monitors in a row above the water, the long flat roof running on.
    mark = ['#...#...#..',
            '##..##..##.',
            '#.#.#.#.#.#',
            '#..##..##.#',
            '#.........#',
            '#.........#',
            '###########',
            '...........',
            '##.###.####']
    return {'o': outline, 'p': p, 'v': 212, 'g': mark}
