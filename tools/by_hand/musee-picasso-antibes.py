"""Musée Picasso, Antibes: the Château Grimaldi on the sea rampart of the old town, a medieval bishop's and lords' castle
rebuilt in the 15th and 16th centuries round a small court and a square Romanesque tower. Bought by the town for a museum in 1925; Picasso
worked in it in 1946.

Sources: the outline mapped in OpenStreetMap (way 68051130, which takes in the sculpture terrace); wall lines inside it
and all heights measured in the national laser survey of France (IGN LiDAR HD, surface model at 0.5 m); IGN aerial
photography; photographs on Wikimedia Commons of the castle from the rampart road to the north-east and of the terrace.

Heights are above the rampart road at the north-east corner (12.5 m above the sea). Measured: the terrace and the court
8.7 m, the north block 19 to 23.3 m under one roof slope, the west wing 18 to 20.6 m, the south block 20 to 23 m, the
tower 32.1 m. Estimated: the splay of the terrace's corner bastion, from the photograph. The square on the west and north
lies 3 to 5 m above the datum, so the walls there show less of their height than is drawn. The timber screen of the
entrance ramp, the garden planting and the ruined piece of wall on the terrace are left out.

`along` runs toward the sea (bearing 115.5, with the north wall); `out` runs south-south-west along the rampart.
"""


def draw(h):
    s = h.site(115.5)
    p = []
    # The terrace on the rampart, with the bastion at its north-east corner standing out in three steps.
    terrace = [(-14.7, -7.6), (6.0, -7.6), (6.0, -10.8), (12.6, -10.9), (18.2, -9.8), (18.7, -2.9), (16.5, -2.6), (13.1, 28.9),
               (5.2, 30.0), (-3.0, 30.4), (-14.0, 30.0)]
    p.append(h.part(s.ring(terrace), 0, 8.7))
    p.append(h.part(s.ring([(12.0, -11.8), (19.6, -10.8), (20.2, -2.2), (16.5, -1.6), (12.0, -6)]), 0, 3.2))
    p.append(h.part(s.ring([(12.3, -11.3), (18.9, -10.3), (19.5, -2.5), (16.5, -2.1), (12.3, -6)]), 0, 6.4))
    p.append(h.part(s.ring([(12.6, -10.9), (18.2, -9.8), (18.7, -2.9), (15.5, -2.6), (12.6, -5)]), 0, 9.8))
    # The north block: one slope, high toward the court. Its raised corner on the square.
    q = h.part(s.box(-11.2, 7.0, -8.0, 2.0), 0, 23.3, 4.3, 'skillion')
    q[5] = 25.5
    p.append(q)
    p.append(h.part(s.box(-14.8, -11.2, -8.0, 1.8), 0, 22.8, 0.8, 'hipped'))
    # The gallery on the north side of the court, the west wing, the low block on the south side of the court.
    p.append(h.part(s.box(-14.4, 7.6, 2.0, 5.4), 0, 19.6))
    p.append(h.part(s.box(-14.6, -4.3, 2.0, 19.8), 0, 20.6, 2.5, 'gabled'))
    p.append(h.part(s.box(-5.0, 2.3, 14.8, 19.8), 0, 18.4))
    # The south block, its ridge square to the sea.
    p.append(h.part(s.box(-14.8, 2.4, 19.6, 30.8), 0, 23.0, 3.0, 'gabled'))
    # The tower.
    p.append(h.part(s.box(0.2, 6.9, 5.9, 13.4), 0, 32.1))
    # Its mark: the castle from the north-east, the tower behind the block and the rampart under them.
    mark = ['...###.....',
            '...###.....',
            '...###.....',
            '...######..',
            '...########',
            '...##.#.#.#',
            '...########',
            '#####.#.#.#',
            '###########',
            '#######....',
            '#######....']
    # From the rampart road, looking south-west.
    return {'o': [s.ring(terrace)], 'p': p, 'v': 235, 'g': mark}
