"""Academia de San Carlos, Mexico City: the old academy on Calle Academia, two tall storeys round a glass-roofed court.

The outline is OpenStreetMap's. The roofs, the court and the glass roof are read off Esri's aerial picture, set on that
outline (the two differ by up to 4 m, so places are good to about 2 m). The front comes from a Flickr photograph from the
north-west and an old one from the south-west: eleven bays with the portal in the middle, a cornice, and a tall plain
parapet over it, with a low plain bay at the south end. No height is published: the cornice (14 m) and parapet
(17.5 m) follow from the front's proportions in the photograph and from the door in the portal, good to about 1.5 m. The
glass roof's height (18.6 m) and all heights behind the court are estimates. Wikipedia gives the front to Javier Cavallari
and the glass roof, made in France, to Antonio Rivas Mercado.

Points are those of the aerial picture, 0.084 m each, moved 3 m east on to the mapped outline.
"""


def draw(h):
    s = h.site(90, 19.432887, -99.128492)
    m = h.site(90)
    p = []

    def P(pts):
        return s.ring([((x + 35 - 500) * 0.084, (y - 500) * 0.084) for x, y in pts])

    def flat(pts, top, base=0):
        p.append(h.part(P(pts), base, top))

    # The front range on Calle Academia, its tiled roof behind the parapet.
    flat([(50, 25), (240, 50), (232, 145), (205, 145), (180, 425), (90, 430), (72, 585), (-2, 577)], 13.4)
    flat([(50, 25), (57, 26), (5, 578), (-2, 577)], 14.0)
    flat([(44, 85), (50, 86), (10, 520), (4, 519)], 17.5, 14.0)
    flat([(26, 281), (31, 281), (26, 339), (21, 339)], 18.3, 17.5)
    p.append([[P([(100, 135), (195, 145), (170, 422), (72, 420)])], 13.4, 15.0, 1.5, 'skillion', 97, 0])
    p.append([[P([(46, 130), (100, 135), (72, 420), (16, 415)])], 13.4, 15.0, 1.5, 'skillion', 277, 0])
    flat([(105, 55), (190, 65), (185, 130), (100, 122)], 15.0, 13.4)
    # The portal and its balcony.
    flat([(12, 278), (22, 279), (16, 341), (6, 340)], 8.0)
    # The plain bay at its south end and the range behind it.
    flat([(-2, 577), (72, 585), (66, 645), (-10, 637)], 12.0)
    flat([(90, 430), (285, 450), (250, 690), (66, 660)], 11.5)
    flat([(98, 438), (283, 455), (278, 535), (90, 517)], 13.0, 11.5)
    # The ranges round the court, and the glass roof over it.
    flat([(240, 50), (527, 90), (500, 200), (232, 160)], 13.0)
    flat([(205, 145), (232, 160), (212, 415), (180, 425)], 13.0)
    flat([(212, 410), (445, 435), (440, 470), (290, 455), (180, 425)], 13.0)
    flat([(500, 200), (490, 300), (478, 480), (440, 470), (460, 200)], 13.0)
    p.append(h.part(P([(232, 165), (495, 203), (450, 432), (212, 408)]), 0, 13.2))
    tops = (13.2, 14.6, 15.9, 17.0, 17.9, 18.6)
    cx, cy = 347, 302
    for k, z in enumerate(tops[:-1]):
        f = 1 - 0.2 * k
        q = [(232, 165), (495, 203), (450, 432), (212, 408)]
        flat([(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in q], tops[k + 1], z)
    # The rooms to the east, with their long roof lights, and the stair lantern.
    flat([(527, 90), (695, 112), (655, 318), (500, 300)], 12.0)
    for q in ([(545, 115), (583, 120), (565, 285), (530, 280)], [(625, 122), (668, 128), (643, 303), (608, 298)]):
        flat(q, 12.7, 12.0)
    flat([(500, 300), (590, 312), (580, 390), (490, 378)], 14.0)
    flat([(490, 378), (580, 390), (555, 580), (478, 570)], 11.0)
    flat([(590, 312), (650, 320), (622, 712), (548, 705)], 11.0)
    # The galleries on the south side under pale roofs.
    flat([(315, 478), (425, 490), (410, 748), (288, 735)], 9.5)
    flat([(425, 575), (555, 580), (525, 735), (410, 725)], 9.0)
    # The eastern court.
    flat([(695, 112), (990, 155), (980, 262), (682, 235)], 11.0)
    flat([(870, 258), (980, 262), (960, 448), (860, 436)], 10.0)
    flat([(682, 235), (700, 237), (665, 430), (648, 430)], 10.0)
    flat([(648, 425), (952, 445), (945, 530), (635, 505)], 11.0)
    # The mapped outline, in metres east and south of the pin.
    o = [m.ring([(-4.3, 36.2), (-0.7, 8.9), (2.8, -17.9), (41.2, -12.9), (79.6, -7.8), (77.2, 10.3), (75.1, 26.4), (57.7, 24.2),
                 (55.5, 41.2), (41.2, 39.3), (40.9, 42.1), (24.0, 39.9)])]
    # Its mark: the arched windows over the portal, under the parapet.
    mark = ['....###....',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from the north-west, across Calle Academia.
    return {'o': o, 'p': p, 'v': 125, 'g': mark}
