"""Fondation Donwahi (Charles Donwahi Foundation for Contemporary Art), Boulevard Latrille, Deux Plateaux, Cocody, Abidjan.

The Donwahi family's home, turned into the foundation's galleries, residency and lounge from 2008 on. A guide describes
the compound as three villas and two apartments with carmine walls seen from Boulevard Latrille; no architect or date of
the houses is published. OpenStreetMap maps only the walled plot (way 399999415, named for the foundation), no building
inside it, so the plan here is my own.

Sources: Google satellite imagery (it lines up with the OpenStreetMap streets and neighbouring buildings), which shows
two dark-roofed houses on the plot with a planted court between them; a drone photograph from the boulevard side (east,
looking west) showing both: red walls on a stone ground storey with garages, steep dark gabled roofs, the south house
with its gable to the boulevard and a red-roofed annex in front of it, the north house with a flat-roofed bay and
balcony facing the court; a ground photograph of the steep gable and red walls. No dimension is published: plan sizes
are measured off the imagery (about 0.15 m a pixel, under tree cover, so +/- 1 to 2 m); heights are estimated from the
photographs (two storeys of about 3 m, roofs near 50 degrees), eaves about 6 m, ridges 11 to 13 m.

Frame: `along` runs north from the pin, `out` east, towards the boulevard. The pin stands in the court between the
two houses. The south house is laid on its own frame along its ridge, bearing 108 (WNW to ESE).
"""


def draw(h):
    s = h.site(0)
    part = h.part
    parts = [
        # north house: the main block, ridge north to south
        part(s.box(0.5, 13.5, -21.0, -6.0), 0, 12.5, 6.5, 'gabled'),
        # its west wing, running south to meet the south house, ridge east to west
        part(s.box(-9.0, 1.0, -21.0, -9.0), 0, 11.0, 5.0, 'gabled'),
        # the flat-roofed two-storey bay with the balcony, on the court
        part(s.box(5.0, 13.0, -6.5, 3.0), 0, 6.8),
        # the red-roofed annex over the garages, in front of the south house
        part(s.box(-11.3, -5.0, 3.0, 10.5), 0, 4.2),
    ]
    # south house: long block on its own frame, gable end to the boulevard
    c = s.at(-14.8, -1.2)
    t = h.site(108, c[1], c[0])
    parts += [
        part(t.box(-12.4, 12.4, -5.0, 5.0), 0, 13.0, 7.0, 'gabled'),
    ]
    o = [
        s.ring([(13.5, -21.0), (13.5, 3.0), (5.0, 3.0), (5.0, -6.0), (1.0, -6.0), (1.0, -9.0), (-9.0, -9.0), (-9.0, -21.0)]),
        t.box(-12.4, 12.4, -5.0, 5.0),
        s.box(-11.3, -5.0, 3.0, 10.5),
    ]
    g = [
        '..#.....#..',
        '.#.#...#.#.',
        '#...#.#...#',
        '#####.#####',
        '#.#.#.#.#.#',
        '#...#.#...#',
        '#####.#####',
    ]
    return {'o': o, 'p': parts, 'v': 265, 'g': g}
