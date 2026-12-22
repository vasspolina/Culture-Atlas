"""Museo Ixchel del Traje Indígena, Universidad Francisco Marroquín campus, 6a Calle final, zona 10, Guatemala City.

Opened November 1993, designed by Víctor Cohen and Augusto de León with others (EcuRed; AGN 2021 names five
architects). It was built as a textile museum: a long brick box whose upper storey carries a frieze of zigzag diamonds
laid in the brick (the rupan motif of San Juan Comalapa huipiles). The upper storey overhangs a darker, recessed
ground floor that the campus lawn slopes down to.

Sources: the Commons photograph "Museo Ixchel.JPG" (2005, from the lawn to the southwest), Esri World Imagery (a red
roof with four small pyramidal skylights in a 2 by 2 grid), and OpenStreetMap way 379997913, a clean 48 by 25.4 m
rectangle that matches the roof in the imagery. No published heights: the ground floor (about 4.5 m), the brick band
(to about 12.5 m), the parapet step and the skylights are estimated from the photograph against the doors and the
person on the path.

`along` runs along the long lawn front from the south corner to the west corner (bearing 308); `out` runs away from
the lawn, northeast, towards the Popol Vuh museum and auditorium block, which touches the back.
"""


def draw(h):
    s = h.site(308, 14.6076434, -90.5057432)
    part = h.part
    L, D = 48.0, 25.4
    p = []
    # The recessed ground floor under the overhang.
    p.append(part(s.box(1.8, L - 1.8, 1.8, D), 0, 4.5))
    # The brick band with the woven frieze: the full footprint.
    p.append(part(s.box(0, L, 0, D), 4.5, 12.5))
    # The low upper rim, set a little back from the frieze.
    p.append(part(s.box(0.8, L - 0.8, 0.8, D - 0.8), 12.5, 13.3))
    # Four pyramidal skylights over the galleries.
    for a in (23.7, 31.1):
        for o in (10.2, 17.6):
            p.append(part(s.box(a - 2.0, a + 2.0, o - 2.0, o + 2.0), 13.3, 14.8, 1.5, 'pyramidal'))
    return {
        'o': [s.box(0, L, 0, D)],
        'p': p,
        'v': 38,
        'g': [
            '...........',
            '...........',
            '....#..#...',
            '###########',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '.#########.',
            '...........',
        ],
    }
