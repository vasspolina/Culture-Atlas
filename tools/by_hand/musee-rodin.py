"""Musee Rodin, Paris: the Hotel Biron (Hotel Peyrenc de Moras), 77 rue de Varenne (Jean Aubert, 1727 to 1732; the
museum since 1919).

There was no mapped file for this record. OpenStreetMap outlines the hotel (way 68568682, name Hotel Biron, Wikidata
Q3097795) closely: a block 41 m by 21.4 m, the long side at a bearing of 99.5 degrees, with the two elliptical salons
pushed out 2 m from the garden front at its ends and the shallow central avant-corps on both fronts. That ring is kept
as the outline and the walls. OpenStreetMap gives no height. The rest is from photographs on Wikimedia Commons (the
garden front, 2013 and 2018), the eighteenth-century engraved elevation of the court front (Mariette), and an aerial
view: two storeys over a low plinth, eleven bays on the garden; at each end a pavilion under its own steep hipped
roof, the centre under a long hipped slate roof, and a pediment over the three middle bays on both fronts.
Plan sizes are measured from the mapped outline. Heights are estimated from the photographs, scaled by the 41 m front:
cornice 13.5 m, ridges about 19.5 m, pediment top 16 m, chimneys 21 m, steps 0.6 to 1.2 m. The chimney positions in depth are guesses.

`along` runs east-south-east along the fronts (bearing 99.5), from the west pavilion to the east one; `out` runs
south-south-west, out of the garden front towards the garden and the pool. The court front, on rue de Varenne, lies at
out = -11; the garden front at out = 10.5, its pavilions at 12.6.
"""


def draw(h):
    s = h.site(99.5, 48.85531, 2.31586)
    part = h.part
    # The mapped ring (OpenStreetMap way 68568682), as along/out in metres.
    pts =[(-20.7, 10.6), (-20.1, 10.6), (-19.3, 11.9), (-18.8, 12.6), (-13.8, 12.7), (-12.8, 11.2), (-11.9, 10.6),
           (-11.9, 9.9), (-5.4, 9.9), (-5.4, 10.5), (5.0, 10.5), (5.0, 9.8), (11.3, 9.8), (11.3, 10.5), (12.0, 10.6),
           (12.8, 11.9), (13.4, 12.6), (18.3, 12.6), (19.2, 11.1), (20.1, 10.4), (20.1, 4.7), (20.5, 4.7),
           (20.5, -4.8), (20.1, -4.8), (20.2, -10.9), (11.3, -10.9), (11.3, -10.4), (4.9, -10.4), (4.9, -11.0),
           (-5.7, -11.0), (-5.7, -10.4), (-11.6, -10.4), (-11.6, -10.9), (-20.6, -10.9), (-20.7, -4.8), (-20.9, -4.8),
           (-20.9, 4.8), (-20.7, 4.9)]
    outline = s.ring(pts)
    cornice = 13.5
    # The walls: the whole mapped ring, to the cornice.
    p = [[[outline], 0, cornice, 0, '', None, 0]]
    # The centre between the pavilions: one long hipped slate roof.
    p.append(part(s.box(-11.8, 11.2, -10.5, 10.0), cornice, 19.5, 6.0, 'hipped'))
    # The end pavilions, through the full depth, each under its own steep hipped roof (seen end-on from the garden
    # and from the court as a pyramid).
    for a0, a1 in ((-20.8, -11.7), (11.2, 20.3)):
        p.append(part(s.box(a0, a1, -10.9, 12.0), cornice, 19.6, 6.1, 'hipped'))
    # The pediment over the three middle bays, on both fronts: a low gable through the depth, its ends on the fronts.
    p.append(part(s.box(-5.4, 5.0, -11.0, 10.5), cornice, 16.2, 2.7, 'gabled'))
    # Brick chimneys standing out of the roofs.
    for a, o in ((-15.5, -1.5), (-12.6, 2.0), (12.4, 2.0)):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 1.2, o + 1.2), cornice, 21.0))
    # The flight of steps down from the three middle doors to the garden, and the shallower one to the court.
    p.append(part(s.box(-6.5, 6.0, 10.5, 14.5), 0, 0.6))
    p.append(part(s.box(-5.5, 5.0, 10.5, 12.5), 0, 1.2))
    p.append(part(s.box(-5.0, 4.5, -12.6, -11.0), 0, 0.8))
    # Its mark: the garden front, the two pavilion pyramids, the centre roof with its pediment.
    mark = ['.#.......#.',
            '###.###.###',
            '###########',
            '#####.#####',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the garden, looking north-north-east at the garden front.
    return {'o': [outline], 'p': p, 'v': 9.5, 'g': mark}
