"""Jüdisches Museum Berlin, Lindenstraße 9-14, Kreuzberg: the Kollegienhaus (Philipp Gerlach, 1735; rebuilt after the
war), the Libeskind building (Daniel Libeskind, 1989-1999, zinc-clad zigzag), the Holocaust Tower and the Garden of
Exile (both 1999), and the glass courtyard roofed over the Kollegienhaus's court (Libeskind, 2007).

Sources: OpenStreetMap's outlines (ways 24649550 Kollegienhaus, 24649551 Libeskind-Bau, 174285354 Holocaust-Turm,
431488425 Glashof, 540860022 the low annex north of it, 144068886 Garten des Exils), which sit on the buildings in Esri
aerial imagery; the Berlin Umweltatlas building heights (laser scan, gdi.berlin.de ua_gebaeudehoehen): Libeskind
building 22.2 m, Holocaust Tower 22.6 m, Kollegienhaus front wing 25.3 m at its highest point and side wings 23.5 m,
glass courtyard 13.4 m, annex 4.7 m; the museum's model of the site (Wikimedia Commons, "Maquette du musée juif (Berlin)
(6317915053).jpg") and the 1830s view of the front (Commons, "Berlin Lindenstrasse Kammergericht.jpg"): two tall storeys
under a mansard roof, a pedimented centre of three bays on Lindenstraße, the court open to the east. Published: the
tower's 24 m (from its sunken floor; 22.6 m stand above the street), 49 stelae 6 m high on tilted ground. Estimated: the
Kollegienhaus eaves at 14 m (from the model's proportions and the glass roof at 13.4 m), its ridges at 23 to 23.5 m
(the 25.3 m reading taken as a chimney or the pediment), the pediment's 18.5 m, the stelae's 1.5 m section and 2.35 m
spacing (from the aerial view) and the tilt of their tops (about 2 m across the garden).

`along` runs north-northeast (bearing 24) up the Kollegienhaus's front on Lindenstraße from its south corner; `out` runs
away from the street, east-southeast, into the court and the garden. The Libeskind building, the tower and the garden
are drawn from the OpenStreetMap rings as they stand. The Akademie across the street (the old flower market hall) is
left out.
"""


def draw(h):
    part = h.part
    s = h.site(24.0, 52.502159, 13.394948)       # the Kollegienhaus's south-west corner on Lindenstraße
    p = []

    # The Kollegienhaus: a front wing 50.7 m by 17.8 m on the street and two side wings back to the east, 14 m to the
    # eaves, under mansard roofs; the pedimented centre on the front.
    eave = 14.0
    p.append(part(s.box(0.0, 50.7, 0.0, 17.8), 0, eave))
    p.append(part(s.box(0.0, 50.7, 0.0, 17.8), eave, 23.5, 23.5 - eave, 'mansard'))
    for a0, a1 in ((0.9, 13.0), (37.3, 50.3)):
        p.append(part(s.box(a0, a1, 17.8, 48.0), 0, eave))
        p.append(part(s.box(a0, a1, 17.8, 48.0), eave, 23.0, 23.0 - eave, 'mansard'))
    p.append(part(s.box(20.4, 30.3, -0.6, 10.6), 0, 18.5, 4.5, 'gabled'))
    # The glass courtyard: the court between the wings roofed in glass at 13.4 m.
    p.append(part(s.box(13.0, 37.3, 17.8, 46.0), 0, 13.4))
    # The low annex against the north wing.
    p.append(part(s.ring([(50.7, 5.8), (64.1, 3.3), (66.3, 23.9), (53.0, 30.7), (50.7, 16.0)]), 0, 4.7))

    # The Libeskind building: the zigzag, flat-roofed at 22.2 m, its outline as OpenStreetMap maps it.
    zig = [[13.394806, 52.502101], [13.395002, 52.502059], [13.394965, 52.501991], [13.395299, 52.501997],
           [13.395317, 52.501867], [13.39503, 52.501798], [13.395004, 52.501739], [13.395272, 52.501726],
           [13.395591, 52.501931], [13.396078, 52.501542], [13.396152, 52.501737], [13.396711, 52.50145],
           [13.396502, 52.501386], [13.396245, 52.50152], [13.396158, 52.501297], [13.396049, 52.501385],
           [13.395823, 52.501566], [13.395563, 52.501774], [13.395352, 52.501638], [13.394831, 52.501662],
           [13.394908, 52.501854], [13.395166, 52.501916], [13.395165, 52.501923], [13.394794, 52.501918],
           [13.394855, 52.502026], [13.394772, 52.502044], [13.394806, 52.502101]]
    p.append([[zig], 0, 22.2, 0, 'flat', None, 0])
    # The Holocaust Tower: the bare concrete wedge standing apart to the south-west.
    tower = [[13.394788, 52.50159], [13.39498, 52.501563], [13.395039, 52.501555], [13.395023, 52.501515],
             [13.394905, 52.501532], [13.394788, 52.50159]]
    p.append([[tower], 0, 22.6, 0, 'flat', None, 0])

    # The Garden of Exile: 49 concrete stelae, 7 by 7, in a square 20 m across; the ground tilts, so their tops do.
    g = h.site(53.8, 52.501472, 13.395227)       # the square's west corner; along its north-west side, out into it
    pitch, side = 2.35, 1.5
    first = (20.2 - (6 * pitch + side)) / 2
    for i in range(7):
        for j in range(7):
            a, o = first + i * pitch, first + j * pitch
            p.append(part(g.box(a, a + side, o, o + side), 0, round(5.0 + (i + j) / 6.0, 2)))

    # The ground covered: the Kollegienhaus with its court and annex, the zigzag, the tower and the garden.
    kh = s.ring([(0.0, 0.0), (50.7, 0.0), (50.7, 5.8), (64.1, 3.3), (66.3, 23.9), (53.0, 30.7), (50.3, 30.0),
                 (50.3, 48.0), (0.9, 48.0), (0.9, 17.8), (0.0, 17.8)])
    garden = [[13.395469, 52.50158], [13.395227, 52.501472], [13.395404, 52.501325], [13.395646, 52.501432],
              [13.395469, 52.50158]]
    # The mark: the zigzag in plan, as it is known from the air.
    mark = ['#..........',
            '##.........',
            '.##....#...',
            '..##..###..',
            '...####.##.',
            '....##...##',
            '..........#']
    # From Lindenstraße, as most photographs show it: the Kollegienhaus's front with the zinc zigzag to its right.
    return {'o': [kh, zig, tower, garden], 'p': p, 'v': 125, 'g': mark}
