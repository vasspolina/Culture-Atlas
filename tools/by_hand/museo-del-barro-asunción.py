"""Museo del Barro, in the Centro de Artes Visuales (CAV), Grabadores del Cabichuí 2716, Isla de Francia, Asunción.

Low brick pavilions round small paved courts, built in stages from 1979 (first building and the two-storey Sala
"Josefina Plá", opened 1984; the MPAC pavilion 1989; the Museo de Arte Indígena from 1992), joined into one walk-through
complex when it was rebuilt and about doubled after the 1993 tornado (museum history page). An architecture itinerary
of Asunción credits Carlos Colombino with Estudio Chase.

Sources: OpenStreetMap, where a 2021 survey (tallerurbamo1_uca_2021) maps the complex as separate pavilions and tags
the middle one "Museo del Barro", beside an older single outline of the museum; the Esri World Imagery aerial view,
which shows grey corrugated low-pitched roofs on those pavilions and the red-tiled houses round them; and the courtyard
photograph on Wikimedia Commons ("Museo del Barro courtyard.jpg", 2025): plain brick walls about two storeys high, a
triangular lattice window, a blue entrance block. No dimensions are published: the plan is the mapped pavilions (they fit
the roofs in the aerial view); the heights (5.5 to 7.5 m, low roofs of 1.2 to 1.5 m) are estimated from the photograph.
Pavilions with red tile roofs round the block are taken to be houses and left out.

`along` runs east-north-east with Grabadores del Cabichuí (bearing 67), `out` runs away from the street, to the
south-south-east; the pavilions are given in metres east and north of the pin.
"""


def draw(h):
    s = h.site(67)
    part = h.part

    def ring(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    front = [(-11.4, 12.9), (0.3, 17.8), (3.7, 9.8), (-8.0, 4.9)]          # the pavilion on the street
    middle = [(-7.4, 2.5), (-0.5, 5.3), (3.2, -3.9), (-3.7, -6.6)]         # the one OpenStreetMap names
    west = [(-18.2, -3.0), (-10.3, 0.4), (-4.1, -14.0), (-12.0, -17.4)]    # white-roofed rooms to the west
    east = [(7.1, 9.2), (14.4, 12.3), (22.0, -5.3), (14.6, -8.5)]          # the long gallery to the east
    south = [(3.0, -13.9), (20.6, -17.1), (19.2, -24.8), (1.6, -21.6)]     # the back range
    corner = [(17.2, -8.1), (21.8, -6.2), (27.7, -20.2), (23.1, -22.1)]    # its south-east wing
    link = [(-4.1, -6.0), (3.2, -3.9), (7.5, -4.5), (14.6, -8.5), (17.0, -13.0), (15.4, -15.4), (3.0, -13.9),
            (-4.3, -11.8)]                                                  # rooms joining them, behind the courts
    p = [
        part(ring(front), 0, 7.0, 1.5, 'gabled'),
        part(ring(middle), 0, 7.5),
        part(ring(west), 0, 5.5),
        part(ring(east), 0, 7.0, 1.5, 'gabled'),
        part(ring(south), 0, 6.5, 1.2, 'gabled'),
        part(ring(corner), 0, 6.0),
        part(ring(link), 0, 5.5),
    ]
    outline = [(-11.4, 12.9), (0.3, 17.8), (3.0, 11.5), (7.1, 9.2), (14.4, 12.3), (22.0, -5.3), (27.7, -20.2),
               (23.1, -22.1), (19.2, -24.8), (1.6, -21.6), (-4.2, -12.9), (-12.0, -17.4), (-18.2, -3.0), (-8.0, 4.9)]
    # Its mark: a brick pavilion with the triangular lattice window over its door, as in the courtyard.
    mark = ['...........',
            '###########',
            '###########',
            '#####.#####',
            '####...####',
            '###.....###',
            '###########',
            '...........',
            '#.......###',
            '#.......###',
            '#.......###']
    # Seen from Grabadores del Cabichuí: the camera looks south-south-east from the street.
    return {'o': [ring(outline)], 'p': p, 'v': 157, 'g': mark}
