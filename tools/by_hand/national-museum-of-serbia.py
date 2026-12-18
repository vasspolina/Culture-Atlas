"""National Museum of Serbia, Belgrade (Andra Stevanovic and Nikola Nestorovic, 1902 to 1903, for the Uprava fondova;
wing and atrium on Laze Pacua by Vojin Petrovic, 1930s; central dome rebuilt and central tract raised by Deroko,
Anagnosti and Petrovic, 1965 to 1966; refurbished by Rakocevic and Lojanica, reopened 2018).

OpenStreetMap outlines the whole block well (way 23067279: about 50 m along Republic Square by 58 m deep, with the
corner pavilions and the central risalit drawn) but gives it no heights. The outline is kept. Heights are estimated
from photographs on Wikimedia Commons (the square front seen head-on across the Prince Mihailo monument, the clock and
central dome close up, the Vasina street entrance) and from Esri aerial imagery, which shows the three green domes on
the square front, the raised central tract running back from the central dome, and dark light wells on either side
of it. No height is published: the cornice at about 18 m and the attic parapet at 21 m come from three tall storeys
over a rusticated ground floor; the central dome to about 29 m with its lantern to 34 m, the corner domes to 27 m.
The courts are drawn open, as the aerial suggests; their exact size is an estimate (part of the dark area may be the
central tract's shadow).

`along` runs along the Republic Square front from the east corner (Vasina street, along = -25) to the south corner
(Cika Ljubina, along = +25); `out` runs north-west into the block, from the square front (out = 0) to Laze Pacua
(out = 58). The main front faces south-east onto the square.
"""


def draw(h):
    s = h.site(229.6, 44.81659275, 20.4598856)
    part = h.part
    # The mapped outline of the whole block (OpenStreetMap way 23067279), read back from its corners in this frame.
    ring = [(25.0, 50.1), (25.0, 7.6), (25.3, 7.6), (25.1, 0.0), (17.1, -0.1), (17.1, 0.2), (5.4, 0.2), (5.4, -1.1),
            (4.6, -1.1), (4.6, -4.4), (-4.6, -4.4), (-4.7, -1.0), (-5.9, -1.0), (-5.9, 0.1), (-17.7, 0.4),
            (-17.7, -0.1), (-25.1, 0.0), (-24.9, 7.8), (-24.5, 7.8), (-24.1, 25.0), (-23.6, 50.3), (-24.0, 50.3),
            (-24.0, 58.3), (-17.1, 58.2), (0.7, 57.8), (18.5, 57.7), (18.5, 57.9), (25.4, 57.9), (25.3, 50.1)]
    outline = [s.ring(ring)]
    p = []
    cornice, attic = 18.0, 21.0
    # The perimeter wings: the square front, Cika Ljubina (south-west), Vasina (north-east) and Laze Pacua (rear),
    # walls to the attic parapet with low hipped roofs behind it.
    p.append(part(s.box(-24.9, 25.1, 0.2, 13.0), 0, attic + 2.5, 2.5, 'hipped'))
    p.append(part(s.box(14.0, 25.1, 13.0, 57.8), 0, attic + 2.5, 2.5, 'hipped'))
    p.append(part(s.box(-24.4, -13.5, 13.0, 57.8), 0, attic + 2.5, 2.5, 'hipped'))
    p.append(part(s.box(-24.0, 25.3, 46.0, 58.0), 0, attic + 2.5, 2.5, 'hipped'))
    # The central tract, running back from the dome between the two light wells; raised in 1965-66.
    p.append(part(s.box(-8.0, 8.0, 13.0, 37.0), 0, 24.0 + 3.0, 3.0, 'hipped'))
    # Corner pavilions on the square, standing slightly proud, each under a square dome with a crown on it.
    for a0, a1 in ((17.1, 25.1), (-25.0, -17.7)):
        p.append(part(s.box(a0, a1, 0.0, 8.0), 0, attic))
        p.append(part(s.box(a0 + 0.4, a1 - 0.4, 0.4, 7.6), attic, attic + 1.0))
        p.append(part(s.box(a0 + 0.8, a1 - 0.8, 0.8, 7.2), attic + 1.0, 27.0, 5.0, 'dome'))
        m = (a0 + a1) / 2
        p.append(part(s.box(m - 0.8, m + 0.8, 3.2, 4.8), 27.0, 28.6, 1.6, 'pyramidal'))
    # Rear corner pavilions on Laze Pacua, at the parapet height.
    for a0, a1 in ((18.5, 25.4), (-24.0, -17.1)):
        p.append(part(s.box(a0, a1, 50.2, 58.0), 0, attic + 0.5))
    # The central risalit with its paired columns, the clock aedicule over the cornice, and the entrance steps.
    p.append(part(s.box(-5.9, 5.4, -1.0, 4.0), 0, attic + 0.8))
    p.append(part(s.box(-2.0, 1.5, -0.8, 1.0), attic + 0.8, 24.0, 1.4, 'gabled'))
    p.append(part(s.box(-4.6, 4.6, -4.4, -1.0), 0, 1.2))
    # The central dome: square in plan with curved sides, set back behind the risalit, and its open lantern.
    p.append(part(s.box(-6.0, 6.0, 1.5, 13.5), attic, attic + 1.5))
    p.append(part(s.box(-5.6, 5.6, 1.9, 13.1), attic + 1.5, 29.0, 6.5, 'dome'))
    p.append(part(s.circle(0, 7.5, 1.4, 8), 29.0, 32.0))
    p.append(part(s.circle(0, 7.5, 1.6, 8), 32.0, 34.0, 2.0, 'dome'))
    # Its mark: the square front with its three domes, the lantern on the middle one.
    mark = ['.....#.....',
            '....###....',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Republic Square, looking north-west at the main front.
    return {'o': outline, 'p': p, 'v': 320, 'g': mark}
