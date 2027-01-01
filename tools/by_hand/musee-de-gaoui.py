"""Musée de Gaoui, Gaoui, north-east of N'Djamena, Chad.

The former palace of the sultan of Gaoui, a Kotoko earth building from the nineteenth century in the middle of the
village, a museum of Sao and Kotoko culture since the 1990s and reopened in March 2023 (Tchadinfos). Inside a walled
yard stand two tapering earth towers of two storeys under small pitched roofs, with a low rounded block between them
whose door faces the yard, an outside stair beside the southern tower, and a round thatched hut in the yard.

Sources: Esri aerial at zoom 19, where the pale flat roof of the low block, the two towers' shadows and the round hut
can be told apart just east of the pin; nothing here is mapped in OpenStreetMap. Photographs of the yard front
(French Wikipedia's article on the museum, Alamy "ancien palais du sultan, Gaoui", maison-monde.com) and a drone view
(TV5 Monde, "le musée de Gaoui") that shows the same three volumes from above.
Read from the photographs, against a man standing at the door: the low block 3.7 m, the towers' walls 6.5 m and 7 m.
Estimated: the plan sizes, within a metre or two, from the aerial.
Left out: the yard walls and the gatehouse with three round towers under green roofs on the village square (seen in
photographs, newer than the aerial, so its place is not known).

`along` runs east from the pin, `out` runs south. The yard is on the side where along is smaller.
"""


def draw(h):
    s = h.site(90)
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    box(2.2, 6.8, -9.2, -4.8, 4)                               # north tower, tapering
    box(2.5, 6.5, -8.9, -5.1, 7.4, 4, 0.9, 'gabled')
    p.append(h.part(s.circle(4.6, -2.4, 2.9, 20), 0, 3.7))     # low rounded block with the door
    box(6.4, 11.2, -1.9, 3.1, 4.2)                             # south tower, tapering
    box(6.7, 10.9, -1.6, 2.8, 8, 4.2, 1, 'gabled')
    box(5.2, 6.4, 0.4, 3.1, 2.4)                               # stair
    p.append(h.part(s.circle(1.1, 7, 2, 16), 0, 3.6, 1.6, 'cone'))   # thatched hut in the yard
    o = [s.ring([(2.2, -9.2), (6.8, -9.2), (6.8, -5), (7.5, -1.9), (11.2, -1.9), (11.2, 3.1), (5.2, 3.1), (5.2, 0.4),
                 (1.7, -1), (1.7, -4), (2.2, -4.8)]), s.circle(1.1, 7, 2, 16)]
    return {'o': o, 'p': p, 'v': 70, 'g': [
        '.......##.',
        '.##...####',
        '####..####',
        '####..#.##',
        '#.##.#####',
        '##########',
        '##.###.###',
        '##.###.###']}
