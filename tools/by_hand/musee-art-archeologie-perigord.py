"""Musee d'art et d'archeologie du Perigord, 22 cours Tourny, Perigueux: museum and library built together to the plans of Planckaert, an
architect from Limoges, who won the competition of 1894; the museum opened in 1903 (Merimee PA24000099). The library half, west with the
corner rotunda, was moved out in 1980 (Merimee) and the museum took it over, so both halves are drawn.

Long galleries under slate roofs with skylights: two courts, the west one half filled, the east one a cloister with low galleries; the triple
doorway in the middle of the front; and at the south the chapel of the Augustinians, of the 17th century, all that is left of the convent.
Plan: OpenStreetMap's outlines (the cadastre), with the cloister corrected on the IGN aerial. Measured (IGN LiDAR HD, surface less terrain):
eaves 8.5 to 10 m, ridges 13 to 15 m (the ground falls south), cloister galleries 5.5 to 8 m, chapel 9 m and 11.5 m, dome of the rotunda
about 16.4 m. The top of the doorway (10.5 m) is estimated from photographs. No photograph of the rotunda from the street was found: it is
drawn from the aerial and the lidar. The houses built against the south-west side are left out.
`along` runs east on the cours Tourny (bearing 102), `out` south, away from it, from 45.186 N, 0.7235 E.
"""


def draw(h):
    s = h.site(102, 45.186, .7235)
    b, r = s.box, s.ring
    lean = lambda pts, base, top, roof, d: h.part(r(pts), base, top, roof, 'skillion')[:5] + [d, 0]
    p = [h.part(b(-38, -10, -11.8, -2.9), 0, 12.9, 3, 'gabled'),                                  # library, on the cours
         h.part(r([(-45.2, -4), (-36.6, -4), (-34, 10), (-41.1, 19.2)]), 0, 12.9, 3.2, 'gabled'),  # on the side street
         h.part(r([(-42.7, 10.3), (-11.5, 4.8), (-10.8, 13.7), (-41.1, 19.2)]), 0, 13.4, 3.6, 'gabled'),
         h.part(r([(-38.5, -3.5), (-34, -6), (-28.7, -2.9), (-28.4, .3), (-32.1, 4.6), (-36, 5)]), 0, 11),
         h.part(b(-28.5, -18, -2.9, 3.6), 0, 5.3),
         h.part(s.circle(-41.3, -6.6, 4.9, 16), 0, 10),
         h.part(s.circle(-41.3, -6.6, 4.4, 24), 10, 16.4, 5.2, 'dome'),
         h.part(r([(-12.8, -12.3), (-3.3, -12.3), (.3, 30.5), (-9.4, 29.9)]), 0, 14.3, 4.3, 'gabled'),   # west gallery
         h.part(r([(32.9, -11.7), (42.3, -11.7), (36, 39.9), (26.8, 40.7)]), 0, 14.3, 4.5, 'gabled'),    # east gallery
         h.part(b(-3, 33, -6.5, 1.2), 0, 13, 4.5, 'gabled'),                                       # entrance range
         h.part(b(6.4, 23, -7.4, -4.5), 0, 10.5),
         lean([(-2, 1.2), (32.5, 1.2), (26, 7), (3.4, 7)], 0, 8.5, 3, 192),                        # cloister galleries
         lean([(-2, 1.2), (3.4, 7), (4.6, 25), (0, 30.5)], 0, 8.5, 3, 102),
         lean([(32.5, 1.2), (28.8, 30), (23.6, 24.9), (26, 7)], 0, 8.5, 3, 282),
         lean([(0, 30.5), (4.6, 25), (23.6, 24.9), (28, 30.5)], 0, 7.8, 2.2, 12),
         h.part(r([(-.4, 31), (27.4, 30.4), (26, 40.2), (1, 46.1)]), 0, 11.5, 2.6, 'gabled')]      # chapel
    # The doorway: attic, name band, three tall arches.
    mark = ['.#########.',
            '###########',
            '###########',
            '.#########.',
            '###########',
            '#.###.###.#',
            '...#...#...',
            '...#...#...',
            '...#...#...',
            '...#...#...',
            '###########']
    o = [(-41.8, -11.8), (-12.8, -11.8), (-12.8, -12.3), (-3.3, -12.3), (-3, -6.5), (6.4, -6.5), (6.4, -7.4), (23, -7.4), (23, -6.5), (32.9, -6.5),
         (32.9, -11.7), (42.3, -11.7), (36, 39.9), (26.8, 40.7), (1, 46.1), (-.4, 31), (-9.4, 29.9), (-10.8, 13.7), (-41.1, 19.2), (-46.2, -6.6)]
    return {'o': [r(o)], 'p': p, 'v': 190, 'g': mark}
