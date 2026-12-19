"""Museum of Anatolian Civilizations, Ankara: the Mahmut Pasha Bedesten (1464 to 1471, for the vizier Mahmut Pasha) and
the Kursunlu Han beside it, restored as the museum from 1938 to 1968.

OpenStreetMap outlines both buildings well (way 363095473, the bedesten with its entrance porch; way 1266752268, the
han) and maps the ten domes of the bedesten hall, but gives no heights. The outlines are kept and stood up from
photographs: the entrance front from the garden (Wikimedia Commons, "Musem Of Anatolian Civilisations Ankara.JPG",
"Ankara bedesten and museum DSCF6671 edit.jpg", "Museum of Anatolian Civilizations 2024.jpg") and Esri satellite
imagery. Published: the plan, a rectangular hall under ten domes in two rows of five on four piers, ringed by 102
barrel-vaulted shops (the arasta); the han two storeys round an arcaded court. Dome places and size (8.4 m) are
OpenStreetMap's; the hall walls, the raised block of the north range and the han's glazed court roof are read from the
imagery. Estimated: every height (arasta eaves 6 m, hall walls 11 m, dome tops 16.5 m, han 9.5 m, court lantern 15 m);
no published figure was found. `along` runs north-north-east up the bedesten's axis, to the entrance at along = 37;
`out` runs east-south-east, towards the han (out = 20 to 64).
"""


def draw(h):
    s = h.site(15.5, 39.93795, 32.86176)
    part = h.part
    bedesten = [[32.8616537, 39.9383176], [32.8614194, 39.9376858], [32.8618737, 39.9375868], [32.8619387, 39.937762],
                [32.8620756, 39.9381333], [32.862085, 39.9381588], [32.8621072, 39.9382187], [32.861942, 39.9382547],
                [32.861948, 39.938271], [32.8618879, 39.9382841], [32.8618308, 39.9382966], [32.8618248, 39.9382803],
                [32.8616537, 39.9383176]]
    han = [[32.862085, 39.9381588], [32.8625665, 39.9380425], [32.8625506, 39.9380072], [32.862524, 39.9380113],
           [32.8624267, 39.937744], [32.8624019, 39.9377535], [32.8624002, 39.9377413], [32.8623559, 39.9377304],
           [32.8619387, 39.937762], [32.862085, 39.9381588]]
    p = []
    # The arasta: the ring of shops round the hall, low walls under a roof that rises gently towards the hall.
    p.append(part(s.box(-36.2, 37.0, -20.0, 20.5), 0, 8.5, 2.5, 'hipped'))
    # The north range, raised where the entrance is, and the portal block standing out from it.
    p.append(part(s.box(30.5, 37.0, -5.0, 17.0), 0, 9.5, 1.5, 'hipped'))
    p.append(part(s.box(36.5, 38.8, -4.5, 5.9), 0, 7.0))
    # The hall: its walls above the arasta, and the ten domes on short drums (two rows of five).
    p.append(part(s.box(-25.0, 30.5, -10.0, 12.0), 0, 11.0))
    for a in (-16.7, -6.4, 3.7, 14.2, 24.8):
        for o in (-4.1, 6.1):
            p.append(part(s.circle(a, o, 4.6, 24), 11.0, 12.2))
            p.append(part(s.circle(a, o, 4.2, 24), 12.2, 16.5, 4.3, 'dome'))
    # The Kursunlu Han: two storeys round its court, the court roofed with a glazed octagon under a lantern.
    p.append([[han], 0, 9.5, 0, '', None, 0])
    p.append(part(s.circle(6.7, 40.5, 8.6, 8), 9.5, 13.5, 4.0, 'pyramidal'))
    p.append(part(s.circle(6.7, 40.5, 1.8, 12), 13.0, 15.0, 1.0, 'dome'))
    # Its mark: the entrance front, the portal in the raised range, the two end domes of the hall behind.
    mark = ['..###.###..',
            '.#########.',
            '.#########.',
            '###########',
            '#...###...#',
            '#.#.#.#.#.#',
            '#...#.#...#',
            '###########']
    # Seen from the garden to the north, looking up the axis to the portal.
    return {'o': [bedesten, han], 'p': p, 'v': 195.5, 'g': mark}
