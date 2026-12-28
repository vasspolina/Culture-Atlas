"""Tochigi Prefectural Museum of Fine Arts, Utsunomiya (Kiyoshi Kawasaki, 1972): a glass tower with a notched corner over a long low gallery.

Architect and year as given by artagenda.jp. The plan is OpenStreetMap's, checked against the aerial of Japan's mapping agency.
Heights are from Utsunomiya's PLATEAU city model (2023), which gives each block a typical and a highest level: tower 19.2 and 24.2 m, front
gallery 6.6 m, galleries behind and the brick wing 8.2 and 12.4 m, annexe west of the tower 5.5 m, extension hall to the east 11.8 and 14.5 m.
From photographs (Wikimedia Commons, artexhibition.jp, ameblo.jp/hituzou, rtrp.jp): the tower's notch, its raised west end, the white
canopy with its open lattice, the wedge-shaped roof light on the brick wing. Estimated: the level of the notch, the depth of the canopy,
the roofs at the back, which no photograph shows. The extension hall is known from the aerial, its measured height and a glimpse behind the
galleries, where its roof climbs to the east. Left out: the sunken plaza, its pool and the sculptures.
`along` runs east-north-east (61.1 degrees) with the galleries, `out` runs towards the plaza, south-south-east.
"""

def draw(h):
    s = h.site(61.1, 36.56737, 139.86621)
    r = s.ring
    p = []
    def add(ring, base, top, roof=0, shape='', down=None):
        q = h.part(ring, base, top, roof, shape)
        q[5] = down
        p.append(q)
    # The tower: upper storeys whole, the corner by the plaza cut away below them, the west end on legs over the entrance.
    add(r([(-50.4, -13.3), (-42.5, -13.3), (-33.3, -4), (-33.3, 4.7), (-50.4, 4.7)]), 13.2, 19.2)
    add(r([(-47, -13.3), (-42.5, -13.3), (-33.3, -4), (-33.3, -.2), (-41, -.2), (-41, 4.7), (-47, 4.7)]), 0, 13.2)
    add(r([(-50.4, -13.3), (-47, -13.3), (-47, 4.7), (-50.4, 4.7)]), 4.6, 13.2)
    add(s.box(-50.4, -49.6, 3.9, 4.7), 0, 4.6)
    add(s.box(-50.4, -49.6, -6, -5.2), 0, 4.6)
    add(s.box(-47.5, -39.5, -8.5, -1.5), 19.2, 22.8)
    # The stair shaft on its north-west corner and the sloping glass at its foot.
    add(r([(-59.5, -13.4), (-50.4, -13.4), (-50.4, -4), (-53, -4), (-53, -7)]), 0, 17.6)
    add(r([(-39.5, 4.7), (-33.3, 4.7), (-33.3, 11.4), (-39.5, 7.2)]), 0, 3, 3, 'skillion', 151.1)
    # The annexe by the entrance.
    add(r([(-67.1, -3.8), (-51, -3.8), (-51, 4.6), (-46.8, 4.6), (-56.6, 14.6), (-56.6, 18.2), (-67.1, 18.2)]), 0, 5.5)
    # Galleries: the higher block behind, the dark-roofed block at the back, the low corner to the north-east.
    add(r([(-49.8, -25.6), (-35.2, -25.6), (-35.2, -32.8), (1, -32.8), (19.6, -14.3), (19.8, 8.6), (8.3, -2.9), (-6.3, -2.7), (-13.4, -9.9), (-27.6, -9.8), (-33.2, -4), (-42.5, -13.3), (-49.8, -13.3)]), 0, 8.2)
    add(r([(-57.6, -40), (-28, -40), (-28, -32.8), (-35.2, -32.8), (-35.2, -25.6), (-49.8, -25.6), (-49.8, -19.6), (-57.6, -19.6)]), 0, 9.4)
    add(r([(1, -32.8), (25, -32.8), (25, -8), (19.7, -8), (19.6, -14.3)]), 0, 6.6)
    # The front gallery: glass set back under a white canopy, which runs on to the brick wing as an open porch.
    add(r([(-28.8, -8.4), (-27.6, -9.8), (-13.4, -9.9), (-6.3, -2.7), (8.3, -2.9), (19.8, 8.6), (19.8, 14), (12.5, 14), (2.5, 4), (-12.2, 3.8), (-26, -10)]), 0, 5.2)
    add(r([(-28.8, -8.4), (-27.6, -9.8), (-13.4, -9.9), (-6.3, -2.7), (8.3, -2.9), (19.8, 8.6), (20.4, 35.6), (15.7, 35.6), (10.3, 30.2), (15.3, 25.2), (15.3, 21.3), (.8, 7.2), (-13.4, 7)]), 5.2, 6.6)
    for pts in ([(-2.3, 7.2), (4.8, 14.5), (4.8, 24.7), (10.3, 30.2), (11.3, 29.2), (6.1, 24.1), (6.1, 14), (-.7, 7.2)],
                [(4.8, 19), (15.3, 22.6), (15.3, 23.8), (4.8, 20.2)], [(4.8, 14.5), (5.6, 13.7), (15.3, 24.2), (14.5, 25.8)], [(9.4, 15.6), (10.4, 16.6), (5.6, 24.4), (4.8, 23.6)]):
        add(r(pts), 5.7, 6.6)
    for a, o in ((-20.5, -1.8), (-12.6, 5.6), (-1.5, 5.6), (7.2, 12), (14.6, 19.4), (14.6, 27), (17.5, 33.5)):
        add(s.box(a - .5, a + .5, o - .5, o + .5), 0, 5.2)
    # The brick wing: parapet, a dark roof that climbs towards the park, the wedge of the roof light.
    add(r([(19.8, -8), (45, 16.7), (57, 16.7), (33.5, 40), (20.4, 40)]), 0, 8.2)
    add(r([(22.4, 3), (29.4, 9.6), (29.4, 37.5), (22.4, 37.5)]), 8.2, 9.4, 1.2, 'skillion', 331.1)
    add(r([(22.4, -4.6), (44, 16.6), (30.4, 32.4), (30.4, 8)]), 8.2, 12.4, 4.2, 'skillion', 284)
    # The extension hall.
    add(r([(34.6, -31.5), (62, -22.6), (58.9, -12.8), (69.6, -9.4), (65.9, 2.4), (32.8, -8.3)]), 0, 14.5, 5.4, 'skillion', 259)
    o = [(-67.1, -3.8), (-53, -3.8), (-53, -7), (-59.5, -13.4), (-49.8, -13.4), (-49.8, -19.6), (-57.6, -19.6), (-57.6, -40), (-28, -40), (-28, -32.8), (25, -32.8), (25, -8), (19.9, -8), (45, 16.7), (57, 16.7),
         (33.5, 40), (20.4, 40), (20.4, 35.6), (15.7, 35.6), (4.8, 24.7), (4.8, 14.5), (-2.3, 7.2), (-13.4, 7), (-28.8, -8.4), (-33.3, -4), (-33.3, 11.4), (-39.5, 7.2), (-39.5, 4.7), (-46.8, 4.6), (-56.6, 14.6),
         (-56.6, 18.2), (-67.1, 18.2)]
    hall = [(34.6, -31.5), (62, -22.6), (58.9, -12.8), (69.6, -9.4), (65.9, 2.4), (32.8, -8.3)]
    mark = ['.##........',
            '######.....',
            '######.....',
            '######.....',
            '###..#.....',
            '###..#....#',
            '###..#..###',
            '###########',
            '#.#..#.#.##',
            '#.#..#.#.##']
    return {'o': [r(o), r(hall)], 'p': p, 'v': 305, 'g': mark}
