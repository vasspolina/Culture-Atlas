"""Tokyo Metropolitan Art Museum, Ueno Park, Tokyo: Maekawa Kunio's building of 1975 (renovated 2010 to 2012), brick-tiled
blocks round a brick-paved esplanade, with more than half of its 31,000 m2 below ground.

Sources: the museum's own page on the building (tobikan.jp, "architecture"): the floor area, about 60 % underground,
the main floor with the entrance hall at the first basement, the blocks set round a plaza, and the 15 m height limit of
the scenic district; OpenStreetMap's two outlines (way 152936886, the central block, and way 152936887, the special
exhibition block, traced from Bing in 2007); Esri satellite imagery of the roofs; and the Commons photographs "Tokyo
Metropolitan Art Museum front.jpg" and "Tokyo Metropolitan Art Museum 02 (15133033203).jpg" (from the main gate up the
esplanade, the steel sphere in front of the low glazed wing), "Tokyo metropolitan art museum01 1920.jpg" (the gallery
blocks' east ends with their glazed bays), and the inner court picture. Published: the 15 m limit, the underground
share. Estimated: every height (the gallery blocks and the special exhibition block at 14 to 15 m, the glazed restaurant
wing of two floors at 9 m, from the photographs) and every position, read from the satellite view, which sits about
4 m west of OpenStreetMap's outlines. The four public gallery blocks, alike as the brief required, step back along the
esplanade; each carries a skylight band and plant boxes on its roof. The sunken inner court north of the special
exhibition block and the esplanade are open ground and not drawn.

`along` runs east-southeast (118.7 degrees), with the long north wing and the gallery blocks' long sides, from the pin
(0, at the west edge of the inner court); `out` runs south-southwest, from the north wing (-50) down the esplanade to
the main gate (+50 and beyond).
"""


def draw(h):
    s = h.site(118.7)
    part = h.part
    p, rings = [], []
    # The four public gallery blocks, each 20.8 m deep, stepping east as they go south; their west ends step every half
    # block, their east ends (on the esplanade) every block.
    left = [-77.6, -74.5, -71.4, -68.3, -65.2, -62.1, -59.0, -59.0]
    outline = []
    for i in range(4):
        o0 = -31.5 + 20.8 * i
        a1 = -22.9 + 6.4 * i
        for j in range(2):
            l = left[2 * i + j]
            p.append(part(s.box(l, a1, o0 + 10.4 * j, o0 + 10.4 * (j + 1)), 0, 14.0))
        d = 6.2 * i
        p.append(part(s.box(-69.3 + d, -37.9 + d, o0 + 5.8, o0 + 12.2), 14.0, 15.2, 1.2, 'gabled'))
        p.append(part(s.box(-33.6 + d, -28.6 + d, o0 + 3.6, o0 + 13.6), 14.0, 16.5))
        p.append(part(s.box(-69.3 + d, -55.7 + d, o0 + 15.8, o0 + 20.6), 14.0, 16.0))
    # Outline of the gallery blocks: east side stepping down the esplanade, west side stepping by half blocks.
    east = []
    for i in range(4):
        o0 = -31.5 + 20.8 * i
        east += [(-22.9 + 6.4 * i, o0), (-22.9 + 6.4 * i, o0 + 20.8)]
    west = []
    for k in range(8):
        o0 = -31.5 + 10.4 * k
        west += [(left[k], o0), (left[k], o0 + 10.4)]
    rings.append(s.ring(east + list(reversed(west))))
    # The north side: a service block at the west end, the plant yard behind its screen, a block east of it.
    p.append(part(s.box(-82.9, -74.3, -52.9, -33.6), 0, 10.0))
    p.append(part(s.box(-74.3, -45.7, -49.3, -34.3), 0, 6.0))
    p.append(part(s.box(-45.7, -37.9, -50.0, -31.4), 0, 10.0))
    # The long two-storey glazed wing (restaurant and entrance) closing the esplanade, its lower front with the
    # entrance canopy, then the brick tower with its roof terrace and the east block.
    p.append(part(s.box(-37.9, 16.4, -46.0, -34.5), 0, 9.0))
    p.append(part(s.box(-30.0, 16.4, -34.5, -30.0), 0, 4.5))
    p.append(part(s.box(-6.0, 2.0, -30.0, -26.0), 0, 4.5))
    p.append(part(s.box(16.4, 26.0, -50.0, -34.0), 0, 15.0))
    p.append(part(s.box(26.0, 49.3, -50.0, -27.9), 0, 13.0))
    rings.append(s.ring([(-82.9, -52.9), (-74.3, -52.9), (-74.3, -49.3), (-45.7, -49.3), (-45.7, -50.0), (49.3, -50.0),
                         (49.3, -27.9), (26.0, -27.9), (26.0, -34.0), (16.4, -34.0), (16.4, -30.0), (2.0, -30.0),
                         (2.0, -26.0), (-6.0, -26.0), (-6.0, -30.0), (-37.9, -30.0), (-37.9, -31.4), (-45.7, -31.4),
                         (-45.7, -34.3), (-74.3, -34.3), (-74.3, -33.6), (-82.9, -33.6)]))
    # The special exhibition block across the esplanade: plain brick to 15 m, lower ledges on its west, north and south.
    p.append(part(s.box(21.4, 47.1, 0, 31.4), 0, 15.0))
    p.append(part(s.box(16.4, 21.4, 0, 38.6), 0, 12.0))
    p.append(part(s.box(21.4, 39.0, 31.4, 38.6), 0, 12.0))
    p.append(part(s.box(16.4, 32.1, -6.4, 0), 0, 12.0))
    rings.append(s.ring([(16.4, -6.4), (32.1, -6.4), (32.1, 0), (47.1, 0), (47.1, 31.4), (39.0, 31.4), (39.0, 38.6),
                         (16.4, 38.6)]))
    # From the main gate up the esplanade: brick blocks either side, the low glazed wing across, the steel sphere.
    mark = ['##.......##',
            '##.......##',
            '##.......##',
            '###########',
            '##.#.#.#.##',
            '##...###.##',
            '##..#####.#',
            '##..#####.#',
            '##...###.##']
    # The camera stands at the main gate and looks north-northeast up the esplanade.
    return {'o': rings, 'p': p, 'v': 29, 'g': mark}
