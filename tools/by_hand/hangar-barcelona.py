"""Hangar.org, Carrer d'Emília Coranty 16 (formerly Passatge Marquès de Santa Isabel 40), Can Ricart, Poblenou,
Barcelona. Can Ricart is the textile works of 1853 by Josep Oriol i Bernadet and Josep Fontserè i Mestres; Hangar's
halls were adapted by Yaiza Terré and Arantxa Manrique (competition 2008, first phase finished 2011, the second phase
since completed).

The record is an organisation, so only what Hangar uses as its own is drawn: one row of three industrial buildings on
the north-east side of the inner passage, and the former guard's house at its south-east end, now Hangar's artists'
residence. The rest of Can Ricart (the long two-storey ranges, the chimney, the University of Barcelona's halls) is not
Hangar's and is not drawn. From north-west to south-east: the two-storey hall with five pitched roofs side by side,
their ridges running back from the passage, each ending in a small pediment over the cornice; a narrow flat-roofed
link; two single-storey halls, each under one pitched roof with a round window in its gable (the side Hangar is shown
from); then, apart, the two-storey guard's house under a hipped roof.

Sources: OpenStreetMap way 512071908 "Hangar" (wikidata Q11925190, one block of 69 x 23.6 m, two levels) and way
643432631 (the guard's house, 9.8 x 6.6 m); the architects' site plan, general plan, passage elevation and longitudinal
section as published by Metalocus (2013), which give a row 69 m long that matches the OpenStreetMap block, and a
photograph there of the hall gable with the oculus. Measured from those drawings at their 10 m scale bars (estimates,
about +-0.5 m): the two-storey hall 34.8 m along the passage and 23 m deep, cornice about 11.1 m, pediment and ridge
tops about 12.2 m, five roofs of 7 m each; the link 3 m wide and about 8.8 m high; the halls 15.2 and 15.4 m wide and
22.3 m deep, eaves about 6.4 m, ridges about 9.4 m; the guard's house eaves about 7.8 m, roof top about 9.2 m.
Published: 2,600 m2 in all (Barcelona City Council); the expansion's 828.84 m2 (Metalocus).

Frame: h.site(128.6) at the block's west corner (OpenStreetMap): `along` runs south-east down the passage front, `out`
runs south-west, so the buildings lie at negative `out`, the passage front at out 0. Metres.
"""

LAT, LON = 41.4087598, 2.1990268
BEARING = 128.6


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p, o = [], []
    D = -23.6                                   # back wall of the block (OpenStreetMap)
    # The two-storey hall: walls to the cornice, five pitched roofs side by side, ridges running back from the passage.
    p.append(part(s.box(0, 34.8, D, 0), 0, 11.1))
    for i in range(5):
        a0 = 34.8 * i / 5
        p.append(part(s.box(a0, a0 + 6.96, D, 0), 11.1, 12.2, 1.1, 'gabled'))
    # The narrow link between the hall and the two single-storey halls.
    p.append(part(s.box(34.8, 37.9, D + 1.0, 0), 0, 8.8))
    # The two single-storey halls, each under one pitched roof whose gable (with its round window) faces the passage.
    for a0, a1 in ((37.9, 53.4), (53.6, 69.0)):
        p.append(part(s.box(a0, a1, D + 0.8, 0), 0, 6.4))
        p.append(part(s.box(a0, a1, D + 0.8, 0), 6.4, 9.4, 3.0, 'gabled'))
    o.append(s.box(0, 69.0, D, 0))
    # The former guard's house, now the artists' residence: two storeys under a hipped roof (way 643432631).
    gh = s.box(71.4, 81.2, -6.7, 0)
    p.append(part(gh, 0, 7.8))
    p.append(part(gh, 7.8, 9.2, 1.4, 'hipped'))
    o.append(gh)
    # The hall gable on the passage: the pitched roof, the round window, the blind arches below.
    mark = ['.....#.....',
            '...#####...',
            '..##...##..',
            '.###...###.',
            '#####.#####',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the passage, looking north-east at the gabled fronts.
    return {'o': o, 'p': p, 'v': round((BEARING - 90) % 360), 'g': mark}
