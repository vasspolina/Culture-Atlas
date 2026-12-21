"""Mas Miró, Mont-roig del Camp: the Miró family's farm, where Joan Miró spent his summers from 1911 and kept a studio.

A farmstead built in stages from the 18th to the 20th century (the main house is dated about 1900): a white
two-storey house of the 'casa d'indians' type with a flat roof behind a parapet and a square tower on its front, a
one-storey carriage wing and the neo-Gothic chapel at its south-west end, the sharecroppers' house (masoveria: three
floors and an attic under a two-pitched tiled roof, its gable to the yard) at its north-east end, and tiled sheds round
the gravel yard (era) in front.

Sources: the Catalan Wikipedia article and the Generalitat heritage page (description, floors, no dimensions);
Wikimedia Commons photographs 'Mas Miró.jpg' (the yard front with the tower) and 'Mas Miró 01'..'24' (the front
head-on, the masoveria gable and the open shed beside it); the PNOA orthophoto of the Spanish IGN at about 0.13 m a
pixel, on which every footprint here was measured. OpenStreetMap maps only two of the buildings, as plain boxes
(the large east shed, which it draws about 2 m short, and the west building, kept as mapped); the museum node and the
Wikidata point stand on the yard.
Published: the number of floors. Estimated: every height, from the photographs (storeys of about 4.5 m, the tower
about 6 m above the roof) and the plan from the orthophoto.

`along` runs north-east (bearing 52) along the range of house, chapel and masoveria; `out` runs south-east, from the
back of the range out across the yard, which the famous front faces. Origin at 41.0606, 0.9937.
"""


def draw(h):
    s = h.site(52, 41.0606, 0.9937)
    P = h.part

    def across(q):
        q[6] = 1
        return q

    west = s.ring([(-38.1, -30.8), (-30.7, -29.2), (-28.3, -40.2), (-35.8, -41.8)])   # as OpenStreetMap maps it
    parts = [
        # main house: two storeys, flat roof behind a parapet; a low tiled roof shows inside it from above
        P(s.box(-18, 5, -18.5, -9.5), 0, 10.0),
        P(s.box(-17.4, 4.4, -17.9, -10.1), 9.4, 10.6, 1.2, 'hipped'),
        # the tower on the front, a cornice and its balustraded top
        P(s.box(-10, -4.5, -15.5, -9.8), 0, 15.0),
        P(s.box(-10.3, -4.2, -15.8, -9.6), 15.0, 15.4),
        P(s.box(-10, -4.5, -15.5, -9.8), 15.4, 16.3),
        # carriage wing, one storey with a terrace roof
        P(s.box(-27, -18, -17.5, -9.5), 0, 5.0),
        # chapel at the south-west end, gable to the yard
        P(s.box(-32, -27, -18, -9), 0, 6.5, 1.8, 'gabled'),
        # masoveria: three floors and an attic, ridge running out to the yard
        P(s.box(5, 16, -16, 1.5), 0, 12.0, 3.0, 'gabled'),
        P(s.box(16, 17.5, -12, 1), 0, 4.0),
        # lower block by the pool
        P(s.box(13, 20, -20, -12), 0, 6.5, 1.5, 'hipped'),
        # east outbuilding behind the trees
        P(s.box(21.5, 34, -4, 7.5), 0, 5.5, 1.5, 'gabled'),
        # small hut north of the yard
        P(s.box(30.5, 33.5, -16, -12.5), 0, 2.8, 0.6, 'gabled'),
        # the large shed across the yard, ridge running north-east, and its flat white annex
        across(P(s.box(21.5, 36.5, 13.5, 30), 0, 5.5, 1.8, 'gabled')),
        P(s.box(36.5, 40, 13, 19.5), 0, 3.2),
        # west building, gabled
        P(west, 0, 6.5, 2.0, 'gabled'),
    ]
    outline = [
        s.ring([(-32, -18.5), (5, -18.5), (5, -16), (13, -16), (13, -20), (20, -20), (20, -12), (17.5, -12),
                (17.5, 1), (16, 1.5), (5, 1.5), (5, -9.5), (-27, -9.5), (-27, -9), (-32, -9)]),
        s.box(21.5, 34, -4, 7.5),
        s.box(30.5, 33.5, -16, -12.5),
        s.ring([(21.5, 13.5), (36.5, 13.5), (36.5, 13), (40, 13), (40, 19.5), (36.5, 19.5), (36.5, 30), (21.5, 30)]),
        west,
    ]
    mark = [
        '......###..',
        '......#.#..',
        '......###..',
        '......#.#..',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': outline, 'p': parts, 'v': 322, 'g': mark}
