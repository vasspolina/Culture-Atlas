"""Fort George Museum, Brimstone Hill Fortress (Saint Kitts): the Fort George citadel on the hill's upper summit, finished
in the 1790s by British military engineers and restored from the 1960s; the museum fills its barrack rooms.

A polygonal ring of vaulted casemates of dark volcanic stone round a paved court, its flat top the gun platform, with
short works standing out at the corners. From aerial and court photographs captioned as the citadel and as the Fort
George Museum (alamy.com, dreamstime.com, thehistoryhub.com) and OpenStreetMap's outline (relation 9330515, a building
with its court as the hole), kept as it is; Esri World Imagery is too coarse here (zoom 17) for more than its place,
and shows the fort perhaps 5 to 8 m further west. One height for the whole ring, 6 m above the court: read from a
person at a door in the court photographs (the wall is a little over three times as tall); outside, where the ground
falls away, the walls show two rows of openings. The small roofed blocks at two corners are not drawn apart.
The frame is at the record's pin, which lies about 145 m south-west of the citadel, on the hill: `along` runs east,
`out` south.
"""

OUTER = [(89.1, -93.2), (97.7, -78.3), (91.7, -75.4), (95.2, -69.4), (100.6, -72.5), (108.8, -61.1), (124.0, -63.0),
         (124.3, -58.1), (124.6, -54.5), (129.3, -58.6), (128.8, -63.7), (139.1, -65.0), (143.4, -70.8), (148.3, -66.3),
         (150.6, -70.1), (146.6, -73.8), (152.5, -82.9), (145.9, -95.1), (153.2, -99.8), (151.7, -102.6), (143.4, -98.7),
         (140.4, -105.6), (124.3, -101.9), (122.2, -108.6), (117.9, -107.7), (118.8, -100.5)]
COURT = [(102.5, -87.8), (112.3, -71.3), (113.6, -71.3), (114.3, -72.8), (115.5, -73.0), (116.6, -71.6), (131.6, -73.6),
         (139.3, -83.1), (133.5, -94.7)]


def draw(h):
    s = h.site(90, 17.346944, -62.837222)
    # the ring in two pieces, cut at the west corner and on the east side, so that the court stays open
    south = OUTER[:17] + COURT[7::-1]
    north = OUTER[16:] + [OUTER[0], COURT[0], COURT[8], COURT[7]]
    p = [h.part(s.ring(south), 0, 6.0), h.part(s.ring(north), 0, 6.0)]
    mark = ['...........',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########']
    return {'o': [s.ring(OUTER)], 'p': p, 'v': 45, 'g': mark}
