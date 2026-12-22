"""Casco Art Institute, Utrecht: the former school on the west side of the Abraham Dolehof, Lange Nieuwstraat 7.

The record is an organisation; by the organisation rule it is drawn as the building it occupies. Casco has been at
Lange Nieuwstraat 7 since 2014 (Wikipedia; casco.art/visit), sharing the building with FOTODOK. The address stands for
a long, narrow building inside the block, between the backs of the Oudegracht houses and the Dolehof garden: the
former school (once part of the St Ursula convent founded by Abraham Dole in 1412; DUIC notes the convent vaults under
the school on the Oudegracht side). BAG pand 0344100000008624 (OpenStreetMap way 262751138) holds the address point
of Lange Nieuwstraat 7 and of FOTODOK; BAG gives 1412 as its original building year.

Sources: OpenStreetMap way 262751138, kept as the outline; 3DBAG (AHN5, 2023) for that pand: ground 3.84 m NAP, eaves
about 10.6 m NAP, a flat roof top at 13.7 m NAP, 343 m2 ground area; its LoD2.2 roof shows steep slopes on all four
sides round a flat strip about 4.4 m wide; PDOK aerial photograph (2024): dark flat top with skylights, grey slate
slopes, hipped ends, a row of small dormers on the garden (east) side. Ground photographs on Wikimedia Commons show
the garden but not this building clearly. Published (3DBAG): eaves 6.8 m and top 9.9 m above the ground, the footprint.
Estimated: the dormers (five, about 1.6 m wide, from the aerial photograph).

Frame: the site sits at the south-east corner of the outline; `along` runs north-north-west (bearing 339.4) up the
garden side, `out` runs east-north-east, so the building lies at out -9 to 0, along 0 to 41.
"""

LAT, LON = 52.087985, 5.122218   # south-east corner


def draw(h):
    s = h.site(339.4, LAT, LON)
    P = h.part
    o = [[[5.122095, 52.087958], [5.122068, 52.087999], [5.122027, 52.088065], [5.121995, 52.088115],
          [5.121955, 52.088177], [5.121937, 52.088206], [5.121919, 52.088239], [5.121885, 52.088301],
          [5.12197, 52.088321], [5.121968, 52.088324], [5.121996, 52.088331], [5.122014, 52.088301],
          [5.122047, 52.088258], [5.122085, 52.0882], [5.122116, 52.088145], [5.12215, 52.088091],
          [5.122182, 52.08804], [5.122218, 52.087985], [5.122145, 52.087968], [5.122095, 52.087958]]]
    parts = [
        # the long body under its slate mansard: eaves 6.8 m, flat top 9.9 m (3DBAG)
        P(s.ring([(0, 0), (41, -0.7), (41, -9), (0, -9)]), 0, 9.9, 3.1, 'mansard'),
    ]
    # small dormers on the garden slope
    for a in (8, 15, 22, 29, 35):
        parts.append(P(s.box(a - 0.8, a + 0.8, -2.2, -0.6), 6.4, 8.6, 0.8, 'gabled'))
    g = ['...........',
         '...........',
         '...........',
         '..#######..',
         '.#.#.#.#.#.',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '...........',
         '...........']
    return {'o': o, 'p': parts, 'v': 249, 'g': g}
