"""Musée Unterlinden, Colmar: the Dominican convent of Unterlinden (church 1262-1269, cloister later 13th century), the
municipal baths (1906) and Herzog & de Meuron's extension (competition 2009, opened 2015): the Ackerhof gallery
across the square and the "little house" on the Sinn canal.

Sources: OpenStreetMap (the convent, relation "Couvent des Unterlinden" with its cloister garden; the museum building
north of the square with its parts "La piscine", "L'Ackerhof" and the others; the little house as a brick part with a
copper hipped roof), checked against Esri aerial imagery, which shows the same plan: the cloister square with the
church along its south side, buttresses on the south wall and a polygonal apse at the east end; the long dark roof
of the Ackerhof; the glass ridge over the pool; the little house's pointed roof by the canal. Photographs: the
architects' photographs by Ruedi Walti and Peter Mikolas (ArchDaily, Dezeen): the little house as a low brick base
under a steep copper roof with wide eaves; the convent's north wing on the canal, two storeys with Gothic arcades
and a tall tiled roof with dormers; the Ackerhof's brick gable with one lancet window; the baths' neo-baroque front.
Published: the Ackerhof's top-floor gallery is 11.5 m high under its gabled roof (designboom, Dezeen); the church's
four-bay nave and seven-bay choir with a polygonal apse (French Wikipedia). Estimated from the photographs and the
storeys: every height below (church eaves 12 m, ridge 21 m; convent wings eaves 9 m, ridges 16 m; Ackerhof eaves 13 m,
ridge 20 m; baths 12-19 m; little house base 4 m, top 11.5 m). Plans are OpenStreetMap's, which the aerial bears out.

`along` runs east-south-east down the convent's north front on the square (bearing 104.6), from its north-west corner;
`out` runs south-south-west, into the convent; the square and the museum's north buildings are at negative `out`.
"""


def draw(h):
    s = h.site(104.6, 48.0799681, 7.3551343)
    part = h.part
    p = []

    # The convent. The cloister garden is along 14.5..39.9, out 15.5..41; the wings stand round it with a low gallery
    # on the garden side; the church fills the south side, its choir apse standing out to the east.
    p.append(part(s.box(0, 64.0, 0, 10.5), 0, 16.0, 7.0, 'gabled'))          # north wing, on the square and canal
    p.append(part(s.box(0, 10.0, 10.5, 44.0), 0, 16.0, 7.0, 'gabled'))       # west wing
    p.append(part(s.box(44.0, 53.8, 10.5, 44.0), 0, 15.0, 6.5, 'gabled'))    # east wing
    for box in ((10.0, 44.0, 10.5, 15.5), (10.0, 44.0, 41.0, 44.0), (10.0, 14.5, 15.5, 41.0), (39.9, 44.0, 15.5, 41.0)):
        p.append(part(s.box(*box), 0, 5.0))                                  # the cloister walks
    p.append(part(s.box(0, 53.8, 44.0, 56.2), 0, 21.0, 9.0, 'gabled'))       # the church: nave and choir
    apse = [(53.8, 44.0), (57.8, 47.0), (59.0, 50.0), (59.0, 53.0), (55.7, 56.2), (53.8, 56.2)]
    p.append(part(s.ring(apse), 0, 18.5, 6.5, 'pyramidal'))                  # the polygonal apse, lower than the ridge
    for a in (25.4, 29.6, 33.1, 36.7, 40.3, 43.7, 47.5, 51.0):              # the choir's buttresses on the south wall
        p.append(part(s.box(a, a + 0.9, 56.2, 57.3), 0, 9.0))

    # The baths of 1906, north of the square: the pool hall with its glazed ridge, the corner pavilion under a mansard
    # roof on the square, the front range between, and lower ranges and a stair beside the hall.
    hall = [(13.3, -68.0), (17.5, -67.4), (28.9, -65.8), (27.9, -59.1), (25.8, -45.6), (25.2, -41.8), (9.6, -44.0)]
    p.append(part(s.ring(hall), 0, 16.5, 5.0, 'gabled'))
    pavilion = [(28.6, -45.1), (48.9, -41.8), (46.8, -28.8), (26.5, -32.0)]
    p.append(part(s.ring(pavilion), 0, 19.0, 6.0, 'mansard'))
    p.append(part(s.ring([(8.6, -36.4), (26.6, -33.5), (28.6, -45.1), (25.2, -41.8), (9.6, -44.0)]), 0, 15.0, 3.0, 'hipped'))
    p.append(part(s.ring([(10.4, -68.4), (13.3, -68.0), (9.6, -44.0), (7.0, -44.4), (8.0, -51.5), (9.5, -62.2)]), 0, 8.0))
    p.append(part(s.ring([(29.0, -45.0), (25.8, -45.6), (27.9, -59.1), (31.2, -58.5), (29.8, -49.8)]), 0, 8.0))
    p.append(part(s.ring([(5.2, -62.8), (9.5, -62.2), (8.0, -51.5), (3.7, -52.1)]), 0, 4.0))
    p.append(part(s.ring([(28.9, -65.8), (32.3, -65.3), (33.7, -62.8), (33.1, -59.8), (31.2, -58.5), (27.9, -59.1)]), 0, 13.0))

    # The Ackerhof: Herzog & de Meuron's brick gallery across the square, a long gabled hall whose top floor is 11.5 m
    # high under the roof, with a low brick annex at its east end.
    acker = [(10.2, -82.0), (56.2, -75.0), (54.4, -63.2), (29.2, -67.1), (17.7, -68.8), (8.4, -70.3)]
    p.append(part(s.ring(acker), 0, 20.0, 7.0, 'gabled'))
    p.append(part(s.ring([(61.1, -64.6), (60.7, -62.3), (54.4, -63.2), (56.2, -75.0), (62.5, -74.0)]), 0, 7.0, 3.0, 'skillion'))

    # The little house on the canal: a low brick base under a steep copper roof, where a mill once stood.
    p.append(part(s.box(44.0, 56.0, -25.0, -15.5), 0, 4.0))
    p.append(part(s.box(43.4, 56.6, -25.6, -14.9), 4.0, 11.5, 7.5, 'hipped'))

    convent = [(0.0, 0.0), (31.8, 0.4), (51.7, 0.3), (64.1, 0.2), (64.0, 9.7), (53.8, 9.9), (53.8, 42.0), (52.8, 46.1),
               (55.9, 45.6), (57.8, 48.7), (59.1, 49.1), (58.1, 52.8), (58.7, 53.9), (55.7, 55.8), (55.2, 57.0),
               (25.2, 56.2), (-0.1, 56.2)]
    north = [(56.2, -75.0), (54.4, -63.2), (29.2, -67.1), (28.9, -65.8), (32.3, -65.3), (33.7, -62.8), (33.1, -59.8),
             (31.2, -58.5), (29.0, -45.0), (48.9, -41.8), (46.8, -28.8), (26.5, -32.0), (8.6, -36.4), (9.6, -44.0),
             (7.0, -44.4), (8.0, -51.5), (10.4, -68.4), (17.5, -67.4), (17.7, -68.8), (8.4, -70.3), (10.2, -82.0)]
    house = [(44.7, -25.9), (48.2, -24.6), (56.7, -21.4), (55.0, -14.7), (46.3, -16.2), (42.3, -16.8)]
    annex = [(61.1, -64.6), (60.7, -62.3), (54.4, -63.2), (56.2, -75.0), (62.5, -74.0)]
    o = [s.ring(convent), s.ring(north), s.ring(house), s.ring(annex)]

    # Its mark: the convent's north wing on the canal, its tall roof, a row of windows and the Gothic arcade below.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # As in the architects' photograph down the canal: from the west end of the square, looking east-south-east, the
    # baths and the Ackerhof on the left, the little house ahead, the convent's north wing on the right.
    return {'o': o, 'p': p, 'v': 105, 'g': mark}
