"""National Art Museum of China, Beijing (Dai Nianci, 1958 to 1962; opened 1963; renovated 2003).

One of the Ten Great Buildings of 1959: a long two-storey gallery block on Wusi Street, a third storey with tiled
eaves across its middle, and over the centre a pavilion tower of stacked yellow-glazed eaves (Dai took the
compressed eaves from Cave 96 at Mogao), the whole ringed by low corridors that join four corner pavilions.
OpenStreetMap maps it as one flat outline (way 131710744, named 中国美术馆), which matches the Esri aerial well and
is kept here as the ground floor, at an estimated 6 m. Sources: the outline; the Esri World Imagery aerial (corner
pavilions with glazed tops, the planted roof of the front colonnade, the hipped tower roof, the semicircular hall at
the back); photographs of the south front on Wikimedia Commons (head-on from Wusi Street, 2021 and 2024; a 1965
view; a close view of the tower) and from the Meishuguan crossroads to the south-west.
Published: architect, dates, five to six storeys. No height is published: every height here is estimated from the
photographs against the portico, whose width (about 19.5 m) is read off the aerial: colonnade 7 m, portico ridge
10.5 m, the two-storey block 16 m, the third storey's eaves 23 m, top roof ridge 38.5 m, finial about 41 m. Plan
sizes of the block, colonnade and tower are read off the aerial and the photographs.
`along` runs east along Wusi Street from the building's axis (about 4.5 m east of the pin); `out` runs south, to the
forecourt and the street. The front colonnade stands between out = 11 and 23, the portico to out = 27.
"""


def draw(h):
    s = h.site(90, 39.923835, 116.402764)
    part = h.part
    outline = [[list(p) for p in OUTLINE]]
    p = [[outline, 0, 6.0, 0, '', None, 0]]
    # The four corner pavilions: galleries under glazed tops, edged with tiled slopes.
    for a0, a1, o0, o1 in ((-69.5, -35.5, 22, 43), (36.5, 69.5, 21, 41), (36.5, 66.5, -43, -23), (-70.5, -39.5, -41, -26)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 11.0, 3.0, 'mansard'))
    # The front colonnade, one storey with a planted roof, and the entrance portico under its hipped roof.
    p.append(part(s.box(-33, 33, 11, 23), 0, 7.0))
    p.append(part(s.box(-9.75, 9.75, 11, 27), 0, 10.5, 3.0, 'hipped'))
    # The long two-storey block, its ends left as terraces, and the third storey across the middle.
    p.append(part(s.box(-53, 53, -11, 11), 0, 16.0))
    p.append(part(s.box(-47, 47, -8, 8), 16.0, 23.0, 3.5, 'mansard'))
    # The tower: two storeys girt by three eaves, the top storey, its hipped roof and the finial.
    p.append(part(s.box(-12, 12, -9, 9), 16.0, 26.0))
    p.append(part(s.box(-15, 15, -12, 12), 21.8, 22.8))
    p.append(part(s.box(-14.5, 14.5, -11.5, 11.5), 25.3, 26.3))
    p.append(part(s.box(-11, 11, -8, 8), 26.0, 29.0))
    p.append(part(s.box(-13.5, 13.5, -10.5, 10.5), 28.2, 29.2))
    p.append(part(s.box(-8, 8, -6, 6), 29.0, 33.0))
    p.append(part(s.box(-11, 11, -8.5, 8.5), 33.0, 33.8))
    p.append(part(s.box(-10, 10, -7.5, 7.5), 33.8, 38.5, 4.7, 'hipped'))
    p.append(part(s.circle(0, 0, 0.8, 12), 38.0, 41.0, 3.0, 'cone'))
    # Its mark: the tower of stacked eaves over the long front and the portico.
    mark = ['.....#.....',
            '...#####...',
            '....#.#....',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Wusi Street, looking north at the south front.
    return {'o': outline, 'p': p, 'v': 0, 'g': mark}


# OpenStreetMap way 131710744 (中国美术馆), [lon, lat].
OUTLINE = [[116.4019395, 39.9241992], [116.4019414, 39.9240256], [116.4020344, 39.9240262], [116.4020385, 39.9236377],
           [116.4019461, 39.9236372], [116.4019481, 39.9234465], [116.4023521, 39.9234491], [116.4023504, 39.9236064],
           [116.4031926, 39.9236117], [116.4031941, 39.9234683], [116.4035788, 39.9234707], [116.4035769, 39.9236439],
           [116.4033872, 39.9236427], [116.4033829, 39.9240471], [116.4035418, 39.9240481], [116.4035399, 39.9242192],
           [116.4031926, 39.924217], [116.403194, 39.9240897], [116.4029788, 39.9240883], [116.4029526, 39.9241637],
           [116.402872, 39.9242239], [116.4027543, 39.9242406], [116.4026519, 39.9242206], [116.4025778, 39.9241587],
           [116.4025451, 39.9240856], [116.402304, 39.9240841], [116.4023027, 39.9242015], [116.4019395, 39.9241992]]
