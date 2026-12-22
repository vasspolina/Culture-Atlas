"""Kyoto City KYOCERA Museum of Art, Okazaki, Kyoto: the main building of 1933 (design after Maeda Kenjiro's competition
scheme, carried out by the Kyoto City building section), the Imperial Crown style hall of brick-faced concrete under
tiled roofs, renovated in 2020 by Aoki Jun and Nishizawa Tetsuo, and the Higashiyama Cube behind it to the north-east
(Kawasaki Kiyoshi's former storage building, turned into the contemporary wing in 2020).

The record's pin stands on the main building, in its central hall. The building faces west onto the plaza on
Jingu-michi; the 2020 Glass Ribbon entrance lies below the plaza, in the sunken slope cut in front of the west facade,
so it is not drawn as a volume above ground.

Sources: Japanese Wikipedia (plan: north and south wings round two courtyards, the north one roofed in glass as the
Hall of Light, the south one open; the central hall on the east-west axis; the Higashiyama Cube as the former
north-east storage building); the museum's 2024 data sheet (two storeys and a basement, building area 8,482 m2 for
the whole site); Esri satellite imagery (late autumn, long shadows to the north), from which the whole plan is
measured; Wikimedia Commons photographs of the west front ("Kyoto Municipal Museum of Art 1933 II.jpg", straight on)
and of the west and south sides at night ("Kyotocity-kyocera-museum-NightTime.jpg"). OpenStreetMap's outline of the
main building (way 302283151, from KSJ2) is about 6.5 m too narrow on its west side and lacks the projecting front;
its outline of the Higashiyama Cube (way 286828819) matches the imagery and is the frame the plan was checked against.

Published: storeys, the plan arrangement. Measured from the imagery: the main block 48 by 103 m, the front block
projecting 11.5 m and 24 m wide, the courtyards about 30 by 20 m (north) and 30 by 17 m (south, open part), the
Cube 58 by 48 m. Estimated: heights from the front photograph (scaled from the 24 m width of the front block and the
half-length of the west facade) and from the shadow lengths: the wings about 15 m to the eaves and 17 m to the
ridge, the front block 17 m to its cornice with the crown gable at 21 m, the central hall's hipped roof at about
19.5 m; the Cube's lower ring about 6.5 m, its raised block 11.5 m.

`along` runs north (bearing 0), up the west facade; `out` runs east, into the building. The origin is the pin.
"""


def draw(h):
    s = h.site(0)
    p = []

    def add(x0, x1, y0, y1, base, top, roof=0, shape='', across=0):
        # x = metres east of the pin (out), y = metres north of it (along)
        p.append([[s.box(y0, y1, x0, x1)], base, top, roof, shape, None, across])

    W, E, ES = -29.1, 18.5, 25.3     # west wall, east wall of the wings, east service strip
    N, S = 51.4, -51.5               # north and south fronts
    CX0, CX1 = -20.2, 10.3           # the courtyards' west and east sides
    HN, HS = 11.5, -12.4             # the central hall's north and south walls
    F = -40.5                        # the front block's west face

    # The wings: the west and east ranges for the whole length, the north and south ranges, each under a hipped roof.
    add(W, CX0, HN, N, 0, 17.0, 2.0, 'hipped')
    add(W, CX0, S, HS, 0, 17.0, 2.0, 'hipped')
    add(CX1, E, S, N, 0, 17.0, 2.0, 'hipped')
    add(CX0, CX1, 41.4, N, 0, 17.0, 2.0, 'hipped')
    add(CX0, CX1, S, -40.5, 0, 17.0, 2.0, 'hipped')
    # The north courtyard under its glass roof (the Hall of Light); the lower ranges either side of the central hall.
    add(CX0, CX1, 21.2, 41.4, 0, 16.5, 3.5, 'hipped')
    add(CX0, CX1, HN, 21.2, 0, 12.0)
    add(CX0, CX1, -23.4, HS, 0, 12.0)
    # The south courtyard stays open: only its floor.
    add(CX0, CX1, -40.5, -23.4, 0, 0.5)
    # The central hall across the building, under a hipped roof, and the service strip along the east side.
    add(W, CX1, HS, HN, 0, 19.5, 4.5, 'hipped')
    add(E, ES, S, N, 0, 9.0)
    # The front block facing the plaza, its tiled roof, the crown gable over the entrance, and the porch canopy.
    add(F, W, HS + 0.2, HN - 0.2, 0, 17.0)
    add(F + 0.6, W, HS + 0.8, HN - 0.8, 17.0, 18.5, 1.5, 'hipped')
    add(F - 0.3, F + 7.5, -4.5, 4.5, 17.0, 21.0, 3.2, 'gabled', 1)
    add(-42.6, F, -6.5, 6.5, 0, 6.0)

    # The Higashiyama Cube: the lower ring, the raised block within it, and a small higher box on its roof.
    add(26.1, 83.9, 19.0, 67.1, 0, 6.5)
    add(26.1, 73.3, 27.6, 58.5, 6.5, 11.5)
    add(32.6, 44.8, 30.8, 43.5, 11.5, 13.5)

    outline = [s.ring([(-6.5, -42.6), (6.5, -42.6), (6.5, F), (HN, F), (HN, W), (N, W), (N, ES), (S, ES), (S, W),
                       (HS, W), (HS, F), (-6.5, F)]),
               s.box(19.0, 67.1, 26.1, 83.9)]
    # Its mark: the west front, the crown gable over the taller central block, the long wings either side.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the plaza on Jingu-michi: the camera looks east at the west front.
    return {'o': outline, 'p': p, 'v': 90, 'g': mark}
