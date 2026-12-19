"""Carre d'Art, Musee d'art contemporain, Nimes (Norman Foster, competition 1984, built 1987 to 1993).

A glass, concrete and steel box of nine storeys, about half of them underground (archiweb, Bluffton University's
photograph pages) so that it stands no higher than the old houses round it, facing the Roman Maison Carree across the
square to the east. The Maison Carree is a separate building and is not drawn here.

From photographs of the east front taken from both ends (homepages.bluffton.edu, sullivanm/france/nimes/carredart,
0013 to 0021) and OpenStreetMap's footprint, which comes from the cadastre and matches them: a block 63 m by 40 m;
on the east front the northern 25 m stands forward, the southern 15 m is set back 7 m behind louvres, with the two
glass entrance drums in the recess; in front a thin flat canopy of louvres on five slender steel columns, 10 m apart
on the line of the pavement, reaching back to the facade (7 m deep in the north, 14 m in the south); under it stone
steps up to the entrance; at the north-west corner the upper floors stand over a passage on two posts. Published:
nine storeys, half below ground, 18,000 m2. Estimated from the photographs (people for scale): the box 16.5 m above
the street (the cadastre gives 15 m), the canopy just above the roof at 18 to 18.8 m, the steps 1.2 m high, the
passage 5 m high (OpenStreetMap). `along` runs east-north-east (bearing 78.2) from the south-west corner along the
south side; `out` runs south, so the north side is at out = -40 and the east front at along = 49 to 63.
"""


def draw(h):
    s = h.site(78.2, 43.837791, 4.354718)
    part = h.part
    p = []
    # The box: the whole block to the roof, the north half of the east front forward, the south half set back,
    # and at the north-west corner the passage under the upper floors.
    p.append(part(s.ring([(7.2, -29.5), (7.2, -39.8), (55.6, -39.9), (55.6, -15.0), (48.9, -15.0), (48.9, 0.2),
                          (0.0, 0.0), (0.1, -29.5)]), 0, 16.5))
    p.append(part(s.box(0.1, 7.2, -39.6, -29.5), 5.0, 16.5))
    for o in (-34.8, -39.3):
        p.append(part(s.circle(0.5, o, 0.3, 8), 0, 5.0))
    p.append(part(s.circle(6.0, -32.5, 1.9, 16), 0, 3.0))       # glass lobby in the passage
    # The steps up to the entrance, under the canopy, in two flights.
    p.append(part(s.ring([(48.9, 0.0), (48.9, -15.0), (55.6, -15.0), (55.6, -39.9), (60.5, -39.9), (60.5, 0.0)]), 0, 0.6))
    p.append(part(s.ring([(48.9, 0.0), (48.9, -15.0), (55.6, -15.0), (55.6, -39.9), (58.0, -39.9), (58.0, 0.0)]), 0.6, 1.2))
    # The two glass entrance drums in the recess.
    for o in (-7.7, -12.7):
        p.append(part(s.circle(49.0, o, 1.5, 16), 1.2, 4.2))
    # The canopy: a thin flat roof of louvres on five slender columns at the pavement's edge.
    for o in (-0.2, -10.0, -19.8, -29.8, -39.7):
        p.append(part(s.circle(62.6, o, 0.35, 8), 0, 18.0))
    p.append(part(s.ring([(48.9, 0.3), (48.9, -15.0), (55.6, -15.0), (55.6, -40.1), (63.0, -40.1), (63.0, 0.3)]), 18.0, 18.8))
    o = s.ring([(62.9, -39.9), (43.8, -39.9), (43.8, -39.4), (0.2, -39.5), (0.0, 0.0), (63.0, 0.2)])
    # Its mark: the box seen from the north, the canopy running out over the steps on its thin columns.
    mark = ['...........',
            '###########',
            '#######...#',
            '#.#.#.#...#',
            '#######...#',
            '#.#.#.#...#',
            '#######...#',
            '#.#.#.#...#',
            '########..#',
            '#########.#']
    # The east front, facing the Maison Carree: the camera looks west-south-west across the square.
    return {'o': [o], 'p': p, 'v': 250, 'g': mark}
