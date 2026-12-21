"""Taller Experimental de Grafica de La Habana: Callejon del Chorro 62, the building that closes the end of the short
cul-de-sac running west off the south-west corner of the Plaza de la Catedral, Old Havana. A former warehouse, the
print workshop's home since the 1990s: one tall storey behind a pink front of three bays (an arched door either side
of a wide central doorway under three small transom lights) with a cornice and a curved, scrolled parapet in the
middle topped by urns; inside, one long hall of presses with a gallery on columns round it and high windows.

Sources: the record (OnCuba 2022, EcuRed: former warehouse, Callejon del Chorro 62, room for more than ten presses);
OpenStreetMap node 3164315479 ("Taller Experimental de Grafica", Callejon del Chorro), on which the pin sits, and way
39328024 (building, no name or height), the block that closes the alley end, whose outline is kept as the footprint;
the alley itself (way 36978156) ends at the middle of its east front, and the buildings either side (Dona Eutimia and
Paladar Victor at no. 60 on the north side) meet its two front corners; two Wikimedia Commons photographs: "Cuba. La
Havane 38" (the front, door number 62, the sign, the parapet and urns, a lower neighbour on its left) and "La
Havane-Taller experimental de grafica" (the hall: a gallery round two sides, slender columns, high clerestory glazing);
and Esri aerial imagery (coarse here), which shows a long roof running back from the alley with linear ridges along it.
Published: the address, the warehouse, one hall with presses. From the outline: the 12 m front, the 33 m depth, the
narrow strip on the north side. Estimated: the cornice at 7.5 m and the parapet crest at 9.2 m (scaled from the front
photograph against the doorway, about 4 m), the raised clerestory to 8.8 m, the north strip at 6.5 m.
`along` runs south-south-east across the front (bearing 151.1) from its north corner, `out` west-south-west into the
building, away from the alley. The pin (along 3.9, out 2.0) is just inside the front.
"""


def draw(h):
    s = h.site(151.1, 23.1405144, -82.3521355)
    part = h.part
    box = s.box
    ring = s.ring

    o = [ring([(0, 0), (12.0, 0), (11.9, 13.9), (11.7, 33.3), (1.2, 32.1), (-3.9, 31.5), (-3.3, 22.5),
               (-2.6, 11.3), (-6.7, 11.2), (-6.6, -0.3)])]

    p = []
    # The hall, front to back: walls to the cornice line, a flat roof.
    p.append(part(ring([(0, 0), (12.0, 0), (11.9, 13.9), (11.7, 33.3), (1.2, 32.1), (0, 32.0)]), 0, 7.5, 0, 'flat'))
    # The raised clerestory down the middle of the hall, low gabled.
    p.append(part(box(3.5, 8.5, 5, 29), 7.5, 8.8, 0.8, 'gabled'))
    # The north strip beside the hall, lower.
    p.append(part(ring([(-6.6, -0.3), (0, 0), (0, 32.0), (-3.9, 31.5), (-3.3, 22.5), (-2.6, 11.3), (-6.7, 11.2)]),
                  0, 6.5, 0, 'flat'))
    # The front's parapet: a low band over the cornice and the curved middle rising in steps to its crest.
    p.append(part(box(0, 12.0, 0, 0.6), 7.5, 8.0))
    p.append(part(box(2.8, 9.2, 0, 0.6), 8.0, 8.5))
    p.append(part(box(3.8, 8.2, 0, 0.6), 8.5, 8.9))
    p.append(part(box(4.8, 7.2, 0, 0.6), 8.9, 9.2))
    # Urns on the parapet: at the crest and over the two ends.
    for a in (0.5, 6.0, 11.5):
        p.append(part(s.circle(a, 0.3, 0.3, 12), 9.2 if a == 6.0 else 8.0, 9.8 if a == 6.0 else 8.6, 0.3, 'dome'))

    g = ['...........',
         '.....#.....',
         '....###....',
         '..#######..',
         '.#########.',
         '###########',
         '#.##...##.#',
         '#.#.....#.#',
         '#.#.....#.#',
         '#.#.....#.#',
         '###########']
    return {'o': o, 'p': p, 'v': 241, 'g': g}
