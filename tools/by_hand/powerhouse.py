"""Powerhouse Parramatta, 34 Phillip Street on the Parramatta River (Moreau Kusunoki with Genton, 2019 to 2026; opened
November 2026).

Two blocks wrapped in a white steel lattice exoskeleton, joined by bridges across a narrow slot: a tall West building on
the river and a lower, broader East building on Phillip Street and Church Street, with a rooftop garden and pavilion
reached by a bridge from the West building. Sources: OpenStreetMap's outline and parts (way 907626857 and its three
building parts; kept here as they map, since they fit the roofs on the Esri aerial within a metre or two), the aerial
itself, and photographs: a long telephoto view from the north-east across the river, with both blocks side by side
(Powerhouse topping-out story), Iwan Baan's and Rory Gardiner's views (designboom), and construction views of the slot
and its bridges.

Published: the West building's full height, 75 m (NSW Government and Powerhouse, topping out on 30 May 2025; RL 82.35
in the planning modification). Estimated from the telephoto view: the East building's height, 50 m (between about 46 and
56 m depending on how much of the base the riverbank trees hide; OpenStreetMap's 8 levels at 3.2 m gave 25.6 m, too
low); the lattice's horizontal bands (the tall V legs at the ground, a tier of X's, a tall tier of diagonals and an open
roof frame on the West building; V legs, an X tier and a top band on the East); the pavilion and plant on the East roof
(from the aerial); the bridges' levels (one low, one at the East roof). The lattice stands about a metre outside the
glass: the cores are set in and the bands run to the outline.

`along` runs east-south-east along the East building's long side (bearing 107.5), `out` south-south-west, away from the
river; the West building lies from along = -41 to -5 and out = -58 to 7, the East from along = 1 to 82 and out = -8 to 37,
the slot between them at along = -5 to 1.
"""


def draw(h):
    s = h.site(107.5, -33.81222, 151.00592)
    part = h.part
    p = []
    west = [(-41.2, 6.9), (-4.6, 6.7), (-4.9, -58.3), (-41.3, -58.2)]
    east = [(0.7, 37.1), (0.8, -7.6), (82.0, -7.5), (82.0, 29.6), (78.6, 29.6), (78.6, 37.1)]

    # The West building: the glazed core inside the lattice, the lattice's bands, and the open roof frame at 75 m.
    p.append(part(s.ring([(-40.2, 5.8), (-5.8, 5.8), (-5.8, -57.2), (-40.2, -57.2)]), 0, 74.0))
    for z in (31.5, 42.5, 69.5):
        p.append(part(s.ring(west), z, z + 0.9))
    p.append(part(s.ring(west), 74.0, 75.0))

    # The East building: core, bands at the head of the V legs and of the X tier, and the top band at 50 m.
    p.append(part(s.ring([(1.9, 35.9), (1.9, -6.4), (80.8, -6.4), (80.8, 28.4), (77.4, 28.4), (77.4, 35.9)]), 0, 49.0))
    for z in (24.5, 36.5):
        p.append(part(s.ring(east), z, z + 0.9))
    p.append(part(s.ring(east), 49.0, 50.0))
    # On its roof: the pavilion at the west end (solar panels on its roof), the garden east of it, a plant room.
    p.append(part(s.box(3, 27, 5, 22), 50.0, 55.0))
    p.append(part(s.box(54, 70, 12, 22), 50.0, 54.0))

    # The slot: a bridge low down and the rooftop bridge from the West building to the East roof.
    p.append(part(s.box(-5.2, 1.3, -6.5, 5.5), 20.0, 26.0))
    p.append(part(s.box(-5.2, 1.3, -6.5, 5.5), 46.0, 50.0))

    outline = [(-4.9, -58.3), (-41.3, -58.2), (-41.2, 6.9), (0.7, 6.7), (0.7, 37.1), (78.6, 37.1), (78.6, 29.6),
               (82.0, 29.6), (82.0, -7.5), (-4.6, -7.6)]
    # Its mark: the two lattice blocks as seen from across the river, the tall West building to the right.
    mark = ['......#####',
            '......#.#.#',
            '......##.##',
            '......#.#.#',
            '#####.#####',
            '#.#.#.#.#.#',
            '##.##.##.##',
            '#.#.#.#.#.#',
            '#####.#####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the north-east across the river, as in the telephoto view: the camera looks south-west.
    return {'o': [s.ring(outline)], 'p': p, 'v': 215, 'g': mark}
