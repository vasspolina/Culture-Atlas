"""Springfield Museums, the Quadrangle, 21 Edwards Street, Springfield, Massachusetts: the William Pynchon Memorial
Building (Max Westhoff, 1927, built for the Connecticut Valley Historical Society; since June 2017 The Amazing World of
Dr. Seuss Museum).

The record stands for the five museums round the Quadrangle, which stand in separate buildings: the Science Museum
with the Welcome Center, the Museum of Fine Arts, the George Walter Vincent Smith Art Museum, the Wood Museum of
Springfield History and the Pynchon building. The pin falls on the Pynchon building (OpenStreetMap way 118861656,
"The Amazing World of Dr. Seuss Museum"), so that is the one drawn. It stands apart: the brick arcade beside the
Welcome Center is a covered walk, and OpenStreetMap maps a gap of about 4 m between the two. Nothing else is drawn.

The building is Georgian Colonial Revival: two storeys of grey ashlar on a raised basement. The middle has a slate
hipped roof with three dormers on the front; the two ends have a lower pitched roof. Each end bay of the front is an
open two-storey loggia of columns under the roof and its entablature. The rear wing at the back of the middle is narrower.

Sources: OpenStreetMap way 118861656 (outline, 2 levels, no heights); the Esri World Imagery aerial, which shows the
higher hipped roof over the middle 17 m, the lower ridge running out to both ends, and the wing behind; photographs of
the front from the Quadrangle lawn (Springfield Museums' own site, Boston Magazine, WBUR, Dreamstime 408954412, and a
postcard titled with the building's name); Wikipedia for the architect and date. From the outline: the main block,
32.0 by 13.5 m, and the rear wing, 7.9 by 7.3 m. Scaled from the head-on photograph by the 32 m front: the basement
1.2 m, the eaves 9.2 m, the loggias 6.5 to 7 m wide. Estimated from it, as the ridges lie farther back: the middle ridge
13.2 m, the end ridges 11.7 m. The loggias' depth and the rear wing's height are estimated. Chimneys and the door
surround are left out.

Frame: h.site(37.7) at the south-west corner of the front: `along` runs north-east along the front, `out` runs
south-east, towards the Quadrangle lawn, so the building lies at negative `out`; in metres.
"""

LAT, LON = 42.1040459, -72.5864167
BEARING = 37.69

# OpenStreetMap way 118861656, [lon, lat]
RING = [[-72.5863083, 42.1043469], [-72.5864024, 42.1042581], [-72.5864716, 42.1042984], [-72.58653, 42.1042434],
        [-72.5864621, 42.1042038], [-72.5865505, 42.1041204], [-72.5864864, 42.1040857], [-72.5864375, 42.1040578],
        [-72.5864167, 42.1040459], [-72.5861791, 42.1042741], [-72.5863083, 42.1043469]]

L, D = 32.0, 13.5          # main block: length along the front, depth
LOG, LOGD = 6.5, 3.0       # end loggias: width, depth
BASE, EAVE, RIDGE, SIDE = 1.2, 9.2, 13.2, 11.7


def draw(h):
    s = h.site(BEARING, LAT, LON)
    P = h.part
    parts = [
        P(s.box(0, L, -D, 0), 0, BASE),                                   # raised basement under the whole block
        P(s.box(LOG, L - LOG, -D, 0), BASE, EAVE),                        # the middle of the front, five bays
        P(s.box(0, LOG, -D, -LOGD), BASE, EAVE),                          # wall behind the south-west loggia
        P(s.box(L - LOG, L, -D, -LOGD), BASE, EAVE),                      # wall behind the north-east loggia
        P(s.box(0, LOG, -LOGD, 0), EAVE - 1.2, EAVE),                     # entablature over the loggias
        P(s.box(L - LOG, L, -LOGD, 0), EAVE - 1.2, EAVE),
        P(s.box(-0.3, L + 0.3, -D - 0.3, 0.3), EAVE, SIDE, SIDE - EAVE, 'gabled'),     # the lower roof over the ends
        P(s.box(7.5, 24.5, -D - 0.3, 0.3), EAVE, RIDGE, RIDGE - EAVE, 'hipped'),       # the hipped roof over the middle
        # the steps to the door
        P(s.box(12.5, 20.0, 0, 2.5), 0, 1.1),
        P(s.box(12.5, 20.0, 2.5, 3.6), 0, 0.5),
        # rear wing behind the middle
        P(s.box(11.6, 19.5, -20.8, -D), 0, 8.5),
        P(s.box(11.3, 19.8, -21.1, -D), 8.5, 11.2, 2.7, 'hipped'),
    ]
    # loggia columns: three across each end of the front, one on each return
    for a in (0.45, LOG / 2, LOG - 0.45):
        for x in (a, L - a):
            parts.append(P(s.box(x - 0.35, x + 0.35, -0.8, -0.1), BASE, EAVE - 1.2))
    for x in (0.45, L - 0.45):
        parts.append(P(s.box(x - 0.35, x + 0.35, -LOGD + 0.1, -LOGD + 0.8), BASE, EAVE - 1.2))
    # dormers on the front slope
    for a in (12.4, 16.0, 19.6):
        parts.append(P(s.box(a - 0.85, a + 0.85, -4.4, -1.5), EAVE, 12.2, 0.8, 'gabled'))
    g = [
        '...#####...',
        '..#.#.#.#..',
        '.#########.',
        '###########',
        '#.#.....#.#',
        '#.#.#.#.#.#',
        '#.#.....#.#',
        '#.#.#.#.#.#',
        '#.#..#..#.#',
        '###########',
    ]
    return {'o': [RING], 'p': parts, 'v': (BEARING + 270) % 360, 'g': g}
