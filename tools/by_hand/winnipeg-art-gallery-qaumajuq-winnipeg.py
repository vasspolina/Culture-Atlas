"""Winnipeg Art Gallery-Qaumajuq, 300 Memorial Boulevard, Winnipeg: the gallery by Gustavo da Roza (opened 1971) and
Qaumajuq, the Inuit art centre by Michael Maltzan Architecture (opened 2021), joined at its south end.

Da Roza's building fills a triangular block on the west side of Memorial Boulevard, an arrowhead that points north
(his own words, quoted by the Winnipeg Architecture Foundation): reinforced concrete faced with Tyndall stone, walls
with almost no windows standing up as parapets round a sunken roof garden, the prow at the north apex, the main
entrance sliced into the mass on Memorial, a lower block to the south and a dark box rising behind the walls.
Qaumajuq, four storeys, stands south of it at Memorial and St. Mary Avenue: an off-white stone volume with undulating
walls lifted over a recessed glazed ground floor.

Sources: OpenStreetMap (multipolygon 20044708, Winnipeg Art Gallery: the wedge's way 25273914 and Qaumajuq's way
308826470, with the parts 307192436 to 307192438, 308816647 and 1382143290), whose outlines are taken here as they
are; the stored assets/buildings file for this id was the parkade across Memorial (way 25123629) and is not used. The
Winnipeg Architecture Foundation's photographs: Memorial Boulevard from the north-east (2019), the east wall from the
entrance steps, an aerial view from the Bay in 1973 (prow, the notch with its skylight, the dark box, people on the
roof garden), and da Roza's model. Wikipedia for the floors and Qaumajuq's storeys.

Published: none of the heights. Estimated from the photographs: the walls 21 m, the apex 22 m, the notch near the apex
17.5 m, the roof garden 17 m, the dark box 25 m, the south block 14 m. Qaumajuq: OpenStreetMap's 15 m and the
stone volume from 5 m, which agree with the 2019 view. The walls' slight taper is left out.

The frame stands at 49.8895 N, 97.1505 W with `along` running north and `out` east; points below are written (east,
north) in metres, as the outlines were measured. Memorial Boulevard runs along the east side; the prow is at north 58.6.
The record's pin (49.89, -97.149) stands on the parkade east of Memorial, about 110 m north-east of the gallery's
middle (49.8892, -97.1506).
"""

WAG = [(-18.9, 58.6), (-17.0, 55.2), (-14.2, 49.9), (-13.9, 49.5), (9.0, 7.2), (13.0, 8.8), (26.0, -24.2),
       (33.7, -43.2), (16.2, -27.4), (-10.6, -37.8), (-21.0, -41.8), (-22.6, -42.4), (-29.5, -51.3), (-30.4, -52.5),
       (-29.2, -34.6), (-28.9, -20.8), (-23.9, -18.1), (-22.4, 5.0)]
SOUTH = [(-16.8, -29.7), (-28.7, -34.4), (-29.2, -34.6), (-30.4, -52.5), (-22.6, -42.4), (16.2, -27.4), (33.7, -43.2),
         (26.0, -24.2), (20.5, -15.2), (19.9, -15.3), (14.7, -17.3)]
BOX = [(-21.2, -18.4), (-16.8, -29.7), (14.7, -17.3), (10.0, -5.8)]
NORTH = [(-18.9, 58.6), (-17.0, 55.2), (-14.2, 49.9), (-13.9, 49.5), (9.0, 7.2), (13.0, 8.8), (20.5, -15.2),
         (14.7, -17.3), (10.0, -5.8), (-21.2, -18.4), (-23.9, -18.1), (-22.4, 5.0)]
APEX = [(-18.9, 58.6), (-17.0, 55.2), (-14.2, 49.9), (-13.9, 49.5), (-9.84, 42.0), (-20.0, 42.0)]
QAUMAJUQ = [(-28.3, -51.2), (-28.4, -52.7), (-28.1, -54.2), (-27.2, -55.4), (-26.2, -56.3), (-24.6, -56.7),
            (-23.0, -56.7), (-21.4, -56.1), (-20.1, -55.7), (-18.2, -55.8), (-16.3, -55.9), (-14.9, -54.8),
            (-13.7, -54.0), (-14.3, -56.6), (-7.7, -57.9), (-6.4, -52.7), (-4.6, -52.9), (-2.8, -53.4), (-1.0, -54.1),
            (-0.4, -54.3), (1.6, -54.0), (4.9, -55.2), (8.3, -56.6), (11.3, -58.1), (13.1, -57.5), (14.8, -57.4),
            (16.2, -57.5), (18.5, -58.4), (20.0, -59.7), (21.5, -61.4), (23.0, -59.7), (24.3, -59.0), (33.3, -55.5),
            (35.1, -53.9), (36.2, -52.2), (36.3, -50.6), (35.6, -48.6), (34.9, -46.2), (34.6, -44.3), (32.8, -43.4),
            (31.7, -42.8), (30.6, -41.9), (29.3, -40.1), (24.8, -40.2), (23.8, -40.0), (23.1, -39.5), (22.8, -38.3),
            (22.8, -37.4), (23.0, -36.3), (23.3, -35.3), (23.1, -34.4), (22.6, -33.3), (21.2, -32.1), (19.8, -31.8),
            (18.3, -32.3), (16.9, -32.4), (15.5, -32.2), (15.3, -31.4), (16.2, -27.4), (-10.6, -37.8), (-21.0, -41.8)]
GLASS = [(-10.6, -37.8), (-11.0, -39.9), (-13.5, -53.0), (-6.1, -51.5), (0.0, -51.5), (2.3, -53.5), (3.2, -53.6),
         (5.6, -53.7), (14.6, -54.4), (18.7, -56.5), (19.7, -56.6), (20.5, -56.3), (22.3, -55.3), (29.4, -53.5),
         (31.3, -53.1), (32.3, -52.6), (32.7, -51.8), (32.9, -51.0), (32.7, -49.9), (32.1, -46.5), (31.4, -45.9),
         (24.1, -43.1), (23.6, -42.6), (23.1, -39.5), (22.8, -38.3), (22.8, -37.4), (23.0, -36.3), (23.3, -35.3),
         (23.1, -34.4), (22.6, -33.3), (21.2, -32.1), (19.8, -31.8), (18.3, -32.3), (16.9, -32.4), (15.5, -32.2),
         (15.3, -31.4), (16.2, -27.4)]


def strip(a, b, t0, t1, inward, width=2.0):
    """A wall strip along the line a-b, from fraction t0 to t1, `width` m thick towards `inward` (a unit vector)."""
    p = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    p0, p1 = p(t0), p(t1)
    dx, dy = inward[0] * width, inward[1] * width
    return [p0, p1, (p1[0] + dx, p1[1] + dy), (p0[0] + dx, p0[1] + dy)]


def draw(h):
    s = h.site(0, 49.8895, -97.1505)
    R = lambda pts: s.ring([(n, e) for e, n in pts])
    P = h.part
    east_a, east_b, east_in = (-13.9, 49.5), (9.0, 7.2), (-0.879, -0.476)
    jog_a, jog_b, jog_in = (13.0, 8.8), (20.5, -15.2), (-0.956, -0.299)
    west_a, west_b, west_in = (-18.9, 58.6), (-22.4, 5.0), (0.998, -0.065)
    west_c = (-23.9, -18.1)
    parts = [
        P(R(SOUTH), 0, 14),                                      # the south block, entrance side
        P(R(BOX), 0, 25),                                        # the dark box behind the walls
        P(R(NORTH), 0, 17),                                      # the wedge up to the roof garden
        P(R(APEX), 0, 22),                                       # the apex at the prow
        P(R(strip(east_a, east_b, 0.177, 0.414, east_in)), 17, 17.5),   # the notch by the apex
        P(R(strip(east_a, east_b, 0.414, 1.0, east_in)), 0, 21),         # the long wall on Memorial
        P(R([(9.0, 7.2), (13.0, 8.8), (11.0, 7.6), (8.0, 6.0)]), 0, 21),
        P(R(strip(jog_a, jog_b, 0.0, 1.0, jog_in)), 0, 21),              # the wall over the entrance slice
        P(R(strip(west_a, west_b, 0.31, 1.0, west_in)), 0, 21),          # the west wall
        P(R(strip(west_b, west_c, 0.0, 1.0, (0.998, 0.064))), 0, 21),
        P(R(GLASS), 0, 5),                                       # Qaumajuq: glazed ground floor
        P(R(QAUMAJUQ), 5, 15),                                   # its stone volume, lifted
    ]
    return {
        'o': [R(WAG), R(QAUMAJUQ)],
        'p': parts,
        'v': 215,
        'g': [
            '...........',
            '...........',
            '...........',
            '...##......',
            '...##....##',
            '...#####.##',
            '..#########',
            '###########',
            '###########',
            '###########',
            '...........',
        ],
    }
