"""Museum of Modern Art, 11 West 53rd Street, New York (Goodwin and Stone, 1939; east wing Philip Johnson, 1964;
Museum Tower Cesar Pelli, 1984; Yoshio Taniguchi, 2004, with the Cullman building, 2006).

OpenStreetMap's part for the museum is only its western half, Taniguchi's gallery building with the office slab over
it; the 1939 building, the east wing, the Museum Tower and the education building east of the garden are mapped as
separate buildings. Here they stand together. The western half keeps its mapped parts (35 m galleries, 25 m on the
streets, the 74.8 m slab); the others take their mapped footprints and heights (east wing 31 m, Cullman building 25 and
35 m, the Museum Tower's base only, to 31 m: the flats above it, to 179 m, are not the museum and are left out). Drawn from photographs
(Wikimedia Commons, "MoMa NY USA 1.jpg" and "Museum of Modern Art New York 2005-04-28.jpg", both across the sculpture
garden to the east portico): the two porticoes that face each other across the garden, each a roof slab at the 25 m
line with a wall on 54th Street; the garden wall; the low canopy along the garden's south side; and the 1939
building's set-back top floor under its flat canopy. Estimated: the 1939 building's heights (25 m to the terrace, 30 m
to the canopy, inside the 33 m mapped for the lot), the porticoes' slab and wall thickness, the canopy and the garden
wall. 53W53, the tower west of the museum, is left out. `along` runs west along 53rd Street, from Fifth Avenue towards
Sixth; `out` runs north, from 53rd Street (out = -39) to 54th (out = 22). The garden lies between along = -97 and -39,
out = -4 and 22.
"""


def draw(h):
    s = h.site(299, 40.761612, -73.977499)
    part = h.part
    p = []
    # Taniguchi's building, west of the garden, as mapped: all but the L of its 54th Street front and portico.
    for q in h.mapped['p']:
        a = [s.of(c)[0] for c in q[0][0]]
        if not (q[2] == 25.0 and min(a) < -30):
            p.append(q)
    p.append(part(s.box(-26.3, 39.0, 17.4, 22.2), 0, 25.0))
    # Its portico over the garden's west end: a roof slab and the wall on 54th Street.
    p.append(part(s.box(-39.0, -26.3, -4.1, 22.3), 23.5, 25.0))
    p.append(part(s.box(-39.0, -26.3, 20.9, 22.3), 0, 23.5))
    # The Museum Tower's base, which holds museum galleries. The flats above it (to 179.6 m) are not the museum
    # and are left out: drawn, they dwarf everything else.
    p.append(part(s.ring([(-39.1, -4.1), (-16.5, -4.2), (-16.3, -11.8), (-9.3, -11.8), (-9.4, -38.5), (-39.4, -38.4)]), 0, 31.0))
    # The 1939 building: five floors to the roof terrace, the top floor set back, and the flat canopy over it.
    p.append(part(s.box(-78.7, -39.3, -39.0, -4.0), 0, 25.0))
    p.append(part(s.box(-78.7, -39.3, -33.5, -4.0), 25.0, 29.2))
    p.append(part(s.box(-78.7, -39.3, -39.6, -4.0), 29.2, 30.0))
    p.append(part(s.box(-70.0, -48.0, -22.0, -7.0), 30.0, 33.0))
    # Johnson's east wing, beside it on 53rd Street.
    p.append(part(s.box(-93.1, -78.7, -38.9, -3.9), 0, 31.3))
    # The canopy along the garden's south side, and the garden wall on 54th Street.
    p.append(part(s.box(-93.0, -45.0, -4.0, 2.0), 4.6, 5.2))
    p.append(part(s.box(-97.0, -39.0, 21.6, 22.1), 0, 4.3))
    # The Cullman building, east of the garden: the body, the taller block in it, and its portico with the glass front.
    p.append(part(s.ring([(-135.2, -8.5), (-101.1, -8.6), (-93.0, -8.3), (-92.9, -3.8), (-111.0, -3.8), (-111.0, 21.7), (-135.0, 21.8)]), 0, 25.0))
    p.append(part(s.box(-135.1, -111.1, -2.7, 17.4), 25.0, 35.0))
    p.append(part(s.box(-111.0, -97.0, -3.8, 21.7), 23.5, 25.0))
    p.append(part(s.box(-111.0, -97.0, 20.4, 21.7), 0, 23.5))
    p.append(part(s.box(-111.0, -102.0, -1.0, 17.0), 0, 20.0))
    # The ground the museum covers: its buildings round the garden, which stays open.
    o = s.ring([(-135.2, -8.5), (-101.1, -8.6), (-93.0, -8.3), (-93.2, -38.9), (-39.4, -39.1), (-9.4, -38.5), (-9.4, -38.6),
                (38.7, -38.7), (39.0, -2.3), (46.6, -2.3), (46.7, 2.6), (38.9, 2.7), (39.1, 22.1), (-38.9, 22.4), (-39.1, -4.1),
                (-92.9, -3.8), (-97.1, -3.8), (-96.9, 21.6), (-135.0, 21.8)])
    # Its mark: the 53rd Street front, the 1939 building with its bands of windows and its canopy to the right, the
    # tower's base beside it, Taniguchi's building and its slab to the left.
    mark = ['.##........',
            '.##........',
            '.##.##.####',
            '###.##.....',
            '###.##.####',
            '###.##.#..#',
            '###.##.####',
            '###.##.#..#']
    # Seen from 53rd Street: the camera looks north-north-east at the 1939 front.
    return {'o': [o], 'p': p, 'v': 29, 'g': mark}
