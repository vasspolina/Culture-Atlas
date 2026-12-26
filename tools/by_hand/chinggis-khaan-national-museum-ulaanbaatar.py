"""Chinggis Khaan National Museum, J. Sambuu Street, Ulaanbaatar (built from 2019, opened October 2022), nine storeys, on the
site of the old Natural History Museum.

Position and plan: OpenStreetMap way 906834907, height 40 m there. The satellite view (Esri World Imagery) leans about 12 m
to the west at roof level; corrected for that, its roofs match the mapped outline and give the split into a south block
with a sunken round dome and a north block. Photographs seen (Wikimedia Commons): "Chinggis Khaan National Museum front
2023.jpg" and "... in 2025.jpg" (the south front and the east side), "Chinggis Khaan Museum from Khuulichdiin Talbai,
2023.jpg" (the dome over the front), "... back 2023.jpg" (from the back).

Measured on the map: the plan and the dome's 29 m width. Mapped: 40 m, taken as the parapet. Estimated from the photographs: the heavy band round
the top of the south block from 26 m up, the piers under it, the dome's top at
54 m (from the view over the front, about 95 m away, and from how far its top leans in the satellite view) and the gilded
falcon on it.

`along` runs east (bearing 85) along the south front; `out` runs south, to J. Sambuu Street.
"""


def draw(h):
    s = h.site(85, 47.9227373, 106.9149443)
    part = h.part
    p = []
    # The south block: the band that overhangs on all sides, and the body set back beneath it.
    band = [(-31.5, 4.9), (-9, -8.4), (15, -8.4), (15, 40.3), (-31.4, 40.4)]
    p.append(part(s.ring(band), 26.0, 39.0))
    p.append(part(s.ring([(-29, 7), (-9, -5), (12.5, -5), (12.5, 33), (-29, 33)]), 0, 26.0))
    # The parapet round the sunken roof.
    for r in ([(-31.5, 4.9), (-30.3, 5.6), (-30.3, 40.4), (-31.4, 40.4)], [(-30.3, 39.2), (15, 39.2), (15, 40.4), (-30.3, 40.4)],
              [(13.8, 11.3), (15, 11.3), (15, 39.2), (13.8, 39.2)]):
        p.append(part(s.ring(r), 39.0, 40.0))
    # The front: a broad pier at the west end, two free piers by the door, and the wall that runs out to the glazed corner.
    p.append(part(s.box(-31, -22.5, 32, 39.6), 0, 26.0))
    p.append(part(s.box(-19, -14, 35, 39.6), 0, 26.0))
    p.append(part(s.box(-8.5, -4, 35, 39.6), 0, 26.0))
    p.append(part(s.ring([(-3, 33), (12.8, 24), (12.8, 38.5), (10.8, 39.4)]), 0, 26.0))
    # The slit of glass at the corner, leaning wall beside it on the east side.
    p.append(part(s.ring([(12.5, 14), (14.2, 14), (14.2, 34), (12.5, 36)]), 0, 26.0))
    # The north block, whose back runs aslant.
    p.append(part(s.ring([(-9.9, -32.2), (20.2, -15.7), (20.3, 11.3), (-9, 11.3)]), 0, 40.0))
    p.append(part(s.box(-3, 8, -10, 2), 40.0, 41.2))
    # The dome and the falcon.
    p.append(part(s.circle(-8, 19.5, 14.5, 40), 39.0, 54.0, 15.0, 'dome'))
    p.append(part(s.circle(-8, 19.5, 1.6, 12), 53.8, 54.8))
    p.append(part(s.box(-8.5, -7.5, 19.1, 19.9), 54.8, 57.5))
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.###.',
            '##.#.#.##.#',
            '##.#.#.##.#',
            '##.#.#.#.##',
            '##.#.#.#.##']
    o = [s.ring([(-9.9, -32.2), (-9, -8.4), (-31.5, 4.9), (-31.4, 40.4), (15, 40.3), (15, 11.3), (20.3, 11.3), (20.2, -15.7)])]
    # Seen from the crossing at the south-east, looking north-north-west at the front and the glazed corner.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
