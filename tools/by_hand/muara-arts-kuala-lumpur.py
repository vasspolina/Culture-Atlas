"""Muara Arts Gallery, 16-22 Medan Pasar (address 18 Medan Pasar), Kuala Lumpur.

The record is a not-for-profit gallery started by the Creador Foundation; by the organisation rule it is drawn as the
building it occupies: a row of 1930s Art Deco shophouses on the west side of the Medan Pasar square, reused as one
gallery (opened 1 November 2026) to a design by Dr. Tan LM Architect and Sean Carpenter of Linear Vista. The gallery
gives "six Art Deco shophouses" of three storeys (The Star), about 16,000 sq ft (gallery) or 1,858 m2 (The Star). The
front faces east onto the square; the backs face west toward the Klang and Gombak rivers. The Foster + Partners
theatre next door (due 2029) is not built and is not drawn.

Sources: OpenStreetMap ways 1320376396 (no. 16), 1320376395 (no. 18), 1320376397 (no. 20) and 1136511393 (no. 22,
a double plot), taken as right: plots about 6.0, 6.9, 6.1 and 13.8 m wide on the square and about 30 m deep, between
the nine-storey no. 10 to the south and Wisma Maran (no. 28) to the north. The gallery's own rendering
'Muara Arts Gallery Buildings' (muaraarts.org) shows the three facades together, left to right from the square: a
double-width front with a raised parapet panel (16-18), a narrow front with three arched top windows and a small
stepped gable (20), and the wide 'KH' front with the gallery sign and a stepped central tower (22). The Star's
photograph of 3 November 2026 shows the KH front as built: three storeys, four bays, pilasters rising to a stepped
crown, a glass tower to its right (north).
Published: three storeys, six shophouses, floor area above. Estimated from the photographs (storeys about 4.5 m): the
KH front parapet about 15 m, its central tower about 19 m and the shoulders beside it about 17 m; 16-18 about 14.5 m
with its raised panel to 16 m; no. 20 about 14 m with its gable to 15.5 m. The rear of the plots is not seen in any
photograph I found and is drawn at the front height, flat.

Frame: h.site(15.7) at the south front corner of no. 16; `along` runs north-north-east up the square front (0 at the
south end of no. 16, about 32.8 m at the north end of no. 22), `out` runs east-south-east toward the square (0 on the
front, about -30 m at the back).
"""


def draw(h):
    s = h.site(15.7, 3.1474048, 101.695781)
    P = h.part
    no16 = [[101.6957967, 3.1474559], [101.695781, 3.1474048], [101.6955119, 3.1474763], [101.6955315, 3.1475327], [101.6957967, 3.1474559]]
    no18 = [[101.6957967, 3.1474559], [101.6955315, 3.1475327], [101.6955488, 3.1475912], [101.6958128, 3.1475163], [101.6957967, 3.1474559]]
    no20 = [[101.6958128, 3.1475163], [101.6955488, 3.1475912], [101.6955639, 3.1476445], [101.695828, 3.1475696], [101.6958128, 3.1475163]]
    no22 = [[101.695828, 3.1475696], [101.6958608, 3.1476885], [101.6958375, 3.1476934], [101.6955993, 3.147765], [101.6955639, 3.1476445], [101.695828, 3.1475696]]
    outline = [no16[1], no16[0], no18[4], no20[4], no22[1], no22[3], no22[4], no20[2], no18[2], no16[3], no16[2], no16[1]]
    parts = [
        P(no16, 0, 14.5), P(no18, 0, 14.5),          # 16-18: one double-width front
        P(s.box(2.5, 10.4, -1.2, 0), 14.5, 16.0),    # its raised parapet panel
        P(no20, 0, 14.0),                            # no. 20, arched top windows
        P(s.box(14.6, 17.6, -1.0, 0), 14.0, 15.0),   # its small stepped gable
        P(s.box(15.4, 16.8, -1.0, 0), 15.0, 15.6),
        P(no22, 0, 15.0),                            # no. 22: the KH front, gallery entrance
        P(s.box(22.5, 29.5, -1.6, 0), 15.0, 16.0),   # shoulders of the stepped crown
        P(s.box(23.4, 28.6, -1.4, 0), 16.0, 17.0),
        P(s.box(24.3, 27.7, -1.2, 0), 17.0, 18.2),   # the central tower with the KH roundel
        P(s.box(25.0, 27.0, -1.0, 0), 18.2, 19.0),
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 285,
        'g': [
            '.....#.....',
            '....###....',
            '....###....',
            '##.#####...',
            '##########.',
            '##.#.#.#.##',
            '##########.',
            '##.#.#.#.##',
            '##########.',
            '#..#.#...#.',
            '#..#.#...#.',
        ],
    }
