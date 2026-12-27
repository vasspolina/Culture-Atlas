"""New Manege, Georgievsky pereulok 3, building 3: Moscow's first central power station, 1888, by Vladimir Sher, a
one-storey brick hall in the Russian style, turned into an exhibition hall in the 1990s, when its tent roofs were rebuilt.

Sources: OpenStreetMap relation 8675640, whose outline is kept (1 level); the city's heritage report on the building
(mos.ru), which gives the architect and date, one storey, two four-sided copper tents, parapets with turrets, and gilded
spires; four pictures in Moskvich Mag (the lane front, straight and oblique, a detail, and an old photograph of the
corner); Esri World Imagery, which shows the parapets, the tent at the Bolshaya Dmitrovka end and the skylit roof.

Measured: the plan; the places of the parapets, read from the satellite picture. Estimated: every height, scaled from the
door in the front view: cornice 7 m, middle parapet 8.6 m, turrets 11 m, tents 13.3 m. The far (south-west) tent stands in
shadow from above and in none of the photographs: it is drawn on the report's word that there are two, as the match of
the first. The low strip at the back is a guess.

`along` runs north-east with the lane front (bearing 45.8) from its south-west end; `out` runs towards the lane, so the
building lies at out 0 and below.
"""

EAVE = 7.0


def draw(h):
    s = h.site(45.8, 55.759043, 37.614937)
    part = h.part
    outline = s.ring([(0, 0), (89.6, 0), (94.6, -16.2), (74.7, -17.4), (72.2, -18.3), (59.8, -18.8), (60.1, -24.2),
                      (50.9, -24.7), (51.0, -22.7), (43.7, -22.7), (43.5, -24.1), (2.4, -25.3), (0.5, -25.3)])
    p = [
        part(s.ring([(0, 0), (89.6, 0), (94.6, -16.2), (74.7, -17.4), (59.8, -18.6), (0.4, -18.6)]), 0, 10.2, 3.2, 'gabled'),
        part(s.ring([(0.4, -18.6), (43.6, -18.6), (43.5, -24.1), (2.4, -25.3), (0.5, -25.3)]), 0, 5.5),
        part(s.ring([(43.6, -18.6), (59.8, -18.6), (60.1, -24.2), (50.9, -24.7), (51.0, -22.7), (43.7, -22.7)]), 0, 6.5),
        # The entrance bay and its parapet, in the middle of the lane front.
        part(s.box(38.4, 51.6, -1.2, 0.5), 0, 8.6),
        # The two small parapets.
        part(s.box(66.9, 71.9, -1.2, 0.4), 0, 8.4),
        part(s.box(17.7, 22.7, -1.2, 0.4), 0, 8.4),
        # The corner towers under their tents.
        part(s.ring([(81.6, 0.4), (89.8, 0.4), (92.2, -7.8), (81.6, -7.8)]), 0, 8.7),
        part(s.ring([(82.4, -0.4), (89.2, -0.4), (91.0, -7.0), (82.4, -7.0)]), 8.7, 13.3, 4.6, 'pyramidal'),
        part(s.box(-0.2, 8.0, -7.8, 0.4), 0, 8.7),
        part(s.box(0.6, 7.2, -7.0, -0.4), 8.7, 13.3, 4.6, 'pyramidal'),
    ]
    for a, z in ((39.1, 8.6), (42.9, 8.6), (47.1, 8.6), (50.9, 8.6), (67.6, 8.4), (71.2, 8.4), (18.4, 8.4), (22.0, 8.4)):
        p.append(part(s.box(a - 0.6, a + 0.6, -1.0, 0.4), z, z + 2.4, 1.8, 'pyramidal'))
    return {
        'o': [outline],
        'p': p,
        'v': 316,
        'g': [
            '.#.......#.',
            '.#..#.#..#.',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
