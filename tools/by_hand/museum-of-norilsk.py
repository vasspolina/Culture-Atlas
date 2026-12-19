"""Museum of Norilsk (Muzei Norilska), Leninsky Prospekt 14, Norilsk: the main building of the city museum complex,
the former Lenin cinema (kinoteatr imeni V. I. Lenina) of 1960, a Stalin-era cinema hall with its gable end on the
prospekt. Only this building; the log "First House of Norilsk" (a branch of the museum) stands about 9 m behind its
north-east end and is not part of it, and AMMA, the planned art museum in a former shopping centre, is elsewhere.

Sources: OpenStreetMap way 93681757 ("музей Норильска", Leninsky Prospekt 14, building:levels 4), kept as the
outline (a rectangle of about 28.5 by 44.4 m whose long axis runs north-east from the prospekt); Esri World Imagery
(a pink gabled roof about 17 to 18 m wide with its ridge along the long axis, narrower flat strips either side, no
fly tower or rear block); komandirovka.ru (the museum occupies the former Lenin cinema, built 1960). Wikimedia
Commons photographs: "Музей (бывший кинотеатр им. В.И. Ленина), Ленинский проспект 14, г. Норильск.jpg" and
"Lp14 (2).jpg" (the front from the prospekt: a full-width two-storey front with a cornice, four tall piers framing
three window bays under the word МУЗЕЙ, and above the middle a raised gable wall with a fan window under a low
pediment, the outer parts of the front lower; a broad stair between low parapet blocks), "Lp14 (3).jpg" (the
north-west side: a long two-storey wall, a band of small windows above it, a low gabled roof running back from the
pediment), "Lp14 (1).jpg" (the front and south-east side from the south).

Published: the plan (from the mapped outline). No height is published. Estimates, scaled from the front photographs
with the front taken as the mapped 28.5 m: outer front and hall walls 14.4 m, portico cornice 13.7 m, the raised
middle (pediment wall and the upper storey of the hall) 18 m wide to 19 m, pediment apex and roof ridge 21.4 m; the
stair and its parapet blocks about 1.2 and 1.6 m. The upper storey of the hall is drawn set back to the width of the
pediment, as the roof strips in the aerial view and the open sky above the outer front in the photographs show.

`along` runs north-north-west (bearing 327) along the front on Leninsky Prospekt, from its south corner (69.3457309,
88.2081005); `out` runs square to it into the building, to the north-east. The building fills along 0 to 28.5 and
out 0 to 44.4; the stair stands in front of it, at out -3.5 to 0. The record's pin is on the building, at about
(21.3, 33.5).
"""

OUTLINE = [[88.2081005, 69.3457309], [88.2077078, 69.3459466], [88.20866, 69.3461623], [88.2090527, 69.3459466],
           [88.2081005, 69.3457309]]

W = 28.5          # front width
D = 44.4          # depth from the prospekt
M0, M1 = 5.3, 23.2   # the raised middle: pediment wall and upper storey of the hall


def draw(h):
    s = h.site(327, 69.3457309, 88.2081005)
    part = h.part
    p = [
        # the hall and the outer parts of the front, two storeys under one cornice
        part(s.box(0, W, 0, D), 0, 14.4),
        # the raised middle: pediment wall in front, upper storey of the hall behind it
        part(s.box(M0, M1, 0, D), 14.4, 19.0),
        # the low gabled roof, ridge running back from the pediment
        part(s.box(M0, M1, 0, D), 19.0, 21.4, 2.4, 'gabled'),
        # the portico: four piers and their entablature, standing a little proud of the front
        part(s.box(M0 + 0.5, M1 - 0.5, -0.6, 0), 0, 13.7),
        # the cornice band across the whole front
        part(s.box(0, W, -0.4, 0), 12.9, 14.4),
        # the stair in three flights of steps
        part(s.box(8.5, 20.0, -3.5, -2.4), 0, 0.4),
        part(s.box(8.5, 20.0, -2.4, -1.4), 0, 0.8),
        part(s.box(8.5, 20.0, -1.4, -0.6), 0, 1.2),
        # the low parapet blocks either side of the stair
        part(s.box(5.0, 8.5, -3.5, -0.6), 0, 1.6),
        part(s.box(20.0, 23.5, -3.5, -0.6), 0, 1.6),
        # the plinth along the outer parts of the front
        part(s.box(0, 5.0, -0.8, 0), 0, 1.0),
        part(s.box(23.5, W, -0.8, 0), 0, 1.0),
    ]
    mark = [
        '....###....',
        '..#######..',
        '..##...##..',
        '..#.#.#.#..',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [OUTLINE], 'p': p, 'v': 57, 'g': mark}
