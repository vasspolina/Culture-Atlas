"""Artizon Museum, in Museum Tower Kyobashi, 1-7-2 Kyobashi, Chuo-ku, Tokyo.

The record is the museum run by the Ishibashi Foundation; by the organisation rule it is drawn as the building it
occupies: Museum Tower Kyobashi (OpenStreetMap way 187797448, 'ミュージアムタワー京橋', wikidata Q107488785), Nikken
Sekkei, built by Toda Corporation 2016-2019 on the site of the old Bridgestone Building. The museum takes floors 1 to 7
(lobby and cafe 1-3, galleries 4-6, offices 7); offices fill 10 to 23. The museum front was moved to the Chuo-dori side
(west); the long north side faces Yaesu-dori.

Published: height 149.56 m (Japanese Wikipedia, OpenStreetMap; the museum's own page gives 149.22 m), 23 floors above
ground, building area 2,212.83 m2, 8 m glass at the 1st and 2nd floors, atrium 16.5 m over floors 3-5 (Artizon
"Architecture and Design" page). Office floors are plain rectangles wrapped in aluminium louvers to the top, with
plant space and skip-floor roof gardens inside the louver screen (Nikken Sekkei plans on ArchDaily).

Sources: OpenStreetMap outline (way 187797448), taken as right: a near-rectangle 73.3 m by 33.9 m, about 2,480 m2,
close to the published building area plus the overhang. Photographs: Wikimedia Commons Museum_Tower_Kyobashi_201912.jpg
(west front from Chuo-dori), the museum's frontal photograph of the west face and its corner view of the south-west
colonnade, ArchDaily photographs (north-east view of the louvered shaft, night view, roof crown).
Estimates from those photographs: the podium top at about 34 m (measured against the 34 m width of the west face in
the frontal photograph: it is the museum's seven floors), the recessed ground storey under an 8.4 m overhang, set
back about 4 m on the west and south-west, the stone-clad block at the north-west corner about 9 m wide, the louver
shaft set in about 0.8 m from the podium faces, its flat roof at about 142 m, and the louver crown rising from about
145 m mid-side to 149.56 m at the corners (the photographs show the crown edge sweeping up toward the corners).

Frame: h.site(117.25) at the north-west corner of the mapped outline; `along` runs east-south-east with the long north
face on Yaesu-dori (0 at Chuo-dori, 73.3 m at the east end), `out` runs south-south-west across the block (0 on the
north face, about 34 m on the south face, toward the TODA Building).
"""


def draw(h):
    s = h.site(117.25, 35.6790325, 139.771751)
    P = h.part
    outline = s.ring([(0, 0), (73.33, 0), (74.55, 33.45), (0.63, 33.91)])

    def inset(d, west=None, south=None):
        """The outline pulled in by d (or by `west` on the west face, `south` on the south face)."""
        w = d if west is None else west
        so = d if south is None else south
        return s.ring([(0 + w, 0 + d), (73.33 - d, 0 + d), (74.55 - d, 33.45 - so), (0.63 + w, 33.91 - so)])

    podium, crown_hi, crown_lo, roof = 34.0, 149.56, 145.0, 142.0
    parts = [
        # ground storey: glass behind round columns, recessed under the podium on the west and south-west
        P(s.ring([(4, 0), (73.33, 0), (74.55, 33.45), (40, 33.6), (40, 29.6), (4.6, 29.9)]), 0, 8.4),
        # the museum podium (floors 2-7), glass box on Chuo-dori, overhanging the ground storey
        P(outline, 8.4, podium),
        # the stone-clad block at the north-west corner, standing slightly proud of the glass
        P(s.box(-0.6, 9.2, -0.4, 9.0), 8.4, podium + 0.6),
        # the louvered office shaft (plant floors 8-9, offices 10-23), set in a little from the podium
        P(inset(0.8), podium, roof),
    ]
    # the louver crown: a screen round the roof, rising from mid-side toward the corners
    corners = [(0.8, 0.8), (72.53, 0.8), (73.75, 32.65), (1.43, 33.11)]
    n = 6
    for i in range(4):
        (a0, o0), (a1, o1) = corners[i], corners[(i + 1) % 4]
        L = ((a1 - a0) ** 2 + (o1 - o0) ** 2) ** 0.5
        ua, uo = (a1 - a0) / L, (o1 - o0) / L
        na, no = uo, -ua
        # inward normal: toward the centre of the roof
        ca, co = 37.3, 17.0
        if (ca - a0) * na + (co - o0) * no < 0:
            na, no = -na, -no
        t = 1.5
        for j in range(n):
            f0, f1 = j / n, (j + 1) / n
            mid = abs((f0 + f1) / 2 - 0.5) * 2          # 0 mid-side, 1 at the corners
            top = round(crown_lo + (crown_hi - crown_lo) * mid ** 1.6, 2)
            p0 = (a0 + ua * L * f0, o0 + uo * L * f0)
            p1 = (a0 + ua * L * f1, o0 + uo * L * f1)
            parts.append(P(s.ring([p0, p1, (p1[0] + na * t, p1[1] + no * t), (p0[0] + na * t, p0[1] + no * t)]), roof, top))
    # the louver corners, the crown's highest points
    for a, o in corners:
        da = 3.0 if a < 37 else -3.0
        do = 3.0 if o < 17 else -3.0
        parts.append(P(s.ring([(a, o), (a + da, o), (a + da, o + do), (a, o + do)]), roof, crown_hi))
    # plant housings on the roof, inside the screen
    parts.append(P(s.box(14, 44, 9, 25), roof, roof + 3.5))
    return {
        'o': [outline],
        'p': parts,
        'v': 135,
        'g': [
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '.#########.',
            '.###.#.#.#.',
            '.#########.',
            '.###.#.#.#.',
            '.#.#.#.#.#.',
        ],
    }
