"""Griffin Museum of Science and Industry, Jackson Park, Chicago (Charles B. Atwood for D. H. Burnham & Co., 1893, as the
Palace of Fine Arts of the World's Columbian Exposition; recast in limestone 1929 to 1940; Henry Crown Space Center 1986).

Sources: Esri World Imagery straight down (the plan, the dome's width, the shadows), an oblique aerial view from the
northwest (Wikimedia Commons, "8-25-20 pm (19).jpg"), the view across the Columbia Basin to the south portico (Commons,
"Museum of Science and Industry (Chicago).jpg"), the building's Wikipedia article, and an 1893 guide (The Dream City).
Published: the main building 500 by 320 ft (152 by 98 m), the dome 125 ft (38 m) high, the Space Center on the
southeast side. The plan is a Greek cross: an east-west and a north-south hall, each about 31 m wide under a green
gabled roof, ending in pedimented porticos, crossing under the dome; four lower flat-roofed corner blocks behind the
colonnades fill the rectangle. Two small cross-shaped pavilions with little domes stand north of it either side of the
forecourt, joined by colonnades with square corner pavilions; the Space Center's block and Omnimax dome stand to the
east. Every plan position is measured from the imagery, which OpenStreetMap's single outline (way 24826230, no
heights) matches; it is kept as the outline. Estimated, from the photographs and the ratio of the shadows: corner
blocks 15 m, hall walls 20 m and ridges 26.5 m, the drum 27 to 32.5 m, the pavilions 11 to 21 m, the Space Center
block 13 m and its dome 25 m. `along` runs east (bearing 89.3), `out` runs south; the helper `box` below takes metres
east and north of the pin, which stands on the crossing beside the dome.
"""


def draw(h):
    s = h.site(89.3)
    part = h.part

    def box(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)

    def circle(e, n, r):
        return s.circle(e, -n, r)

    p = []
    # The four corner blocks behind the colonnades.
    for e0, e1, n0, n1 in ((-87, -25.4, 7.3, 42.5), (5.8, 66, 7.3, 44), (-87, -25.4, -56, -23.8), (5.8, 66, -53.5, -23.8)):
        p.append(part(box(e0, e1, n0, n1), 0, 15.0))
    # The two halls, porticos and pediments included: east-west, then north-south.
    p.append(part(box(-96.9, 76.1, -23.8, 7.3), 0, 26.5, 6.5, 'gabled'))
    p.append(part(box(-25.4, 5.8, -65, 52), 0, 26.5, 6.5, 'gabled'))
    # The crossing, the drum with its ring of columns, the low saucer dome and the sculpture on top, to 38 m and over.
    ce, cn = -9.8, -8.5
    p.append(part(box(-25.4, 5.8, -23.8, 7.3), 20.0, 27.0))
    p.append(part(circle(ce, cn, 14.3), 27.0, 31.5))
    p.append(part(circle(ce, cn, 13.3), 31.5, 32.5))
    p.append(part(circle(ce, cn, 12.5), 32.5, 38.0, 5.5, 'dome'))
    p.append(part(circle(ce, cn, 1.8), 38.0, 40.5))
    # The four small glazed domes on the corner blocks, at the inner corners of the cross.
    for e, n in ((-30.5, 11.8), (10.7, 12.9), (-29.4, -29.4), (10.7, -28.3)):
        p.append(part(circle(e, n, 4.0), 15.0, 19.5, 3.5, 'dome'))
    # The two pavilions north of the main building: corner block, cross of gabled halls, small dome.
    for blk, ns, ew, dc in (((-182.3, -114.3, 49.3, 92.1), (-156.3, -140.0, 46.4, 95.4), (-171.9, -123.7, 64.9, 78.7), (-147.9, 70.5)),
                            ((90.9, 158.5, 54.6, 96.2), (117.6, 134.4, 50.8, 99.0), (101.2, 148.7, 67.7, 82.6), (126.5, 74.5))):
        p.append(part(box(*blk), 0, 11.0))
        p.append(part(box(*ns), 0, 16.5, 3.0, 'gabled'))
        p.append(part(box(*ew), 0, 16.5, 3.0, 'gabled'))
        p.append(part(circle(dc[0], dc[1], 7.6), 13.5, 17.0))
        p.append(part(circle(dc[0], dc[1], 7.0), 17.0, 21.0, 4.0, 'dome'))
    # The colonnades that join them to the main building, and the square pavilions with pyramid roofs where they meet.
    p.append(part(box(-114.3, -87, 29, 42), 0, 10.0))
    p.append(part(box(66, 92, 31, 42.5), 0, 10.0))
    p.append(part(box(-125.2, -113.2, 26.9, 38.9), 0, 13.0, 4.0, 'pyramidal'))
    p.append(part(box(91.5, 103.5, 28.4, 40.4), 0, 13.0, 4.0, 'pyramidal'))
    # The Henry Crown Space Center: a low corridor, its block, and the Omnimax dome with its green cap.
    p.append(part(box(96.6, 109.6, -20.4, 27), 0, 7.0))
    p.append(part(box(108.5, 160.5, -52, -3.8), 0, 13.0))
    p.append(part(circle(140.6, -29.4, 13.7), 13.0, 16.0))
    p.append(part(circle(140.6, -29.4, 13.0), 16.0, 24.0, 8.0, 'dome'))
    p.append(part(circle(140.6, -29.4, 6.5), 22.5, 25.0))
    # The ground it covers: OpenStreetMap's outline (way 24826230), thinned to corners.
    o = [
            [-87.582013, 41.79088], [-87.581683, 41.790884], [-87.581664, 41.790853], [-87.58164, 41.790843],
            [-87.581636, 41.790417], [-87.58148, 41.790416], [-87.581476, 41.790128], [-87.580865, 41.790133],
            [-87.580871, 41.790565], [-87.581482, 41.79056], [-87.58148, 41.790443], [-87.581602, 41.790442],
            [-87.581606, 41.790844], [-87.581576, 41.790868], [-87.581576, 41.790883], [-87.581555, 41.790883],
            [-87.581556, 41.790895], [-87.581525, 41.790903], [-87.581505, 41.790935], [-87.581513, 41.790956],
            [-87.581533, 41.790971], [-87.581562, 41.790975], [-87.581565, 41.791095], [-87.581387, 41.791097],
            [-87.581386, 41.791067], [-87.5812, 41.791068], [-87.581184, 41.791069], [-87.581184, 41.791102],
            [-87.580876, 41.791101], [-87.580879, 41.791247], [-87.580838, 41.791247], [-87.580842, 41.791336],
            [-87.580884, 41.791335], [-87.580887, 41.791479], [-87.58119, 41.791474], [-87.58119, 41.791505],
            [-87.581376, 41.791504], [-87.581396, 41.791503], [-87.581396, 41.791472], [-87.5817, 41.791472],
            [-87.581697, 41.791324], [-87.581738, 41.791325], [-87.581738, 41.791237], [-87.581696, 41.791237],
            [-87.581693, 41.790982], [-87.582014, 41.790978], [-87.582013, 41.791001], [-87.582642, 41.790993],
            [-87.582641, 41.791049], [-87.582745, 41.791049], [-87.582745, 41.791083], [-87.582787, 41.791084],
            [-87.583133, 41.791079], [-87.583132, 41.791042], [-87.583236, 41.791042], [-87.583235, 41.790987],
            [-87.583858, 41.790982], [-87.583859, 41.790963], [-87.584176, 41.790957], [-87.584179, 41.79121],
            [-87.584141, 41.79121], [-87.584142, 41.791295], [-87.58418, 41.791295], [-87.584181, 41.79144],
            [-87.584493, 41.791435], [-87.584492, 41.791465], [-87.584507, 41.791465], [-87.584693, 41.791462],
            [-87.584693, 41.791436], [-87.585, 41.791431], [-87.584997, 41.791284], [-87.585037, 41.791283],
            [-87.585035, 41.791198], [-87.584999, 41.791198], [-87.584998, 41.791051], [-87.584687, 41.791056],
            [-87.584686, 41.791031], [-87.584486, 41.791032], [-87.584486, 41.791059], [-87.584315, 41.791061],
            [-87.584314, 41.79094], [-87.584337, 41.790937], [-87.584358, 41.790926], [-87.584366, 41.790903],
            [-87.584342, 41.790871], [-87.584315, 41.790864], [-87.584315, 41.790851], [-87.584292, 41.790852],
            [-87.584288, 41.790829], [-87.584243, 41.790813], [-87.584209, 41.790822], [-87.584193, 41.790838],
            [-87.584189, 41.790856], [-87.583854, 41.790861], [-87.583847, 41.790685], [-87.583972, 41.790685],
            [-87.583967, 41.790394], [-87.583839, 41.790395], [-87.583836, 41.790095], [-87.583215, 41.790107],
            [-87.583215, 41.790053], [-87.583107, 41.790054], [-87.583107, 41.790016], [-87.582915, 41.790018],
            [-87.58271, 41.790022], [-87.582711, 41.790056], [-87.582615, 41.790058], [-87.582617, 41.790116],
            [-87.581997, 41.790121], [-87.582, 41.790417], [-87.58188, 41.790419], [-87.581884, 41.790706],
            [-87.582012, 41.790705]
    ]
    # Its mark: the dome over the pedimented portico and the long colonnade, as seen across the lagoon.
    mark = ['....###....',
            '...#####...',
            '..#.#.#.#..',
            '..#######..',
            '.....#.....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across the Columbia Basin to the south-southeast: the camera looks north-northwest at the south portico.
    return {'o': [o + [o[0]]], 'p': p, 'v': 340, 'g': mark}
