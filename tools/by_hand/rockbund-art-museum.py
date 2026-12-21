"""Rockbund Art Museum, 20 Huqiu Road: the former North China Branch of the Royal Asiatic Society building (Palmer and
Turner, built 1932 to 1933; restored and opened as a museum by David Chipperfield Architects, 2007 to 2010).

From the photograph on Huqiu Road (Wikimedia Commons, "RAM_building.jpg", taken from the south-west), the building's
Wikipedia article, and OpenStreetMap's footprint (way 446934758, "亚洲文会大楼", 20 虎丘路, 6 levels): a narrow, deep
brick block, its short front of 12.6 m on Huqiu Road facing west and its long flank of 33 m running east along a lane.
The front is stepped: a stone ground storey with three arched doors, a stone balcony above them, a tall central bay
with the arched window, crowned by a gable carrying the society's initials, a lower pier at its north side, and a
stair and lift block that stands up behind the front at its south corner. The footprint and storey count are mapped;
the heights are estimated from the photograph (the main cornice about 25 m, the crest about 28 m, the north pier
about 22.5 m, the stair block about 29.5 m). The small glazed room at the east end of the roof stands for Chipperfield's
rooftop terrace, which the article names but no photograph seen shows; its size is a guess.
`along` runs east along the flank from the north-west corner on Huqiu Road; `out` runs south across the building.
"""


def draw(h):
    s = h.site(84.2, 31.2432308, 121.4829615)
    part = h.part
    W, L = 12.6, 33.0
    p = []
    # The body behind the front, to the main cornice.
    p.append(part(s.box(3.0, L, 0, W), 0, 25.0))
    # The front on Huqiu Road: the lower north pier, the tall central bay, the south part to the cornice.
    p.append(part(s.box(0, 3.0, 0, 2.8), 0, 22.5))
    p.append(part(s.box(0, 3.0, 2.8, 9.8), 0, 26.0))
    p.append(part(s.box(0, 3.0, 9.8, W), 0, 25.0))
    # The crest over the central bay, with the society's initials.
    p.append(part(s.box(0, 2.0, 4.6, 8.6), 26.0, 28.0))
    # The stone balcony over the three arched doors.
    p.append(part(s.box(-1.2, 0, 3.2, 9.4), 5.0, 7.0))
    # The stair and lift block standing up behind the front at the south corner.
    p.append(part(s.box(3.0, 10.0, 8.4, W), 25.0, 29.5))
    # The rooftop room at the east end, by the terrace.
    p.append(part(s.box(24.0, 31.0, 2.5, 10.0), 25.0, 28.0))
    o = s.box(0, L, 0, W)
    # Its mark: the tall narrow front, the crest on top, the arched window running up the middle, the arched doors.
    mark = ['....##...',
            '...####..',
            '.#######.',
            '.###.####',
            '####.####',
            '####.####',
            '####.####',
            '#########',
            '#.#.#.#.#',
            '#.#.#.#.#']
    # Seen from Huqiu Road, as in the photograph: the camera looks east at the front.
    return {'o': [o], 'p': p, 'v': 84, 'g': mark}
