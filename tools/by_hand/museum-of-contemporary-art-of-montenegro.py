"""Museum of Contemporary Art of Montenegro: the Petrović palace (Dvorac Petrovića), Kruševac park, Podgorica.

Built for King Nikola I as the residence of Prince Mirko, 1891 to about 1894 (work is also dated from 1889); a
two-storey historicist villa. Sources: the OpenStreetMap outline (way 175500962, "Dvorac Kralja Nikole", 26.0 by
17.4 m, its long side running 12 degrees east of north), the paths mapped round it (a ring path, the drive arriving
from the west, garden stairs and a round basin to the east), and Wikimedia Commons photographs "Podgorica
Königspalast 2/3/4.JPG": the west front, five bays with a slightly projecting middle bay, porch stair and an arched
gable over the eaves, hipped tiled roof with small dormers and corner finials; the east front, a canted two-storey
bay in the middle that rises a little above the eaves, over a terrace and stairs with a water cascade. Plan size is
the mapped outline; every height is estimated from the photographs (plinth about 1 m, eaves about 10.5 m, ridge
about 15.5 m, the arched gable to about 14 m). `along` runs north along the long axis (bearing 12) from the middle
of the building; `out` runs east, so the entrance front is at out = -8.7 and the garden front at out = 8.7.
"""


def draw(h):
    s = h.site(12, 42.4379755, 19.2502572)
    part = h.part
    L, D = 13.0, 8.7               # half length and half depth of the mapped block
    eave = 10.5
    p = []
    # The plinth and the two-storey block under the hipped roof.
    p.append(part(s.box(-L, L, -D, D), 0, 1.0))
    p.append(part(s.box(-L + 0.1, L - 0.1, -D + 0.1, D - 0.1), 1.0, 15.5, 15.5 - eave, 'hipped'))
    # The cornice: a thin overhanging band at the eaves.
    p.append(part(s.box(-L - 0.5, L + 0.5, -D - 0.5, D + 0.5), eave - 0.5, eave))
    # West front: the middle bay stands forward, with its arched gable above the eaves, and the porch stair.
    p.append(part(s.box(-2.8, 2.8, -D - 0.6, -D + 1.0), 0, eave))
    p.append(part(s.box(-2.4, 2.4, -D - 0.4, -D + 0.6), eave, 13.9, 2.4, 'round'))
    p.append(part(s.box(-3.6, 3.6, -D - 3.4, -D - 0.6), 0, 1.0))
    p.append(part(s.box(-3.6, 3.6, -D - 4.6, -D - 3.4), 0, 0.4))
    # East front: the canted bay in the middle, a little taller than the eaves, and the terrace before it.
    p.append(part(s.ring([(-3.6, D), (3.6, D), (2.2, D + 2.4), (-2.2, D + 2.4)]), 0, 11.3))
    p.append(part(s.box(-7.0, 7.0, D, D + 7.0), 0, 1.0))
    # Dormers: two each side of the middle on the west slope, two on the east slope.
    for a in (-8.0, -4.6, 4.6, 8.0):
        p.append(part(s.box(a - 0.6, a + 0.6, -D + 1.4, -D + 2.6), eave + 0.6, eave + 2.8, 0.8, 'gabled'))
    for a in (-6.5, 6.5):
        p.append(part(s.box(a - 0.6, a + 0.6, D - 2.6, D - 1.4), eave + 0.6, eave + 2.8, 0.8, 'gabled'))
    # The finials standing on the four corners.
    for a in (-L + 0.3, L - 0.3):
        for o in (-D + 0.3, D - 0.3):
            p.append(part(s.box(a - 0.35, a + 0.35, o - 0.35, o + 0.35), eave, eave + 1.8, 0.5, 'pyramidal'))
    o = s.box(-L, L, -D, D)
    # The mark: the west front, hipped roof with the arched gable, five bays on two floors, porch stair.
    mark = ['....###....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '###########']
    # The entrance front faces west onto the drive: the camera looks east across it.
    return {'o': [o], 'p': p, 'v': 102, 'g': mark}
