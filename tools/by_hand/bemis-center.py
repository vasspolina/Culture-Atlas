"""Bemis Center for Contemporary Arts, 724 S 12th Street, Omaha: the former McCord-Brady wholesale grocery warehouse
at the north-west corner of 12th and Leavenworth (the painted sign on its south wall still reads WHOLESALE GROCERS),
home of the Bemis since 2003. A five-storey red-brick block with a corbelled cornice and arched top-floor windows; along
Leavenworth Street a one-storey glazed front (the LOW END venue and entrance) stands on the old loading dock, and a
steel canopy runs over the ramp along the 12th Street side. The building is closed for improvements from 2027; no new
volume is announced, so only the standing building is drawn.

Sources: OpenStreetMap way 388497648 (named, traced from Bing: about 45 m by 47 m, with a 2.5 m step in the west wall
and the glazed front inside its south edge); Esri World Imagery (the brick roof, the 5 m glazed strip on the south, the
roof bulkhead, the canopy strip on the east); the exterior photograph by Colin Conces on the Bemis's e-flux page,
taken from above the corner of 12th and Leavenworth, looking north-west. Published: five storeys (photograph), gallery
on the main floor, studios on floors 2 and 3, LOW END in the basement (bemiscenter.org). Estimated: the height,
23 m to the top of the cornice (five warehouse floors on a raised ground floor, scaled against the 45 m Leavenworth
front in the photograph); the glazed front 4.5 m; the canopy at about 4 m; the bulkhead 3 m.

Frame: `along` runs east along the Leavenworth front (bearing 90.6, the bearing of the mapped walls), `out` runs south;
positions are taken from the mapped corners with Site.of.
"""


def draw(h):
    o = [[-95.932108, 41.252392], [-95.9321071, 41.252455], [-95.9320869, 41.2524549], [-95.9320818, 41.2528166],
         [-95.9325962, 41.2528208], [-95.9325989, 41.2526325], [-95.9326289, 41.2526328], [-95.9326322, 41.2523962],
         [-95.932108, 41.252392]]
    s = h.site(90.6, 41.2523962, -95.9326322)          # origin: the south-west corner of the mapped outline
    pts = [s.of(p) for p in o[:-1]]
    # mapped corners in the frame: (along, out); out is negative going north
    a_e = pts[2][0]                     # east wall of the brick block (~43.9 m)
    o_n = pts[3][1]                     # north wall (~-47 m)
    a_wn = pts[4][0]                    # west wall of the north half (stepped in ~2.5 m)
    o_step = pts[5][1]                  # where the west wall steps (~-26.3 m)
    a_pe = pts[0][0]                    # east end of the glazed front (~42.2 m)
    o_s = -5.3                          # south wall of the brick block, behind the 5.3 m glazed front
    TOP = 23.0
    P = h.part
    parts = [
        # brick block, five storeys, its west wall stepped as mapped
        P(s.ring([(0, o_s), (a_e, o_s), (a_e, o_n), (a_wn, o_n), (a_wn, o_step), (0, o_step)]), 0, TOP - 1.0),
        # corbelled cornice band, a little proud of the walls
        P(s.ring([(-0.3, o_s + 0.3), (a_e + 0.3, o_s + 0.3), (a_e + 0.3, o_n - 0.3), (a_wn - 0.3, o_n - 0.3),
                  (a_wn - 0.3, o_step - 0.3), (-0.3, o_step - 0.3)]), TOP - 1.0, TOP),
        # roof bulkhead (stair and lift)
        P(s.box(13.5, 19.0, -19.5, -23.0), TOP, TOP + 3.0),
        # glazed one-storey front along Leavenworth Street, on the old loading dock
        P(s.box(0, a_pe, 0, o_s), 0, 4.5),
        # its roof edge, a thin overhang
        P(s.box(-0.2, a_pe + 0.3, 0.4, o_s), 4.2, 4.6),
        # steel canopy over the ramp along 12th Street
        P(s.box(a_e, a_e + 6.0, -1.5, -31.0), 3.8, 4.2),
        # canopy posts at its outer edge
    ] + [P(s.box(a_e + 5.6, a_e + 6.0, y, y - 0.4), 0, 3.8) for y in (-2.0, -11.5, -21.0, -30.5)]
    return {
        'o': [o],
        'p': parts,
        'v': 315,
        'g': [
            "###########",
            "#.#.#.#.#.#",
            "###########",
            "#.#.#.#.#.#",
            "###########",
            "#.#.#.#.#.#",
            "###########",
            "#.#.#.#.#.#",
            "###########",
            "#.........#",
            "###########",
        ],
    }
