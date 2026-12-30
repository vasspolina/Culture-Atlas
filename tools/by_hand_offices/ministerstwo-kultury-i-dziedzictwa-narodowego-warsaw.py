"""Pałac Potockich, Krakowskie Przedmieście 15, Warsaw: the Ministry of Culture and National Heritage, with the Kordegarda, the
guardhouse in the gateway of its forecourt.

The plan is OpenStreetMap's (ways 28906706 and 137087771): a palace 70 m wide at the back of a forecourt, a wing 47 m long to
either side of it. Photographs: Wikimedia Commons, "Pałac Potockich w Warszawie", from the street, the forecourt and Ossolińskich
Street; an aerial photograph for the roofs. Two storeys under tiled hipped roofs, higher over the middle and the two ends of the
palace and over the ends of the wings on the street; four columns and a balcony before the door, a gable above; the guardhouse one
storey with a balustrade and a taller middle.
Estimated: all heights, from the photographs' proportions (palace 9.5 m to the eaves, 15.5 m to the ridge). The sculpture is not drawn.
`along` runs north with the street, `out` runs from the palace towards it.
"""


def draw(h):
    s, part, p = h.site(347, 52.242506, 21.013839), h.part, []
    def house(a0, a1, o0, o1, eave, top, shape='hipped', floor=5.0):
        p.append(part(s.box(a0, a1, o0, o1), 0, floor))
        p.append(part(s.box(a0, a1, o0, o1), floor, eave - 0.5))
        p.append(part(s.box(a0 - 0.4, a1 + 0.4, o0 - 0.4, o1 + 0.4), eave - 0.5, eave))
        p.append(part(s.box(a0 - 0.2, a1 + 0.2, o0 - 0.2, o1 + 0.2), eave, top, top - eave, shape))
    # The palace: a long body, its middle and its two ends standing forward under roofs of their own.
    house(-15, 17, -16.2, 2.8, 9.5, 15.0, 'gabled')
    house(-4, 6, -17.0, 3.4, 9.6, 15.8, 'gabled')
    house(-29.4, -14.3, -17.1, 4.5, 9.8, 15.8)
    house(16, 37.6, -16.6, 5.0, 9.8, 15.8)
    # The gable over the door, facing the forecourt, and the porch.
    p.append([[s.box(-3.9, 6.1, -2, 3.8)], 9.6, 12.4, 2.8, 'gabled', None, 1])
    for a in (-3.0, -0.4, 2.4, 5.0):
        p.append(part(s.circle(a, 6.9, 0.45, 10), 0.6, 4.6))
    p.append(part(s.box(-3.8, 5.8, 3.4, 7.7), 0, 0.6))
    p.append(part(s.box(-3.8, 5.8, 3.4, 7.7), 4.6, 5.2))
    # The wings along the forecourt and their taller ends on the street.
    house(-32.3, -21.9, 4.5, 21, 8.8, 12.8, 'gabled')
    house(-32.4, -21.3, 21, 42.3, 9.2, 13.4)
    house(-32.3, -21.9, 41.0, 53.4, 8.8, 12.8, 'gabled')
    house(-32.6, -21.0, 52.5, 64.3, 10.4, 15.6)
    house(22.7, 32.6, 5.0, 31.8, 8.8, 12.8, 'gabled')
    house(22.3, 32.2, 31.8, 51.2, 9.2, 13.4)
    house(21.0, 31.6, 51.2, 62.1, 10.4, 15.6)
    # Chimneys along the palace's ridge.
    for a in (-22, -9, 11, 26.5):
        p.append(part(s.box(a - 0.9, a + 0.9, -7.6, -6.4), 12, 17.0))
    # The Kordegarda and the gate piers beside it.
    p.append(part(s.box(-9.2, 9.0, 57.6, 65.6), 0, 5.4))
    p.append(part(s.box(-9.6, 9.4, 57.2, 66.0), 5.4, 5.9))
    p.append([[s.box(-9.2, 9.0, 57.6, 65.6), s.box(-8.6, 8.4, 58.2, 65.0)], 5.9, 6.8, 0, '', None, 0])
    p.append(part(s.box(-3.4, 3.2, 59, 66.4), 0, 6.9))
    for a in (-19.6, -15.8, -11.6, 11.4, 15.6, 19.4):
        p.append(part(s.box(a - 0.6, a + 0.6, 61.4, 62.6), 0, 5.0))
    ends = s.ring([(-9.2, 57.6), (9.0, 57.6), (9.0, 65.6), (-9.2, 65.6)])
    mark = ['....#.#....',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': (h.mapped['o'] if h.mapped else [s.box(-32.6, 38, -17, 5)]) + [ends], 'p': p, 'v': 262, 'g': mark}
