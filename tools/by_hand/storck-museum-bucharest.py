"""Frederic Storck and Cecilia Cutescu-Storck Museum, Strada Vasile Alecsandri 16, Bucharest: the two artists' house and studios.

Along the street stand a two-storey house with a jettied half-timbered upper floor under a gable, a low link, and the studio's plain
gable, whose roof runs down lower on the south side than on the north. Behind it a higher block turns its gable south, and a row of
lower studios runs back into the garden.

Plan: read from a dated Esri aerial of 2023 that looks almost straight down and agrees with the street lines; OpenStreetMap's outline (way
546500256) is a rough one about 2.5 m too far east and is not used.
Heights: solved from three photographs of the street front together (calatoriprinromania.ro, sacalatorim.ro, fotostefan.ro), with the
photographer's eye taken at 1.6 m, good to about 0.4 m: north house eaves 8.6, ridge 11.2; studio gable 9.0, its eaves 6.9 north and
4.9 south; south block eaves 7.0, ridge 9.6. A garden photograph (plimbari.ro) gives the eaves of the garden studios: 3.8 and 4.1.
Estimated: ridges of the garden studios, the last studio, the roof of the link, the terrace.
Left out: chimneys, the skylight, the kneelers and crockets of the gable, a small porch on the south side.

`along` runs east from the street, `out` runs south; 0, 0 is 44.450972, 26.094492.
"""


def draw(h):
    s = h.site(90, 44.45097222, 26.09449167)
    P = h.part

    def roof(box, eave, top, shape, facing):
        q = P(s.box(*box), eave, top, round(top - eave, 2), shape)
        q[5] = facing
        return q
    p = [
        # The north house: ground floor, jettied upper floor, gable to the street and to the garden; its terrace.
        P(s.box(-6.8, 2.6, -13.2, -8.0), 0, 5.8), P(s.box(-7.0, 2.9, -13.4, -7.8), 5.8, 8.7),
        roof((-7.6, 3.1, -13.9, -7.2), 8.6, 11.2, 'gabled', 0), P(s.box(2.6, 5.6, -13.4, -9.8), 0, 2.0),
        # The link: low in front, higher behind under a roof with its ridge running north.
        P(s.box(-6.8, -4.6, -8.0, -5.4), 0, 4.9), P(s.box(-4.6, 1.2, -8.0, -5.0), 0, 7.0),
        roof((-5.0, -0.2, -8.0, -2.9), 7.0, 9.3, 'skillion', 270), roof((-0.2, 1.6, -8.0, -2.9), 8.4, 9.3, 'skillion', 90),
        # The studio with its gable to the street.
        P(s.box(-6.9, 5.8, -5.5, 1.7), 0, 4.9), P(s.box(-6.9, 5.8, -5.5, -1.0), 4.9, 7.0), P(s.box(1.2, 5.8, -7.6, -5.5), 0, 5.2),
        roof((-6.9, 1.2, -5.6, -2.9), 6.9, 9.0, 'skillion', 0), roof((1.2, 5.8, -8.0, -2.9), 5.1, 9.0, 'skillion', 0),
        roof((-6.9, 5.8, -2.9, 2.0), 4.9, 9.0, 'skillion', 180),
        # The south block.
        P(s.box(-4.3, 3.1, -1.5, 4.7), 0, 7.0), roof((-4.8, 3.6, -2.7, 5.5), 7.0, 9.6, 'gabled', 90),
        # The garden studios.
        P(s.box(5.8, 14.6, -6.9, 1.9), 0, 3.8), roof((5.8, 14.8, -7.3, 2.4), 3.7, 7.1, 'gabled', 0),
        P(s.box(14.6, 18.9, -6.4, 4.7), 0, 4.2), roof((14.8, 19.1, -6.9, 5.2), 4.1, 7.4, 'gabled', 0),
        P(s.box(18.9, 26.3, -6.0, 3.9), 0, 3.1), roof((19.1, 26.7, -6.4, 4.4), 3.0, 6.3, 'gabled', 0)]
    o = s.ring([(-6.8, -13.2), (2.6, -13.2), (2.6, -7.6), (5.8, -7.6), (5.8, -6.9), (14.6, -6.9), (14.6, -6.4), (18.9, -6.4), (18.9, -6.0),
                (26.3, -6.0), (26.3, 3.9), (18.9, 3.9), (18.9, 4.7), (14.6, 4.7), (14.6, 1.9), (3.1, 1.9), (3.1, 4.7), (-4.3, 4.7),
                (-4.3, 1.7), (-6.9, 1.7), (-6.9, -5.5), (-6.8, -5.5)])
    return {'o': [o], 'p': p, 'v': 55,
            'g': ['..#........',
                  '.###...#...',
                  '#####.###..',
                  '#.#.#.####.',
                  '#.#.#######',
                  '###########',
                  '#####.#.#.#',
                  '#.###.#.#.#',
                  '#.#.#######',
                  '###########']}
