"""Casa Buonarroti, Florence: a corner house of three storeys under deep eaves, on Via Ghibellina and Via Buonarroti.

Plan: Regione Toscana's building survey, which gives the same L-shaped outline as OpenStreetMap's building of this name:
the front 20 m, the wing up the side street 23 m. Heights: the survey's eaves, 14.1 m, and the region's 1 m surface model
of 2021: the slopes rise to about 16 m, the taller block behind the front to 19 m. Photographs seen: the corner (the
museum's own site) and the street front (Wikimedia Commons), and the region's view from above. Estimated: the reach of
the eaves, 1.3 m. The small courtyard behind, and the lower building round it, are left out: the maps do not say which
of it is the museum's. `along` runs east-south-east on the front, to the corner; `out` runs south-south-west, to Via Ghibellina.
"""


def draw(h):
    s = h.site(107.5, 43.769863, 11.263459)
    part = h.part

    def slope(pts, base, top, roof, down):
        return [[s.ring(pts)], base, top, roof, 'skillion', down, 0]
    outline = s.ring([(0, -.4), (.8, -13.5), (5.6, -13.2), (12.5, -11.7), (13.1, -23.7), (22.1, -23.9), (19.9, -.7)])
    p = [part(outline, 0, 13.8),
         # the roof slopes to the two streets, meeting at the corner
         slope([(-.1, .9), (21.2, .6), (14, -6), (.3, -6)], 13.6, 15.9, 2.1, 197.5),
         slope([(21.2, .6), (23.5, -23.9), (13.1, -23.7), (12.8, -14), (14, -6)], 13.6, 16.3, 2.5, 113),
         # the taller block behind the front
         part(s.ring([(.3, -5.8), (.8, -13.5), (13.3, -12.6), (12.9, -5.8)]), 13, 19, 1.4, 'gabled'),
         part(s.box(11.4, 12.4, -10.2, -9), 17, 20.2)]
    mark = ['...######..',
            '...######..',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.##.##.#.',
            '.####.####.']
    # Seen from the corner of the two streets, looking a little west of north.
    return {'o': [outline], 'p': p, 'v': 350, 'g': mark}
