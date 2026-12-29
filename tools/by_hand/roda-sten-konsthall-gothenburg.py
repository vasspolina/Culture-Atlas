"""Röda Sten Konsthall, Gothenburg: a brick boiler house of 1940 under the south end of the Älvsborg Bridge.

One tall flat-roofed brick block on the quay, a rendered black tower against its west end, a stair tower that rises
through the roof on the landward side, and a black box hung on the river front that now carries the name.

Plan: OpenStreetMap's outline of the block (37.1 x 19.4 m) and of the stair tower, which agrees with the satellite
picture to about 1.5 m. OpenStreetMap makes the black tower too small; its size here (6.2 x 4.4 m) is measured in
photographs. No open height survey was found. Heights are measured in two photographs of the landward side whose
cameras were solved from the plan (block 15.5 and 16.0 m, taken as 15.7; black tower 12.9; stair tower 17.7), and the
box in a third, of the river front (3.3 to 7.4 m above the quay): good to about half a metre. The outdoor cafe
terrace, the open iron stair and the containers are left out.

`along` runs east-north-east with the river front, from its west corner; `out` runs from that front towards the land.
"""


def draw(h):
    b = 63.2
    lat, lon = h.site(90, 57.689166666, 11.901647222).at(-22.0, -1.1)[::-1]
    s = h.site(b, lat, lon)
    part, box = h.part, s.box
    p = [part(box(0, 37.1, 0, 19.4), 0, 15.7),
         part(box(-6.2, 0, 7.7, 12.1), 0, 12.9),        # the black tower
         part(box(24.3, 27.4, 17.3, 20.5), 0, 17.7),    # the stair tower
         part(box(7.2, 17.9, -2.5, 0), 3.3, 7.4)]       # the box with the name
    outer = s.ring([(0, 0), (37.1, 0), (37.1, 19.4), (27.4, 19.4), (27.4, 20.5), (24.3, 20.5), (24.3, 19.4), (0, 19.4),
                    (0, 12.1), (-6.2, 12.1), (-6.2, 7.7), (0, 7.7)])
    # Its mark: the river front with tall windows, the black box, and the lower tower at the right.
    mark = ['########...',
            '########...',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########',
            '#.....#####',
            '#.....#####',
            '###########',
            '###########']
    # From the quay to the north-west, looking south-east at the river front and the black tower.
    return {'o': [outer], 'p': p, 'v': 115, 'g': mark}
