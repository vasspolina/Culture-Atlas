"""Museum of Fine Arts, Boston, 465 Huntington Avenue (Guy Lowell, 1909; Evans Wing on the Fenway, 1915; West Wing,
I. M. Pei, 1981, now the Linde Family Wing; Art of the Americas Wing and Shapiro Family Courtyard, Foster + Partners,
2010).

OpenStreetMap outlines the whole museum well (relation 63938, with the open Calderwood Courtyard as a hole) but gives it
no parts and no heights, so it stood as one slab. Here the outline is kept and the volumes are laid on it from the
aerial view (Esri World Imagery) and photographs on Wikimedia Commons: the Huntington Avenue front from the south and
southeast (2018), the Fenway side with the Foster wing (2010), and an aerial postcard of about 1915. Published: the
Huntington facade is 500 ft (150 m) long (it measures 151 m on the outline, pavilion to pavilion); the Foster wing has
four levels with galleries of about 15, 16 and 22 ft. Estimated from the photographs (the entrance pavilion is 19 m
wide): the granite ranges stand about 17 m to the cornice, the entrance pavilion 22 m with its pediment to 26 m, the
rotunda block behind it 22 m under a low pyramid to 28 m; the Foster wing and its glass courtyard about 21 m; the Pei
wing about 16 m. `along` runs east-north-east (bearing 62.5) along Huntington Avenue, from the West Wing to the Foster
wing; `out` runs south-south-east, towards the avenue. The pin is the origin; the front of the entrance pavilion is at
out = 43, the Fenway front at out = -78.5.
"""


def draw(h):
    s = h.site(62.5)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # Lowell's building, 1909 and 1915: granite ranges round the two inner courts.
    box(-68.5, 25.5, -78.5, -53, 17.0)             # the Evans Wing, its long front on the Fenway
    box(-69, -56, -53, 36, 17.0)                    # west range, beside the Calderwood Courtyard
    box(14, 30, -16, 36, 17.0)                      # east range
    box(-56, 14, 25, 36, 17.0)                      # the Huntington Avenue range between the pavilions
    box(-69, 30, -8, 3, 17.0)                       # the cross range between the north and south courts
    box(-31, -12, -53, -17, 17.0)                   # the gallery spine north of the rotunda
    # The two end pavilions of the Huntington front, under low hipped skylit roofs.
    box(-96, -56, 36, 65.5, 18.5, roof=2.5, shape='hipped')
    box(-67.4, -56.4, 36, 68.4, 17.0)
    box(14, 55.3, 36.5, 64, 18.5, roof=2.5, shape='hipped')
    box(14.2, 25.4, 34.7, 67.3, 17.0)
    # Covered courts south of the cross range: a skylit hall to the west, a low roofed court to the east.
    box(-56, -31, 3, 25, 16.0, roof=3.0, shape='hipped')
    box(-12, 14, 3, 25, 11.0)
    # The central axis: the stair hall, the rotunda under its low pyramid, and the entrance pavilion with its pediment.
    box(-31, -12, 3, 25, 20.0, roof=3.0, shape='gabled')
    box(-33, -10, -17, 3, 28.0, roof=6.0, shape='pyramidal')
    box(-29.5, -11.5, 24, 43.2, 26.0, roof=4.0, shape='gabled')
    box(-30.2, -10.8, 36, 38.7, 4.0)                # the landing at the top of the steps
    # West Wing (Pei, 1981): galleries round a long skylit galleria; the lower block to the south.
    box(-111, -70, -64.2, 5.8, 16.0)
    box(-100, -94, -63, 5, 19.0, base=16.0, roof=3.0, shape='round')
    box(-111.5, -97, -10, 6, 12.0)
    box(-97.3, -69, 5.8, 36, 13.0)
    # Art of the Americas Wing (Foster, 2010): the glass courtyard in the old east court, the stone gallery block
    # beyond it with its glazed pavilion to the east, the corner block on the Fenway and the low link to it.
    box(-12, 22, -55, -17, 20.0)
    box(22, 66.6, -55, -14, 21.0)
    box(66.4, 75.2, -48.7, -14.1, 19.0)
    box(54.3, 75.5, -76.8, -53.9, 21.0)
    box(25.5, 54.3, -64.5, -55, 8.0)
    box(30, 55, -14, 13.2, 12.0)                    # plant yard behind the east range
    box(55, 75, -14, 13.3, 21.0)
    # The ground the museum covers, as OpenStreetMap outlines it, in (along, out) metres; the Calderwood Courtyard open.
    outer = [(-96.3, 65.1), (-96.1, 43.9), (-96.0, 12.6), (-97.4, 12.7), (-97.3, 5.8), (-111.9, 5.8), (-111.9, -0.5),
             (-110.7, -10.3), (-111.0, -64.1), (-68.4, -64.4), (-68.5, -78.5), (25.5, -77.9), (25.4, -64.6),
             (54.3, -64.4), (54.3, -76.8), (75.5, -76.7), (75.4, -53.9), (66.8, -54.0), (66.7, -48.7), (75.4, -48.6),
             (75.1, -14.1), (66.5, -14.2), (66.4, -8.7), (75.1, -8.6), (74.9, 13.3), (29.8, 13.1), (29.6, 36.4),
             (55.4, 36.5), (55.2, 64.0), (25.5, 63.7), (25.3, 67.4), (14.3, 67.3), (13.8, 34.7), (-11.3, 35.2),
             (-11.5, 38.5), (-15.1, 38.5), (-15.1, 43.2), (-26.3, 43.2), (-26.7, 38.7), (-30.2, 38.7), (-30.1, 36.2),
             (-56.1, 36.1), (-56.4, 68.4), (-67.0, 68.4), (-67.4, 65.5)]
    court = [(-68.4, -7.6), (-57.0, -7.8), (-57.0, -6.1), (-31.2, -6.4), (-31.2, -12.3), (-29.5, -12.3), (-30.0, -47.3),
             (-32.0, -47.3), (-32.0, -52.4), (-56.5, -52.1), (-56.5, -50.0), (-68.9, -49.8)]
    # Its mark: the entrance pavilion with its pediment and columns, between the long granite ranges.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from Huntington Avenue: the front faces south-south-east, so the camera looks north-north-west.
    return {'o': [s.ring(outer), s.ring(court)], 'p': p, 'v': 332, 'g': mark}
