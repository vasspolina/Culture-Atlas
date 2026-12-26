"""Palazzo Colonna, Piazza dei Santi Apostoli, Rome (15th to 18th century: the gallery wing by Antonio del Grande from
1654, the front on the piazza by Nicola Michetti, 1730s; the south side on Via IV Novembre remade when that street was cut).

Plan: OpenStreetMap's outlines of the palace (relations 2054929, 2054959, 2054957, 2054950, 2054949, 2054930, 2054907),
which fit the straight-down aerial (Esri World Imagery); roof ridges, the round room on Via della Pilotta and the terraces
are taken from that aerial. Left out: the basilica of the Santi Apostoli, the friary and university north of it, and the
bridges to the garden across Via della Pilotta.
Heights are all estimated from photographs on Wikimedia Commons, by storeys: the corner pavilion and the low terraced
ranges beside it from Piazza Venezia ("Trevi - via IV novembre e palazzo colonna 01.JPG"), the north wing beside the
church ("Trevi - palazzo colonna e basilica santi apostoli 01.JPG"), the garden court and its raised block ("Palazzo
colonna, giardini 11.jpg"), the low east range and its drum ("Trevi - via della Pilotta e palazzo Colonna 1000074.JPG").
`along` runs up the piazza front, bearing 343; `out` runs back from the piazza towards Via della Pilotta.
"""


def draw(h):
    s = h.site(343, 41.8979, 12.4842)
    p = []
    ring = s.ring

    def block(pts, base, top, roof=0, shape='', holes=()):
        p.append([[ring(pts)] + [ring(q) for q in holes], base, top, roof, shape, None, 0])

    # The body of the palace round the garden court, in its four wings.
    west = [(21.0, -13.0), (-5.2, -17.9), (-62.4, -28.3), (-81.0, -31.5), (-81.0, -14.0), (-65.7, -11.8), (-42.9, -8.0),
            (-28.1, -5.7), (3.8, -0.7), (19.6, 1.7)]
    north = [(19.6, 1.7), (3.8, -0.7), (0.4, 31.3), (0.4, 44.6), (4.7, 44.8), (8.5, 42.7), (23.3, 42.7), (23.5, 35.3),
             (26.3, 35.2), (26.7, 28.0), (17.1, 27.2)]
    south = [(-81.0, -14.0), (-80.3, 39.3), (-65.0, 39.8), (-65.7, -11.8)]
    east = [(0.4, 31.3), (-65.4, 28.7), (-65.0, 39.8), (-38.3, 41.4), (-24.7, 41.9), (-4.2, 42.4), (0.4, 44.6)]
    block(west, 0, 19.5)
    block([(20.6, -12.6), (-5.2, -17.6), (-68.0, -29.0), (-68.0, -12.5), (-28.1, -6.0), (19.4, 1.3)], 19.5, 23.0, 3.5, 'gabled')
    block(north, 0, 17.5)
    block([(19.0, 2.0), (3.6, -0.5), (0.8, 42.0), (17.0, 42.0)], 17.5, 20.5, 3.0, 'gabled')
    # The Galleria: the tall south wing on Via IV Novembre, a terrace at its west end.
    block(south, 0, 19.5)
    block([(-80.0, -19.0), (-79.4, 38.9), (-66.0, 39.3), (-66.6, -17.0)], 19.5, 23.5, 4.0, 'gabled')
    block([(-65.6, -0.9), (-65.4, 28.7), (-57.3, 28.9), (-58.5, -0.8)], 0, 12.0)
    # The low range on Via della Pilotta, with the round room bulging from it.
    block(east, 0, 11.0)
    block([(0.0, 31.0), (-24.0, 31.0), (-24.0, 42.0), (0.0, 43.5)], 11.0, 13.5, 2.5, 'gabled')
    block([(-39.0, 30.3), (-64.6, 29.0), (-64.6, 39.6), (-39.0, 41.0)], 11.0, 13.5, 2.5, 'gabled')
    p.append(h.part(s.circle(-31.2, 36.0, 8.0, 28), 0, 14.5))
    p.append(h.part(s.circle(-31.2, 36.0, 8.4, 28), 14.5, 17.5, 3.0, 'cone'))
    # The part raised over the garden side of the west wing.
    block([(-28.6, -1.5), (-43.5, -3.8), (-42.9, -17.0), (-28.1, -14.5)], 0, 25.0, 1.8, 'hipped')

    # The wing beside the basilica, running to the piazza.
    side = [(17.2, -28.5), (19.5, -40.4), (17.7, -40.8), (22.7, -84.4), (7.0, -84.1), (3.9, -67.8), (-5.2, -17.9),
            (20.8, -13.0), (20.1, -25.5)]
    block(side, 0, 20.0)
    block([(22.0, -84.0), (7.2, -83.8), (-4.6, -18.0), (15.5, -14.3)], 20.0, 23.0, 3.0, 'hipped')
    # The terraced one-storey range along the piazza, closing the forecourt, with the gateway raised at its middle.
    front = [(3.9, -67.8), (-68.0, -68.2), (-68.0, -83.2), (7.0, -84.1)]
    block(front, 0, 10.0)
    block([(-24.0, -83.9), (-37.0, -83.7), (-37.0, -80.5), (-24.0, -80.7)], 10.0, 13.0)
    # The corner pavilion on Via IV Novembre, and the low range from it to the Galleria.
    pav = [(-67.7, -83.4), (-81.0, -83.0), (-81.6, -69.5), (-67.7, -69.5)]
    block(pav, 0, 21.0)
    block([(-68.7, -82.4), (-80.0, -82.0), (-80.4, -70.5), (-68.7, -70.5)], 21.0, 23.5, 2.5, 'pyramidal')
    south_low = [(-81.4, -69.5), (-81.0, -31.5), (-62.4, -28.3), (-61.5, -64.5), (-67.7, -69.5)]
    block(south_low, 0, 10.0)

    court = [(0.4, 31.3), (3.8, -0.7), (-28.1, -5.7), (-28.6, -1.5), (-43.5, -3.8), (-42.9, -8.0), (-65.7, -11.8),
             (-65.4, 28.7)]
    o = [ring([(22.7, -84.4), (7.0, -84.1), (-68.0, -83.4), (-81.0, -83.0), (-81.4, -69.5), (-81.0, -31.5), (-80.3, 39.3),
               (-38.3, 41.4), (-31.2, 44.2), (-24.7, 41.9), (-4.2, 42.4), (0.4, 44.6), (8.5, 42.7), (23.3, 42.7),
               (23.5, 35.3), (26.3, 35.2), (26.7, 28.0), (17.1, 27.2), (20.8, -13.0), (17.2, -28.5), (19.5, -40.4),
               (17.7, -40.8)]),
         ring(court), ring([(3.9, -67.8), (-5.2, -17.9), (-62.4, -28.3), (-61.5, -64.5), (-63.7, -68.2)])]
    # Its mark: the corner pavilion, the low terraced range and the tall wing at the other end.
    mark = ['.......####',
            '.......####',
            '####...#.#.',
            '#..#...####',
            '####.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    mark = [r[::-1] for r in mark]
    # Seen from the south-west, from Piazza Venezia's end of the square.
    return {'o': o, 'p': p, 'v': 45, 'g': mark}
