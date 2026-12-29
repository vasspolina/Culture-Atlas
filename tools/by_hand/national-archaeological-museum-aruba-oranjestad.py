"""National Archaeological Museum Aruba, the Ecury complex on the Plaza di Museo, Oranjestad. A row of old town houses put together
as one museum: a low yellow house with a tiled roof and a gabled dormer, the narrow green house of two storeys dated 1929
with its veranda and stepped parapet, and a second tiled house with a low range beside it. Behind the row stand a house with a
pedimented veranda, and the glass and gabled ranges of the modern museum.

Sources: OpenStreetMap ways 641201996 to 641202002 (outlines, tagged as museum); five Flickr photographs of the plaza front; Esri
aerial view (blurred).

From the map: the plans, except the second tiled house and the low range beside it, which the photographs show wider than
the outline and which are drawn to them. Estimated, from the 6.1 m width of the green house in a photograph taken square on: the
green house 9.4 m (parapet 10.3), the tiled houses 3.6 m to the cornice and 6 m to the ridge, the house behind 9.6 m, the
modern range behind 10.4 m, the western one 10.2 m to the ridge. The backs of the buildings were seen only from above. The yellow
house with an outside stair to the east is the Monument Bureau's and is not drawn.

Frame: h.site(101.6) at the point below: `along` runs east-south-east with the row, `out` runs to the plaza, in metres.
"""


def draw(h):
    s = h.site(101.6, 12.521096, -70.038165)
    part = h.part

    def gab(a0, a1, o0, o1, base, top, roof, across=0):
        return [[s.box(a0, a1, o0, o1)], base, top, roof, 'gabled', None, across]
    p = [
        # the house with the dormer: main part, low ends
        part(s.box(-24.2, -16, 7.1, 18), 0, 3.6),
        gab(-24.2, -16, 9, 17.7, 3.6, 6.1, 2.5, 1),
        gab(-22, -18.6, 12.8, 17.2, 3.6, 6.2, 1.7),
        part(s.box(-24.4, -24, 9, 18), 0, 4.3),
        part(s.box(-16.2, -15.8, 9, 18), 0, 4.3),
        part(s.box(-26.3, -24.2, 7.1, 18), 0, 3.6),
        part(s.box(-26.3, -9.5, 17.7, 18.15), 0, 3.8),
        part(s.box(-16, -9.5, 13.9, 14.3), 0, 4.5),
        # the green house of 1929
        part(s.box(-8.4, -2.25, 5, 17.1), 0, 9.0),
        part(s.box(-8.7, -1.95, 4.9, 17.4), 9.0, 9.4),
        part(s.box(-8.4, -2.25, 16.7, 17.2), 9.4, 9.9),
        part(s.box(-7, -3.65, 16.7, 17.2), 9.9, 10.3),
        part(s.box(-8.4, -7.9, 16.7, 17.2), 9.4, 10.6),
        part(s.box(-2.75, -2.25, 16.7, 17.2), 9.4, 10.6),
        part(s.box(-8.6, -2.05, 17.1, 19), 4.3, 4.7),          # the veranda, its rail and posts
        part(s.box(-8.6, -2.05, 18.85, 19), 4.7, 5.8),
        part(s.box(-8.5, -8.2, 18.6, 18.9), 0, 4.3),
        part(s.box(-2.45, -2.15, 18.6, 18.9), 0, 4.3),
        part(s.box(-9.5, -8.4, 17.6, 18), 0, 3.6),             # the gate beside it
        # the second tiled house and the low range
        part(s.box(-2.25, 6.6, 9.6, 17.2), 0, 3.6),
        gab(-2.25, 6.6, 9.6, 17, 3.6, 6.0, 2.4),
        part(s.box(6.4, 6.8, 9.6, 17.3), 0, 4.4),
        part(s.box(-2.25, 12.2, 17, 17.4), 0, 3.8),
        # the house with the pedimented veranda, behind
        part(s.box(5.15, 13, -1.7, 7), 0, 8),
        part(s.box(5.15, 13, 7, 9.35), 3.6, 4.1),
        part(s.box(5.15, 13, 7, 9.35), 7.3, 8),
        gab(5.15, 13, -1.7, 9.35, 8, 9.6, 1.6),
        # the modern range behind the row
        part(s.box(-31.6, 4.3, -13.7, -3.5), 0, 10.0),
        part(s.box(-21.3, -5.3, -3.5, -1.8), 0, 10.0),
        part(s.box(-15.2, -5.3, -1.8, 4.5), 0, 10.4),
        # the western range: ridge along it, a gable to the court
        part(s.box(-32.6, -27.5, -2.9, 22.2), 0, 8.0),
        gab(-32.6, -27.5, -2.9, 22.2, 8.0, 10.2, 2.2),
        part(s.box(-32.6, -26.9, 9.5, 16), 0, 8.0),
        gab(-32.6, -26.9, 9.5, 16, 8.0, 10.8, 2.8, 1),
    ]
    p.append([[s.box(-16, -9.5, 14.3, 17.7)], 0, 4.4, .9, 'skillion', 191.6, 0])
    p.append([[s.box(6.8, 12.2, 13.4, 17)], 0, 4.5, .9, 'skillion', 191.6, 0])
    for a in (5.4, 9.1, 12.75):
        for z, t in ((0, 3.6), (4.1, 7.3)):
            p.append(part(s.box(a - .2, a + .2, 8.9, 9.3), z, t))
    o = [s.ring([(-26.3, 7.1), (-15.1, 7.1), (-15.1, 13.9), (-8.4, 13.9), (-8.4, 5), (-2.25, 5), (-2.25, 9.6), (12.2, 9.6),
                 (12.2, 17.4), (-2.05, 17.4), (-2.05, 19), (-8.6, 19), (-8.6, 18), (-26.3, 18)]),
         s.box(5.15, 13, -1.7, 9.35),
         s.box(-32.6, -27.5, -2.9, 22.2),
         s.ring([(-31.6, -13.7), (4.3, -13.7), (4.3, -3.5), (-5.3, -3.5), (-5.3, 4.5), (-15.2, 4.5), (-15.2, -1.8), (-21.3, -1.8),
                 (-21.3, -3.5), (-31.6, -3.5)])]
    # Its mark: the green house of 1929 with its veranda, between the low houses.
    mark = ['....###....',
            '...#####...',
            '...#.#.#...',
            '...#.#.#...',
            '...#####...',
            '.#.#####.#.',
            '###.###.###',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': o, 'p': p, 'v': 25, 'g': mark}
