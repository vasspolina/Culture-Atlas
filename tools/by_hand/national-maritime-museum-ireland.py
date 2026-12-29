"""The National Maritime Museum of Ireland, Dun Laoghaire: the former Mariners' Church, a tall granite church with a stone spire.

By Joseph Welland, consecrated 1843, first with only a nave and transepts; the spire is by Raffles Browne, 1865 (published). Plan:
OpenStreetMap's outline, checked on the aerial. Measured off a dated aerial (Esri, 13 May 2025), from the length of shadows and the
sun's height that day: spire 51 m, top of the chancel gable 19.3 m, each to about 2 m; nave and transepts 15.7 m at the eaves and
20.5 m at the ridge, from how far their walls lean on the same picture. Estimated from photographs from the west and north-west: the
heights of the tower's stages (31 and 37.5 m), its narrower top stage, the chancel eaves, the link and the eight-sided vestry with
its pointed roof. No photograph of the nave from the south or east was found. Left out: pinnacles, buttresses, crosses.
`along` runs down the nave from the chancel (bearing 128, south-east), `out` south-west, from 53.2922 N, 6.13178 W.
"""


def draw(h):
    s = h.site(128, 53.2922, -6.13178)
    tower = s.box(-11.3, -4.5, -10.2, -4)
    vestry = s.circle(-6.5, 9.9, 2.6, 8)
    p = [
        h.part(s.box(0.4, 22, -4.4, 12), 0, 20.5, 4.8, 'gabled'),         # nave
        h.part(s.box(-4.5, 5.4, -10.3, 18.7), 0, 20.5, 4.8, 'gabled'),    # transepts
        h.part(s.box(-12.7, -1, -0.7, 8), 0, 19.3, 5, 'gabled'),          # chancel
        h.part(s.box(-10.8, -4.5, -4, -0.7), 0, 8.5),                     # link between tower and chancel
        h.part(tower, 0, 31),
        h.part(s.box(-10.4, -5.4, -9.6, -4.6), 31, 37.5),
        h.part(s.box(-10.2, -5.6, -9.4, -4.8), 37.5, 51, 13.5, 'pyramidal'),
        h.part(vestry, 0, 14.5, 5.2, 'cone'),
    ]
    o = [(-12.7, -0.7), (-10.8, -0.7), (-10.8, -4), (-11.3, -4), (-11.3, -10.2), (-4.5, -10.2), (-4.5, -10.3), (5.4, -10.3), (5.4, -4.4), (22, -4.4),
         (22, 12), (5.4, 12), (5.4, 18.7), (-4.5, 18.7), (-4.5, 8), (-12.7, 8)]
    # From Haigh Terrace: the spire, the chancel gable beside it and the transept behind.
    mark = ['..#........',
            '..#........',
            '.###.......',
            '.###.......',
            '.###...#...',
            '.###..###..',
            '.###.#####.',
            '.##########',
            '.####.#.###',
            '.####.#.###',
            '.##########']
    return {'o': [s.ring(o), vestry], 'p': p, 'v': 95, 'g': mark}
