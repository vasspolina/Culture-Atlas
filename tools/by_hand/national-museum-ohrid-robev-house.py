"""National Museum in Ohrid, the Robev house: a great town house rebuilt in 1863 and 1864, its white storeys stepping out over a stone
base, with a further storey standing above the roof in the middle.

Two wings share the front on the street: the west one is deeper, the east one shorter; the raised storey stands over the join, with
two bays that step forward from the second floor up to its eaves. The lower house on the east (no. 72) is another institution.

Measured: the west wing and the direction of the front from OpenStreetMap (way 953825723); the raised storey, the east end and the roof
forms from a drone picture taken straight above, scaled on that wing. It puts the east end 2 m beyond OpenStreetMap's line.
Solved from five photographs of the front together (a visitor beside the door 1.7 m tall): top of the stone base 5.1 m, second floor
9 m, eaves 13.1 m, eaves of the raised storey 16.6 m. The proportions are firm, the scale is good to about 8 per cent.
Estimated: the slope of the roofs (22 degrees) and the step of the white wall over the stone (0.3 m). The street front is level zero; the ground behind stands higher.
`along` runs along the front from its west end to its east end, `out` to the street, south.
"""


def draw(h):
    s = h.site(98.4, 41.112319, 20.795976)
    part = h.part
    E, Z1, Z2, EV, TOP = 22.4, 5.1, 9.0, 13.1, 16.6
    P, e = 0.65, 0.5
    west = [(0, -13.7), (10.5, -13.7), (10.5, 0), (0, 0)]
    east = [(10.5, -11.6), (E, -11.6), (E, 0), (10.5, 0)]
    p = [part(s.ring([(0, -13.7), (10.5, -13.7), (10.5, -11.6), (E, -11.6), (E, -0.3), (0, -0.3)]), 0, Z1)]    # the stone base
    p += [part(s.ring(west), Z1, EV), part(s.ring(east), Z1, EV)]
    p.append(part(s.box(-e, 10.5, -13.7 - e, e), EV, EV + 2.3, 2.2, 'hipped'))
    p.append(part(s.box(6.5, E + e, -11.6 - e, e), EV, EV + 2.5, 2.4, 'hipped'))
    # The raised storey and its two bays, which begin on the second floor.
    p.append(part(s.box(6.9, 16.4, -6.4, 0), EV, TOP))
    for a0, a1 in ((6.9, 9.7), (12.9, 16.4)):
        p.append(part(s.box(a0, a1, 0, P), Z2 + 0.6, TOP))
    p.append(part(s.box(6.9 - e, 16.4 + e, -6.4 - e, P + e), TOP, 18.4, 1.65, 'hipped'))
    ring = s.ring([(0, -13.7), (10.5, -13.7), (10.5, -11.6), (E, -11.6), (E, 0), (0, 0)])
    mark = ['...######..',
            '...#.##.#..',
            '...######..',
            '###########',
            '#.##.##.#.#',
            '###########',
            '#.#.##.##.#',
            '###########',
            '#####..####',
            '#####..####']
    # From the south-east, up from the street, as in most photographs.
    return {'o': [ring], 'p': p, 'v': 330, 'g': mark}
