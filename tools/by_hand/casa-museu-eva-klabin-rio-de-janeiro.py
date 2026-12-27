"""Casa Museu Eva Klabin, Avenida Epitácio Pessoa 2480, Lagoa, Rio de Janeiro (first house 1934, Ricardo Wriedt; enlarged
for Eva Klabin, who moved back in 1967: the museum's story on Google Arts & Culture).

A white house under steep tiled gables, in three pieces: a gabled front block over a garage and terrace on the square to
the south, and two longer ridges behind it that run east and west along the north boundary; a white-roofed veranda
fills the corner between them. From two photographs of 2026 on Flickr (the south-west corner, and the gable with the
museum's name), three older ones in the museum's story (the garden side, and one from the air), and the city of Rio's
own aerial photographs of 2012, 2013, 2015 and 2019.

Measured on those aerial photographs, to about a metre: the plan of every roof, its ridge and its gable ends. Mapped by
OpenStreetMap: the western wing only. Estimated from the photographs, against people, cars and the garage door: all
heights (front ridge 11.2 m, terrace 4.4 m, back ridges 9.8 and 7.6 m). The eastern end of the back wing is under trees
and stops where its roof can last be followed.

Coordinates below are metres east and north of the point given to h.site.
"""


def draw(h):
    s = h.site(90, -22.975510442, -43.198345977)
    part = h.part

    def box(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)     # along = east, out = south

    p = []
    # The west wing on the garden: a low ridge, and a small gable that faces south.
    p.append(part(box(0.1, 13.4, -30.0, -20.7), 0, 7.6, 3.9, 'gabled'))
    p.append(part(box(5.4, 10.6, -32.0, -24.6), 0, 6.9, 2.8, 'gabled'))
    # The back wing, higher and deeper, along the boundary; its eastern part is a little lower.
    p.append(part(box(13.4, 25.0, -30.3, -20.9), 0, 9.8, 4.4, 'gabled'))
    p.append(part(box(21.0, 34.4, -30.2, -21.1), 0, 9.0, 3.8, 'gabled'))
    p.append(part(box(17.7, 18.8, -30.2, -29.1), 5.0, 9.6))                 # chimney
    # The link that carries the front block's ridge back to it.
    p.append(part(box(18.2, 27.2, -34.0, -23.6), 0, 9.9, 4.0, 'gabled'))
    # The front block, its gable to the square, with the smaller gable on its west side.
    p.append(part(box(17.9, 27.9, -44.0, -32.0), 0, 11.2, 4.4, 'gabled'))
    p.append(part(box(15.0, 22.8, -42.8, -37.4), 0, 9.6, 2.6, 'gabled'))
    # The terrace over the garage, and its rail.
    p.append(part(box(13.6, 28.4, -47.2, -44.0), 0, 4.4))
    p.append(part(box(13.6, 17.9, -44.0, -36.2), 0, 4.4))
    p.append(part(box(13.6, 28.4, -47.2, -47.0), 4.4, 5.3))
    p.append(part(box(13.6, 13.8, -47.0, -36.2), 4.4, 5.3))
    p.append(part(box(28.2, 28.4, -47.0, -44.0), 4.4, 5.3))
    # The veranda and the covered court, with flat white roofs.
    p.append(part(box(7.9, 13.6, -44.6, -32.0), 0, 3.4))
    p.append(part(box(10.6, 18.2, -36.2, -30.0), 0, 3.8))
    outline = [(0.1, -20.7), (34.4, -20.9), (34.4, -30.3), (27.9, -30.3), (28.4, -47.2), (13.6, -47.2), (13.6, -44.6),
               (7.9, -44.6), (7.9, -32.0), (5.4, -32.0), (5.4, -30.0), (0.1, -30.0)]
    o = s.ring([(e, -n) for e, n in outline])
    # Its mark: the front gable with its one high window over the garden wall, the lower gable beside it.
    mark = ['.......#...',
            '......###..',
            '..#..#####.',
            '.######.###',
            '###########',
            '#.###.###.#',
            '...........',
            '###########',
            '######....#',
            '######....#']
    # Seen from the square, south-west of the house, as in the photographs.
    return {'o': [o], 'p': p, 'v': 28, 'g': mark}
