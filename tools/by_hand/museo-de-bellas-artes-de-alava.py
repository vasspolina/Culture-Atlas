"""Museo de Bellas Artes de Alava, paseo de Fray Francisco 8, Vitoria-Gasteiz: the Augustin Zulueta palace of 1912 to 1916 by
Julian Apraiz and Javier Luque (tourism pages), with the later gallery behind it.

A square stone block of three storeys and an attic under a hipped tile roof with a glass lantern. A porch with an arched carriage way
and a loggia over it stands out from the garden front; a round bay with a fan of steps stands on the west side. The gallery behind
has a slate hipped roof and a flat end by the railway, and a low glazed pavilion lies beside the palace to the east.

Sources: photographs of the garden front, both corners and the west side; the national aerial; IGN lidar; OpenStreetMap's outline.
Measured: the plan; parapet 15 m, lantern 18.8, gallery eaves 11.7 and ridge 15, flat end 12.3, porch 11.8, bay 10.5, pavilion 4.6.
Estimated: the arch, the terrace and its steps, the pavilion's corridor. Left out: pinnacles, crests, balconies, garden and statues.

Frame: h.site(76.6) at 42.8417, -2.6797: `along` runs east with the garden front, `out` south to the garden, in metres.
"""


def draw(h):
    s = h.site(76.6, 42.8417, -2.6797)
    P, b, r = h.part, s.box, s.ring
    p = [
        P(b(-9.5, 11.5, -8.6, 12.6), 0, 15),
        P(b(-8.8, 10.8, -7.9, 11.9), 15, 17.6, 2.6, 'pyramidal'),
        P(b(-2.2, 4.2, -1.2, 5.2), 15, 18.8, 1.4, 'pyramidal'),
        # porch
        P(b(-2.2, -.6, 12.6, 16.2), 0, 5.6), P(b(2.6, 4.2, 12.6, 16.2), 0, 5.6), P(b(-2.2, 4.2, 12.6, 16.2), 5.6, 11.8),
        # round bay, its terrace and the fan of steps
        P(s.arc(-9.5, 2, 0, 3.6, 90, 270), 0, 10.5),
        P(s.arc(-9.5, 2, 0, 5.4, 90, 270), 0, 2.4)]
    p += [P(s.arc(-9.5, 2, 5.4 + 1.2 * i, 6.6 + 1.2 * i, 155, 205, 8), 0, 2 - .5 * i) for i in range(4)]
    p += [
        P(b(-2.5, 4, -12.5, -8.6), 0, 10),
        P(b(-9.9, 11.1, -27.5, -12.4), 0, 15, 3.3, 'hipped'),
        P(r([(-9.9, -27.5), (11, -27.5), (11, -28.7), (-9.9, -36.9)]), 0, 12.3),
        P(r([(4, -12), (4, -9.3), (14.8, -9.2), (14.1, -12)]), 0, 3.1),
        P(r([(14.8, -9.2), (16.9, -1), (26, -1.1), (21.7, -17.4), (18.1, -16.4), (18.8, -13.5), (14.1, -12)]), 0, 4.6)]
    o = [(-9.5, 12.6), (-9.5, -8.6), (-2.5, -8.6), (-2.5, -12.4), (-9.9, -12.4), (-9.9, -36.9), (11, -28.7), (11.1, -12.4), (4, -12.4), (4, -8.6),
         (11.5, -8.6), (11.5, 12.6), (4.2, 12.6), (4.2, 16.2), (-2.2, 16.2), (-2.2, 12.6)]
    return {'o': [r(o)], 'p': p, 'v': 318, 'g': [
        '#.#.#.#.#.#',
        '###########',
        '#.#.....#.#',
        '#...###...#',
        '#.#.#.#.#.#',
        '#...#.#...#',
        '#.#.###.#.#',
        '#...###...#',
        '#.#.#.#.#.#',
        '#...#.#...#',
        '#####.#####']}
