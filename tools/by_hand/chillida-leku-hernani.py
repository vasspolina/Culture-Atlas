"""Chillida Leku, Hernani: the Zabalaga farmhouse (caserío, built 1594), emptied and rebuilt as the museum's gallery by
Eduardo Chillida with the architect Joaquín Montero (bought 1983, opened 2000; refitted for the 2019 reopening).
Only the house is drawn, not the sculpture park round it.

Sources: OpenStreetMap's way 34767268 ("Txillida Leku", a plain 23.3 by 18.3 m rectangle whose long sides run
130 degrees, NW to SE), and the photographs in ArchEyes' article on the house (west facade with buttresses, half-timbered
north facade with its porch, the house across the meadow). They show one broad gabled roof with its ridge along the
long axis, rubble stone walls, a half-timbered upper storey on the northeast side and the northwest gable, the
northeast ground floor opened as a porch under that upper storey on oak posts set on stone plinths, and big sloping
stone buttresses at the south corner, one on the southwest wall and one on the southeast gable.
No heights are published: the eaves (7.8 m) and ridge (11.5 m), the porch (3.2 m high, 2.6 m deep, on the northwest
two thirds of the side) and the buttresses (to 6.5 m, about 5 m out) are estimated from the photographs against
the 18.3 m gable.
`along` runs with the long sides from the northwest gable (-11.65) to the southeast one (11.65); `out` runs from the
northeast porch side (-9.15) to the southwest buttressed side (9.15).
"""


def draw(h):
    s = h.site(130, 43.278693, -1.998710)
    part = h.part
    A, O = 11.65, 9.15
    eave, ridge, porch = 7.8, 11.5, 3.2
    p = []
    # Ground storey: stone, with the porch cut out of the northeast side for its northwest two thirds.
    p.append(part(s.box(-A, A, -O + 2.6, O), 0, porch))
    p.append(part(s.box(3.5, A, -O, -O + 2.6), 0, porch))
    # The oak posts on their plinths along the porch.
    for a in (-11.2, -6.4, -1.6, 3.2):
        p.append(part(s.box(a - 0.3, a + 0.3, -O, -O + 0.6), 0, porch))
    # The house above: the upper walls over the whole footprint and the one broad gabled roof, ridge along the length.
    p.append(part(s.box(-A, A, -O, O), porch, ridge, ridge - eave, 'gabled'))
    # The sloping buttresses at the south corner, each in falling steps: one against the southwest wall, one
    # against the southeast gable.
    for top, reach in ((6.5, 1.4), (4.6, 2.9), (2.6, 4.4), (1.0, 5.4)):
        p.append(part(s.box(6.6, 8.0, O, O + reach), 0, top))
        p.append(part(s.box(A, A + reach, 5.6, 7.0), 0, top))
    o = [s.box(-A, A, -O, O)]
    # Its mark: the broad low gable over the half-timbered upper storey and the porch posts.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#..#..#.#.',
            '.#..#..#.#.',
            '.#########.']
    # The house as seen across the meadow: the camera looks southwest at the porch side.
    return {'o': o, 'p': p, 'v': 220, 'g': mark}
