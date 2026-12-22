"""Museo de la Ciudad de Mexico: the Palacio de los Condes de Santiago de Calimaya, Avenida Jose Maria Pino Suarez 30 at
the corner of Republica de El Salvador (rebuilt 1776 to 1779 by Francisco Antonio de Guerrero y Torres on the site of
the family's sixteenth-century house; a museum of the city since 1964).

A two-storey colonial palace with no entresol and two courtyards, as Spanish Wikipedia describes it: a tezontle front
of seven bays on Pino Suarez with stone frames, a raised stone portal in the middle crowned by a scrolled crest, finials
standing on the cornice above the piers, and flat roofs behind a parapet. The main patio, with two storeys of arcades,
lies behind the portal; the second patio lies behind it, towards the back of the plot on El Salvador. The front was
read from a frontal photograph (Wikimedia Commons, "Museo de la Ciudad de Mexico fachada. Fotografia Viviana Martinez
2017.jpg"); the main patio fountain photograph (Commons, "... 2013-10-16, DD 124.JPG") confirms the two-storey court.

OpenStreetMap's outline (way 217324707, named and tagged with the museum's Wikidata item) is a near rectangle of
41.5 m on Pino Suarez by 66 m on El Salvador; it is kept. The building north of it (Pino Suarez 28) is a neighbour,
as the photograph shows. Estimated from the photograph, scaled by the 41 m front: cornice 12.2 m, finials 13.2 m, the
portal crest 14.8 m. Estimated, as nothing published gives them: the court sizes and places (main patio about 19 by
15 m on the portal's axis, second patio about 17 by 13 m), the inner ranges at 11.5 m and the back range at 10 m.

`along` runs north-north-east (bearing 8.1) up the Pino Suarez front from the corner with El Salvador; `out` runs
east, into the block, along El Salvador. The pin stands in the middle of the building (along 21, out 33).
"""

FRONT = 12.2     # cornice of the Pino Suarez front
INNER = 11.5     # ranges round the patios
BACK = 10.0      # the back range


def draw(h):
    s = h.site(8.1, 19.4291238, -99.1324725)    # the corner of Pino Suarez and El Salvador
    P = h.part
    o = [[[-99.1324165, 19.4294887], [-99.1324725, 19.4291238], [-99.1318474, 19.4290376], [-99.1317966, 19.4294093],
          [-99.1320265, 19.4294418], [-99.1323413, 19.4294863], [-99.1323427, 19.4294777], [-99.1324165, 19.4294887]]]
    N = 41.3                                    # north wall
    p = [
        P(s.box(0, N, 0, 10), 0, FRONT),                         # the front range on Pino Suarez
        P(s.box(0, 11, 10, 66), 0, INNER),                      # south range on El Salvador
        P(s.box(30, N, 10, 66), 0, INNER),                       # north range
        P(s.box(11, 30, 25, 33), 0, INNER),                      # range between the patios
        P(s.box(11, 30, 46, 66), 0, BACK),                       # back range, behind the second patio
        # the portal: raised stone frame and its scrolled crest
        P(s.box(17.6, 23.4, -0.4, 1.5), 0, FRONT + 0.6),
        P(s.box(18.4, 22.6, -0.2, 1.2), FRONT + 0.6, 14.0),
        P(s.box(19.4, 21.6, -0.1, 1.0), 14.0, 14.8, 0.8, 'pyramidal'),
        # parapet along the front
        P(s.box(0, N, 0, 0.6), FRONT, FRONT + 0.4),
    ]
    for a in (1.2, 7.0, 13.2, 27.8, 34.0, 40.1):                 # finials over the piers
        p.append(P(s.box(a - 0.5, a + 0.5, 0.1, 0.9), FRONT, 13.2, 0.4, 'pyramidal'))
    return {
        'o': o,
        'p': p,
        'v': 98,
        'g': [
            '.....#.....',
            '....###....',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
        ],
    }
