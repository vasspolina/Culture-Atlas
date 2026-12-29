"""Musee de Valence, art et archeologie, 4 place des Ormeaux, Valence: the old bishop's palace beside the cathedral, renewed and enlarged by
Jean-Paul Philippon in works of 2009 to 2013; it reopened on 13 December 2013 (pop.culture.gouv.fr; evous.fr).

The palace's two tiled wings stand either side of a court open to the square, joined by a west range that carries the long metal belvedere of
the renewal. Low new galleries run along the north foot and down the garden, and a concrete block with one great window faces the square.
Plan: OpenStreetMap's outlines (the cadastre) with the inner lines read from the lidar and the IGN aerial. Measured (IGN LiDAR HD, surface
less terrain): wings 13 m at the eaves and 16 m at the ridge, north-west pavilion 19 m, belvedere 21.8 m, north gallery 5.7 m, garden gallery
8.2 m, concrete block 12 m. Estimated: only where the roofs of the west range meet under the belvedere.
Left out: the tiled house behind the concrete block (OpenStreetMap way 97407454), which no source found gives to the museum.
`along` runs east-south-east, towards the square (bearing 110), `out` south, from 44.9312 N, 4.8890 E.
"""


def draw(h):
    s = h.site(110, 44.9312, 4.8890)
    b, r = s.box, s.ring
    p = [h.part(b(-10.5, 17.3, -28, -23.8), 0, 13.6),                                   # north wing
         h.part(b(-10.5, 17.3, -23.8, -13.3), 0, 16.1, 3, 'gabled'),
         h.part(r([(-18.4, -30), (-10.5, -30), (-10.5, -13.3), (-19.8, -13.3)]), 0, 19, 3.5, 'hipped'),
         h.part(r([(-21.9, -15.6), (-5.4, -13.3), (-5.8, 4.3), (-18, 4.3)]), 0, 18.2, 3.4, 'gabled'),   # west range
         h.part(b(-16.2, -10.1, -14, 4.1), 14, 21.8),                                      # belvedere
         h.part(r([(-25.5, -7), (-17, -7), (-17, -1.1), (-26.2, -1.5)]), 0, 15.6),
         h.part(b(-19, 17.6, 4.3, 16), 0, 16, 2.9, 'gabled'),                               # south wing
         h.part(r([(-27.9, 11.6), (-19, 11.9), (-19, 19.1), (-28.2, 19)]), 0, 12.4, 2.4, 'hipped'),
         h.part(r([(-28, -1.5), (-18, -1.1), (-18, 6), (-21.7, 6.3), (-21.9, 11.9), (-27.9, 11.6)]), 0, 5.5),
         h.part(r([(-18, -32.7), (-10.7, -32.3), (17.8, -31), (17.6, -28), (-18.2, -28)]), 0, 5.7),   # north gallery
         h.part(r([(17, -2.7), (22.5, -3), (22.3, 12.7), (22, 41.9), (17.4, 41.7), (17.6, 16)]), 0, 8.2),   # garden gallery
         h.part(r([(22.5, -3), (39.9, -3.6), (38.7, 6.1), (31.6, 11), (22.4, 11)]), 0, 12)]          # concrete block
    # From the square: the concrete block with its great window, and the palace with the belvedere on its roof.
    mark = ['.....####..',
            '.....####..',
            '....#######',
            '....#######',
            '#####.#.#.#',
            '###########',
            '#...#.#.#.#',
            '#...#######',
            '#####.#.#.#',
            '#####.#.#.#']
    o = [(-18, -32.7), (17.8, -31), (17.3, -13.3), (17, -2.7), (39.9, -3.6), (38.7, 6.1), (31.6, 11), (22.4, 11), (22, 41.9), (17.4, 41.7),
         (17.6, 16), (-19, 16), (-19, 19.1), (-28.2, 19), (-28, -1.5), (-25.5, -7), (-23, -7), (-21.9, -15.6), (-19.8, -15.4)]
    return {'o': [r(o)], 'p': p, 'v': 215, 'g': mark}
