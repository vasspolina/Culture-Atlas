"""TANK Shanghai, 2380 Longteng Avenue, Xuhui, Shanghai (OPEN Architecture, Li Hu and Huang Wenjing, 2013-2019; opened
March 2019): five aviation fuel tanks of the old Longhua airport, joined by a planted "super-surface" over half-sunken halls.

Sources: OPEN's press text (tanks 1 and 2, by the road, stand wholly on the super-surface; tanks 3, 4 and 5 are half
under it, round a sunken plaza behind a glass hall; tank 2 a restaurant with a hollowed courtyard and a roof terrace;
tank 3 kept whole under its dome with one skylight; tank 4 with a three-storey cube inside; tank 5 crossed by a long box
that ends in two stages; a "project space" with sawtooth skylights by the river; 10,845 m2 built, 47,448 m2 site),
Architectural Record and Dezeen, four Wikimedia Commons photographs ("Appearance of Tank Shanghai,Jul 2020.jpg": the glass
entrance hall under its green roof slab, a box on the roof, a domed tank behind; "Tank Shanghai,Jul 2020.jpg" and
"Tank Shanghai 20210209 02.jpg": tank 2 with its railing and stair drum, domed tanks 1 and 3 either side; "Tank Shanghai
20210209 01.jpg": the project space's colonnade and folded roof; "Floor Plan of Tank Shanghai.jpg": the site sign that
numbers the tanks), OpenStreetMap (ways 725029867-725029871, 745536118, 745536121, 863990763) and Esri World Imagery.

Plan: the five tank circles are OpenStreetMap's (23.2 m across for tanks 1-3, 29.2 m for 4 and 5); the aerial image
agrees once its lean is allowed for (roofs drawn some 0.5 m west per metre of height, calibrated on the 17 m boxes of
the West Bund Museum 300 m north). The super-surface and the hall front are OpenStreetMap's outlines. The box through
tank 5 and the project space were measured on the image. OpenStreetMap also maps the open sunken plaza (way 1271909272)
as a building: it is left out. The low block south of the plaza (way 863990763) is drawn at 4 m; that it is the
mirror-clad gallery in the "urban forest" is a guess.

Heights: none are published. All are estimates, counted from the plaza: the hall front and the green roof 5.5 m (door
and glazing heights in the entrance photograph); tank walls from the lean of their rims on the image and the
photographs' proportions (tank 2 about 12.4 m above the super-surface, tank 4's rim about 15 m above the ground north
of it); domes 2.5-3 m; the box 12.5 m; the project space 6.5 m.

Coordinates are metres east and north of the pin (`h.site(0)`: along = north, out = east); the pin falls inside tank 2.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def tank(e, n, r):
        return s.circle(n, e, r, 32)

    p = []
    # The super-surface over the halls (planted roof, mounds left out), and the glass hall front on the sunken plaza.
    surface = [[121.460292, 31.166763], [121.459812, 31.166733], [121.459716, 31.166791], [121.459659, 31.166875],
               [121.459665, 31.166956], [121.459681, 31.16699], [121.45942, 31.166995], [121.459311, 31.166997],
               [121.459345, 31.166956], [121.459372, 31.166878], [121.459354, 31.166818], [121.459287, 31.166765],
               [121.459203, 31.166756], [121.459107, 31.166795], [121.459077, 31.166855], [121.459075, 31.166931],
               [121.459118, 31.166979], [121.458986, 31.167025], [121.458938, 31.167105], [121.458407, 31.167061],
               [121.458414, 31.167021], [121.458474, 31.166678], [121.458522, 31.166545], [121.459101, 31.166599],
               [121.459632, 31.166658], [121.459651, 31.16653], [121.459845, 31.166574], [121.459954, 31.1666],
               [121.460059, 31.166576], [121.460311, 31.1666], [121.460305, 31.166651], [121.460292, 31.166763]]
    p.append(part(surface, 0, 5.5))
    front = [[121.459101, 31.166599], [121.45912, 31.166471], [121.459651, 31.16653], [121.459632, 31.166658],
             [121.459101, 31.166599]]
    p.append(part(front, 0, 5.5))

    # Tank 1, the live house by the road: shallow dome.
    p.append(part(tank(-6.8, 45.9, 11.6), 0, 18.0, 2.5, 'dome'))
    # Tank 2, the restaurant: flat roof terrace inside the rim, the small stair drum on it.
    p.append(part(tank(0.0, 2.5, 11.6), 0, 17.5))
    p.append(part(s.circle(-8.0, 1.0, 1.7, 16), 17.5, 20.0))
    # Tank 3, the domed gallery, its one skylight at the crown.
    p.append(part(tank(43.2, 8.6, 11.6), 0, 17.5, 2.5, 'dome'))
    p.append(part(ring([(41.5, 7.6), (45.5, 7.6), (45.5, 10.6), (41.5, 10.6)]), 16.5, 18.3))
    # Tank 4, roof taken off, the cube inside standing within the rim.
    p.append(part(tank(104.1, 10.6, 14.6), 0, 19.0))
    # Tank 5, domed, crossed east-west by the box: its west end cantilevers over the hall front toward the plaza, its
    # east end opens as a stage onto the lawn.
    p.append(part(tank(112.3, -38.7, 14.6), 0, 21.5, 3.0, 'dome'))
    p.append(part(ring([(80.0, -29.0), (100.0, -29.0), (100.0, -50.0), (80.0, -50.0)]), 5.5, 12.5))
    p.append(part(ring([(100.0, -29.0), (131.0, -29.0), (131.0, -50.0), (100.0, -50.0)]), 0, 12.5))

    # The project space by the river: a long shed with a sawtooth roof and an open colonnade on its west side.
    shed = [(179.5, 9.0), (195.6, 12.8), (209.6, -27.2), (193.1, -32.7)]
    p.append(part(ring(shed), 0, 6.5))
    # The low block south of the plaza.
    south = [[121.459149, 31.166122], [121.459476, 31.166151], [121.459491, 31.166072], [121.459166, 31.166029],
             [121.459149, 31.166122]]
    p.append(part(south, 0, 4.0))

    o = [surface, front, tank(-6.8, 45.9, 11.6), tank(43.2, 8.6, 11.6), tank(104.1, 10.6, 14.6),
         tank(112.3, -38.7, 14.6), ring([(80.0, -29.0), (131.0, -29.0), (131.0, -50.0), (80.0, -50.0)]), ring(shed), south]
    # Its mark: tank 2 with its stair drum, domed tanks either side, all on the green roof.
    mark = ['...........',
            '......#....',
            '...#####...',
            '...#####...',
            '.#.#####.#.',
            '##.#####.##',
            '##.#####.##',
            '##.#####.##',
            '###########',
            '###########']
    # Seen from the sunken plaza, as in the entrance photograph: the camera looks north-north-east.
    return {'o': o, 'p': p, 'v': 15, 'g': mark}
