"""National Museum of Prehistory, Taitung (Michael Graves; rebuilt by Ja-Sheng Chen Architects and reopened in May 2023):
a sunk court ringed by a loggia, with a tall blue office wing on its south side, a square gallery block with a raised
lantern on the north, brick-faced blocks round it, and a two-storey blue portico at the entrance on the east-south-east.

Plan: measured on the Esri picture of 6 June 2020 and set where OpenStreetMap's outline puts it (about 7 m to the
west-north-west of that picture); the parts and what the rebuilding changed are from the architects' plans, axonometric and
photographs (ArchDaily). Heights are scaled on their section, taking the lantern's roof as the 33 m measured on the picture,
and counted from the floor of the court: loggia 10.6 m, galleries 12.4, lantern 18.8, offices 22, the gate with the round
opening 12.8. The entrance blocks (14) and the portico (12.5) are estimated from two photographs of the front. The lawn that
now rises to the entrance and into the court is left out, so the portico stands on the ground here.
`along` runs 30 degrees, from the offices to the galleries; `out` runs 120 degrees, towards the entrance.
"""


def draw(h):
    s = h.site(30, 22.760624, 121.091596)
    p = []

    def add(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The office wing with a stair bay at each end.
    add(-75, -52, -44, 47, 0, 22)
    add(-67, -60, 47, 54, 0, 20)
    add(-67, -60, -49, -44, 0, 20)
    # The loggia round the court, and the gate in its far side: jambs, sill and lintel round the opening.
    add(-52, -45, -37, 50, 0, 10.6)
    add(3, 9, -37, 50, 0, 10.6)
    add(-45, 3, 43, 50, 0, 10.6)
    add(-45, -27, -37, -31, 0, 10.6)
    add(-15, 3, -37, -31, 0, 10.6)
    add(-27, -15, -39, -30, 0, 4.7)
    add(-27, -23.7, -39, -30, 4.7, 9.7)
    add(-18.3, -15, -39, -30, 4.7, 9.7)
    add(-27, -15, -39, -30, 9.7, 12.8)
    # Steps down into the court on the office side, the glazed entrance hall under its flat roof on the other.
    for i in range(4):
        add(-45, -38 - 1.75 * i, -28, 40, 1.05 * i, 1.05 * (i + 1))
    add(-6, 3, -31, 43, 0, 3.8)
    add(-8.5, 3, -31, 43, 3.8, 4.3)
    # The galleries: the square block with its lantern, the long block to the north, the brick block to the front.
    add(9, 70, -15, 46, 0, 12.4)
    add(23.5, 54.5, -3, 30, 12.4, 18.2)
    add(22.5, 55.5, -4, 31, 18.2, 18.8)
    add(70, 88.5, -12, 44, 0, 12)
    add(22, 58, 46, 66, 0, 12)
    # The restaurant with its drum, and the slatted roof beside it on posts.
    add(9, 26, -30, -15, 0, 8.5)
    p.append(h.part(s.circle(17.5, -24, 3.6, 24), 8.5, 13.5))
    add(26, 52, -30, -16, 7.6, 8)
    for a in (30, 40, 50):
        add(a - .4, a + .4, -28.5, -27.7, 0, 7.6)
    # The entrance: two brick blocks, the hall between them, and the portico, five bays wide.
    add(-45, -28, 50, 75, 0, 14)
    add(-17, 1, 50, 75, 0, 14)
    add(-28, -17, 50, 79, 0, 10)
    for i in range(6):
        a = -33 + 4.7 * i
        add(a, a + 1.5, 80, 86, 0, 11.2)
    add(-33, -8, 80, 86, 4, 5.4)
    add(-33, -8, 79, 86, 11.2, 12.5)
    mark = ['####.......',
            '####.......',
            '####.......',
            '####...####',
            '####...####',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    o = [(-75, -44), (-67, -44), (-67, -49), (-60, -49), (-60, -44), (-52, -44), (-52, -37), (9, -37), (9, -30), (52, -30), (52, -15), (70, -15), (70, -12),
         (88.5, -12), (88.5, 44), (70, 44), (70, 46), (58, 46), (58, 66), (22, 66), (22, 46), (9, 46), (9, 50), (1, 50), (1, 75), (-8, 75), (-8, 86),
         (-33, 86), (-33, 75), (-45, 75), (-45, 50), (-60, 50), (-60, 54), (-67, 54), (-67, 47), (-75, 47)]
    return {'o': [s.ring(o)], 'p': p, 'v': 310, 'g': mark}
