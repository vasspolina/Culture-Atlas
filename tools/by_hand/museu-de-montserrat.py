"""Museu de Montserrat, at the monastery of Montserrat: rooms under the monastery squares that Josep Puig i Cadafalch laid out in 1929,
with one long low front to the main square, renewed in 2004.

Only that front stands above ground, so only the front is drawn: a single storey let into the bank at the back of the square, with a deep
doorway near its left end, a row of wide windows between white piers, and a thin slab that juts out over all of it. The road and terrace in front
of the pink guest building run over its roof behind a planted parapet.

Sources: the museum's page and photograph in the Generalitat's museum guide (visitmuseum.gencat.cat), the heritage record of the squares
(patrimonicultural.diba.cat), the national aerial, the cadastre, OpenStreetMap and the Catalan lidar of 2021-23. Measured by lidar, above
the square at the door (717.4 m above the sea): terrace on the roof 4.3 m, parapet 4.9. The aerial gives the length, 36.5 m. Read from the photograph:
height of the slab, places of the door, windows and piers. Estimated: depth of the doorway and how far the slab juts. The square climbs 1.6 m from
the door to the right-hand end; the ground is drawn flat. Left out: the rooms under the square, which do not show, and the guest buildings behind.

Frame: h.site(45) at 41.5929, 1.8361: `along` runs north-east, `out` south-east, in metres.
"""


def draw(h):
    s = h.site(45, 41.5929, 1.8361)
    P, r, x = h.part, s.ring, s.box
    p = [
        P(x(-14.5, 20, 0, 4.6), 0, 4.3),                                        # the storey, with the terrace on its roof
        P(x(-14.5, -8.4, 4.6, 7.2), 0, 3.6),                                    # blank wall left of the door
        P(r([(-4.3, 4.6), (22, 4.6), (22, 6.5), (-1.9, 6.5), (-1.9, 7.2), (-4.3, 7.2)]), 0, 3.6),     # name panel and windows
        P(r([(-14.5, 4.6), (20, 4.6), (22, 5.6), (22, 8.3), (-14.5, 8.3)]), 3.6, 3.9),      # the slab
        P(x(-14.5, 21.6, 5.8, 7.4), 3.9, 4.9),                                  # planted parapet
        P(x(-14.5, 20, 4.6, 5.8), 3.9, 4.3),
    ]
    for a in (2.3, 6.9, 11.3, 15.7):                                            # white piers between the windows
        p.append(P(x(a - .25, a + .25, 6.5, 7.2), 0, 3.6))
    p.append(P(x(20, 22, 6.5, 7.2), 0, 3.6))
    o = [(-14.5, 0), (20, 0), (20, 4.6), (22, 5.6), (22, 8.3), (-14.5, 8.3)]
    return {'o': [r(o)], 'p': p, 'v': 325, 'g': [
        '...........',
        '...........',
        '.#########.',
        '###########',
        '...........',
        '##..#######',
        '##..#.#.#.#',
        '##..#.#.#.#',
        '##..#######',
        '...........',
        '...........']}
