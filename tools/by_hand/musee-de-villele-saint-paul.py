"""Musée de Villèle, Saint-Gilles-les-Hauts (Saint-Paul, Réunion): the master's house of the Panon-Desbassayns estate,
built in 1788 on the model of the houses of Pondicherry, a museum since 1976.

A near-square block of two storeys under a flat terrace roof behind a low parapet. The east-south-east front, five bays,
looks over the lawn; the opposite front, towards the sea, has a loggia (varangue) of three arches on each floor set into
the block, over a few steps and the terraced garden. From photographs captioned as the museum (france-voyage.com,
petitfute.com, cartedelareunion.fr, guide-reunion.fr: both fronts and a corner) and OpenStreetMap's cadastre outline
(way 146867852, named Maison DesBassayns, 15.4 m by 16.5 m), which Esri World Imagery confirms as the flat roof, with
the lawn and its round bed to the east-south-east. The roof's height (about 8.6 m to the parapet) is read from a
square-on photograph of the lawn front against its mapped width of 15.4 m; the loggia's depth (3 m), its width (9 m)
and the floor level (4.2 m) are estimates from the photographs. The small pedimented tablet over the lawn front is
ornament and left out.
The frame's middle is the house's middle, 52 m north of the record's pin (which lies in the grounds): `along` runs
north-north-east along the fronts, `out` to the east-south-east, towards the lawn.
"""


def draw(h):
    s = h.site(19, -21.055953, 55.263734)
    W, D, T = 7.7, 8.25, 8.6          # half width, half depth, parapet
    lw, ld = 4.5, 3.0                 # loggia: half width, depth
    u = [(-W, D), (W, D), (W, -D), (lw, -D), (lw, -D + ld), (-lw, -D + ld), (-lw, -D), (-W, -D)]
    p = [h.part(s.ring(u), 0, T),
         h.part(s.box(-lw, lw, -D, -D + ld), 0, 0.6),          # the loggia's floor, up a few steps
         h.part(s.box(-lw, lw, -D, -D + ld), 3.9, 4.3),        # the upper loggia's floor
         h.part(s.box(-lw, lw, -D, -D + ld), 7.6, T),          # the wall over the upper arches
         h.part(s.box(-2.2, 2.2, -D - 1.2, -D), 0, 0.3)]       # steps
    for a in (-1.72, 1.27):                                     # two columns between the three arches, on both floors
        p.append(h.part(s.box(a, a + 0.45, -D, -D + 0.45), 0.6, 7.6))
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.box(-W, W, -D, D)], 'p': p, 'v': 289, 'g': mark}
