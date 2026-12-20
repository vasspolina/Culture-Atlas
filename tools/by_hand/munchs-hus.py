"""Munchs hus (Nygårdsgrunn), Edvard Munchs gate 25, Åsgårdstrand.

A fisherman's cottage documented back to 1830, bought by Edvard Munch in 1898 and a museum since 1947; beside it the
studio he had built on the plot, demolished and later rebuilt as it was (no.wikipedia, Riksantikvaren). Protected 2013.

Sources: OpenStreetMap ways 581866492 (the house, heritage, at the museum's node) and 619380835 (the studio, operator
Vestfold museene), whose outlines are kept as they are; the Wikimedia Commons photograph "Edvard Munch's house.jpg"
(2005), which shows the house's long side: one storey of vertical boarding on a stone base about 0.9 m high, a steep
tiled gable roof with a loft window in the gable end, a brick chimney behind the ridge and an open veranda with steps.
No dimensions are published: the plan (about 10.5 by 6.2 m for the house, 7.8 by 5.8 m for the studio) comes from
the mapped outlines; every height is estimated from the photograph (house eave 4.0 m, ridge 6.9 m, chimney 8.0 m;
veranda 2.4 m). The studio is drawn as a plain one-storey gabled building (eave 3.0 m, ridge 5.2 m), estimated: no
photograph of it was seen.

`along` runs with the house's long axis (bearing 336, towards the north-north-west); `out` runs to its right, east,
down the slope towards the Oslofjord.
"""


def draw(h):
    s = h.site(336.4)
    # the house's main block: four corners of the mapped outline
    body = [[10.4672998, 59.3520592], [10.4674007, 59.3520819], [10.4673262, 59.3521682], [10.467226, 59.3521457]]
    house = body + [body[0]]
    # the small projection on its west long side (the veranda) as mapped
    veranda = [[10.4672663, 59.352099], [10.4672527, 59.352096], [10.4672682, 59.3520781], [10.467281, 59.352081],
               [10.4672663, 59.352099]]
    outline = [[10.4672663, 59.352099], [10.4672527, 59.352096], [10.4672682, 59.3520781], [10.467281, 59.352081],
               [10.4672998, 59.3520592], [10.4674007, 59.3520819], [10.4673262, 59.3521682], [10.467226, 59.3521457],
               [10.4672663, 59.352099]]
    studio = [[10.467484, 59.352057], [10.467525, 59.352027], [10.467638, 59.352067], [10.467579, 59.35211],
              [10.467484, 59.352057]]
    studio_ring = [[10.467525, 59.352027], [10.467638, 59.352067], [10.467579, 59.35211], [10.467467, 59.352069],
                   [10.467525, 59.352027]]
    # chimney: just behind the ridge, about a third of the way along from the south end
    a = [s.of(p) for p in body]
    a0, a1 = min(p[0] for p in a), max(p[0] for p in a)
    o0, o1 = min(p[1] for p in a), max(p[1] for p in a)
    ca, co = a0 + (a1 - a0) * 0.45, (o0 + o1) / 2 + 0.6
    parts = [
        h.part(house, 0, 6.9, 2.9, 'gabled'),
        h.part(veranda, 0, 2.4),
        h.part(s.box(ca - 0.35, ca + 0.35, co - 0.35, co + 0.35), 5.0, 8.0),
        h.part(studio_ring, 0, 5.2, 2.2, 'gabled'),
    ]
    return {
        'o': [outline, studio],
        'p': parts,
        'v': 66,
        'g': [
            '...........',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '...........',
        ],
    }
