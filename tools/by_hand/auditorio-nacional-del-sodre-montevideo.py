"""Auditorio Nacional del Sodre Dra. Adela Reta, Montevideo: a brick stage tower and hall rising out of a ring of stone-faced fronts.

Jorge Di Polito, Diego Magnone, Isidoro Singer and Juan Carlos Vanini, competition of 1986-87, begun 1989, opened 2009
(Spanish Wikipedia). Measured: the outline is OpenStreetMap's; every roof level is from Uruguay's open 10 cm surface model (IDEuy), read
beside its orthophoto: stage tower 43.5 m, hall 39.5 falling to 37 m, fronts on Mercedes 25 and 30.5 m, west block 31.5 m,
north arm 24.7 m with a shaft of 43.5 m. Estimated from one photograph of the corner of Andes and Mercedes: the recessed
ground floor, 7 m high, with its piers. That the north arm belongs to the theatre rests on OpenStreetMap's outline and on its
brick and plant seen from above; the small light well beside it is approximate.

`along` runs with Mercedes, just north of east; `out` runs south, to Mercedes.
"""


def draw(h):
    s = h.site(84.8, -34.9042, -56.1989)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # Stage tower with its rim and four roof hatches.
    box(-18.7, 3.0, -11.0, 20.4, 43.0)
    for a0, a1, o0, o1 in ((-18.7, 3.0, -11.0, -10.2), (-18.7, 3.0, 19.6, 20.4), (-18.7, -17.9, -10.2, 19.6), (1.8, 3.0, -10.2, 19.6)):
        box(a0, a1, o0, o1, 43.8, 43.0)
    for o in (-6.0, 1.2, 8.4, 15.4):
        box(-10.0, -6.5, o - 1.4, o + 1.4, 43.8, 43.0)
    # The hall, its roof falling to the east, with the two corners cut.
    hall = s.ring([(3.0, -10.5), (31.0, -10.5), (36.0, -6.0), (36.0, 15.6), (31.8, 20.2), (3.0, 20.2)])
    p.append([[hall], 0, 39.7, 2.7, 'skillion', 84.8, 0])
    # The strip behind the stage, the higher front on Mercedes, and the west block on Florida with its raised part.
    box(-21.5, -18.7, -13.8, 3.0, 24.2)
    box(-18.7, -0.2, -13.8, -11.0, 24.2)
    box(-21.5, 3.0, 20.4, 28.9, 30.5)
    box(-43.8, -21.5, 3.0, 22.5, 31.6)
    box(-43.8, -21.5, 22.5, 26.6, 24.5)
    box(-43.8, -21.5, 26.6, 28.9, 31.0)
    box(-43.8, -42.4, 22.5, 26.6, 31.0)
    box(-32.5, -18.7, 7.6, 20.4, 39.0)
    # The lower front on Mercedes, round the cut corner and up Andes: above the ground floor it stands on piers at the corner.
    box(3.0, 24.0, 20.2, 28.9, 25.2)
    p.append(h.part(s.ring([(24.0, 20.2), (31.8, 20.2), (36.0, 15.6), (36.0, 8.0), (42.0, 8.0), (42.0, 24.9), (37.4, 28.9), (24.0, 28.9)]), 7.0, 24.7))
    p.append(h.part(s.ring([(24.0, 20.2), (31.8, 20.2), (36.0, 15.6), (36.0, 8.0), (37.5, 8.0), (37.5, 20.0), (33.0, 24.6), (24.0, 24.6)]), 0, 7.0))
    for a, o in ((25.0, 28.1), (30.5, 28.1), (36.2, 28.1), (41.2, 24.2), (41.2, 18.5), (41.2, 13.0), (41.2, 8.8)):
        box(a - 0.8, a + 0.8, o - 0.8, o + 0.8, 7.0)
    box(36.0, 42.0, -12.5, 8.0, 25.4)
    p.append(h.part(s.ring([(31.0, -10.5), (36.0, -12.5), (36.0, -6.0)]), 0, 25.4))
    # The rooms north of the hall, with two glazed pyramids, and the higher block on Andes.
    box(29.5, 42.0, -21.0, -12.5, 33.0)
    box(16.7, 29.5, -21.0, -10.5, 26.6)
    for a in (20.0, 25.4):
        p.append(h.part(s.box(a - 1.8, a + 1.8, -16.6, -13.0), 26.6, 28.2, 1.6, 'pyramidal'))
    # The north arm: block over the scene dock, tall shaft, and the front to the north with the cooling plant on its roof.
    box(-0.2, 11.6, -30.0, -10.5, 38.5)
    box(-0.2, 3.6, -40.0, -30.0, 24.5)
    box(3.6, 12.4, -40.5, -24.5, 43.5)
    box(11.6, 16.7, -28.7, -18.0, 26.2)
    box(11.6, 16.7, -18.0, -10.5, 8.0)
    box(12.4, 20.9, -40.0, -28.7, 10.0)
    box(-0.2, 20.9, -56.6, -40.0, 24.2)
    for a0, a1, o0, o1 in ((-0.2, 20.9, -56.6, -56.1), (-0.2, 0.3, -56.1, -40.0), (20.4, 20.9, -56.1, -40.0)):
        box(a0, a1, o0, o1, 25.0, 24.2)
    for a in (12.7, 17.6):
        box(a - 1.1, a + 1.1, -50.5, -41.0, 26.0, 24.2)
    o = [s.ring([(-21.5, 3.0), (-43.8, 3.0), (-43.8, 28.9), (37.4, 28.9), (42.0, 24.9), (42.0, -21.0), (16.7, -21.0), (16.7, -28.7), (20.9, -28.7),
                 (20.9, -56.6), (-0.2, -56.6), (-0.2, -13.8), (-21.5, -13.8)])]
    mark = ['.####......',
            '.#########.',
            '.#########.',
            '###########',
            '##.##.##.##',
            '###########',
            '#....#....#',
            '#....#....#',
            '#....#....#',
            '###########',
            '#.#.....#.#']
    # Seen from the corner of Andes and Mercedes, the main entrance.
    return {'o': o, 'p': p, 'v': 310, 'g': mark}
