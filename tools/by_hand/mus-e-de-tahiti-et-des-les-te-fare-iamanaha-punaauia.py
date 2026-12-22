"""Musée de Tahiti et des Îles, Te Fare Iamanaha, Pointe des Pêcheurs, Punaauia: the new exhibition hall (Pierre-Jean
Picart, architect, with scenography by Studio Adrien Gardère, who won the competition in 2016; opened 4 March 2023).

The museum, opened in 1975-77, is a group of low halls on the shore. The record's building is the 2023 hall: one
open exhibition space of 1,400 m2 (published, Wikipedia and Studio Gardère) in a long, flat-roofed box clad in steel
panels, with rough tree-trunk posts set along its long sides. It stands on short piers above a dark plinth, under a
thin overhanging roof. A covered walkway on slender white columns runs along its west and south sides and on south,
past the older red-roofed halls, toward the entrance. The 1970s halls (gabled red roofs round a courtyard to the
south-west, an octagonal hall to the south) are not drawn.

Sources: Esri World Imagery aerial at zoom 19, where the hall shows as a grey flat roof with a white-framed ribbed
rooftop block on its north half, wrapped on the west and south by the walkway's white roof. OpenStreetMap's museum
relation 10242577 (traced in 2013) covers the old halls and this site together, and its north rectangle (hall plus
south walkway) lies within about 3 m of the aerial. The positions here come from the aerial. Photographs seen:
Wikimedia Commons "Fare Ia manaha- Musée de Tahiti et des Iles" (the walkway on stilts reaching the box's corner),
"Musée de Tahiti vue extérieure" (the long facade of steel and trunks, the walkway's flat white roof beyond), and
"Vue d'ensemble des îlots" (inside: one open room, a flat ceiling). Published: the 1,400 m2 floor area only.
Estimated: the plan, about 42 by 23 m from the aerial (smaller than 1,400 m2, so some floor is likely below or
outside the box); the 7 m height and the 0.8 m piers, from the photographs; the walkway's roof at about 4 m, 3 m wide;
the rooftop block's height.

Frame: h.site(90) at -17.63151, -149.61351, the middle of the hall: `along` runs east, `out` runs south, in metres.
"""

LAT, LON = -17.63151, -149.61351


def draw(h):
    s = h.site(90, LAT, LON)
    part = h.part
    p = []
    # The hall: a dark plinth on piers, the steel box, its thin overhanging roof.
    p.append(part(s.box(-20.6, 21.2, -11.0, 11.4), 0, 0.8))
    p.append(part(s.box(-20.6, 21.2, -11.0, 11.4), 0.8, 6.6))
    p.append(part(s.box(-21.3, 21.9, -11.6, 12.0), 6.6, 7.0))
    # The white-framed rooftop block on the north half.
    p.append(part(s.box(-9.1, 15.4, -10.6, 4.3), 7.0, 8.2))
    # The covered walkway: a thin flat roof on slender columns, along the west side and on south, and along the south.
    west = (-23.4, -20.6)
    roofs = [s.box(west[0], west[1], -11.6, 59.8), s.box(-20.6, 23.4, 12.0, 15.0)]
    for r in roofs:
        p.append(part(r, 3.7, 4.1))
    for o in range(-10, 60, 8):
        p.append(part(s.box(west[0] + 0.3, west[0] + 0.6, o, o + 0.3), 0, 3.7))
        p.append(part(s.box(west[1] - 0.6, west[1] - 0.3, o, o + 0.3), 0, 3.7))
    for a in range(-14, 24, 9):
        p.append(part(s.box(a, a + 0.3, 14.4, 14.7), 0, 3.7))
    outline = [s.ring([(-23.4, -11.6), (21.9, -11.6), (21.9, 12.0), (23.4, 12.0), (23.4, 15.0),
                       (-20.6, 15.0), (-20.6, 59.8), (-23.4, 59.8)])]
    # Its mark: the long steel box with its row of trunks, under a thin roof, on piers.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#..#..#..#']
    # From the garden to the north-east, looking south-west along the north facade of trunks.
    return {'o': outline, 'p': p, 'v': 200, 'g': mark}
