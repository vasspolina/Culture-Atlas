"""Centro de Artes Visuales, Venustiano Carranza 111, Aguascalientes: a one-storey town house round a planted court,
made an art school in 1977.

The number is not on the map; the house is the one OpenStreetMap calls "Galeria Artica". Photographs of the front with the
centre's plaque and its number 111 show, over its western end, a yellow house with a dome on its roof, and Esri's aerial
picture shows one such dome on this side of the street, on the house next door to the west. The front also fits: two
windows and then blank wall west of the door, 14.8 m of it in all. Wikipedia's coordinates fall inside the house.
The plan is OpenStreetMap's and the aerial's. The front, 6.1 m to the top of the cornice, is scaled from the door and
windows; the ranges round the court (5.7 m) from a photograph taken in it. The rear wing (5 m) is seen only from above.
`along` runs east with the street (bearing 84.5), `out` runs south to the street, both from 21.880895 N, 102.298777 W.
"""


def draw(h):
    s = h.site(84.5, 21.880895, -102.298777)
    p = []

    def b(a0, a1, o0, o1, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top))

    b(-19.6, 5.5, 37.6, 49.1, 6.1)            # the range on the street
    b(-19.9, -10.2, 25.9, 37.6, 5.7)          # west and east of the court
    b(-1.6, 4.9, 25.9, 37.6, 5.7)
    b(-20.0, 4.0, 14.5, 25.9, 5.7)            # behind it
    b(-17.0, -9.6, -1.2, 14.5, 5.0)           # the rear wing
    outline = [(-19.6, 49.1), (-20.0, 14.5), (-17.0, 14.5), (-17.0, -1.2), (-9.6, -1.2), (-9.6, 14.5), (4.0, 14.5), (5.5, 49.1)]
    mark = ['.....#.....',
            '....###....',
            '####...####',
            '...#####...',
            '.#.#...#.#.',
            '####...####',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '...#...#...',
            '####...####']
    # Seen from the street: the camera looks north.
    return {'o': [s.ring(outline), s.box(-10.2, -1.6, 25.9, 37.6)], 'p': p, 'v': 354.5, 'g': mark}
