"""Fotomuseum Winterthur, Grueuzenstrasse 44, in the former weaving mill of the Grueze (weaving building 1876, finishing
building 1920s, production hall 1913; a cultural venue since 1989, the museum since 1993). Renovated and extended by
RWPA Architekten, Winterthur, June 2023 to May 2025: a corten-clad timber cube of a little over 300 m2 replaced the
1905 double house at the north-west corner, towards Toepferstrasse.

The record is the Stiftung Fotomuseum Winterthur; by the organisation rule it is drawn as the building it occupies.
The foundation is the client of the renovation and holds the whole of number 44 (exhibition halls, foyer, offices,
the new cube); Fotostiftung Schweiz is across the street at number 45 and is not drawn here.

Sources: the OpenStreetMap outlines of way 14107036 ('Fotomuseum Winterthur') and way 1384496690 (the new cube), which
agree with the architects' ground plan; the Baunetz Wissen project page (2025), with its photograph of the cube from
Toepferstrasse, plans, a section and the four elevations, from which the heights were scaled.

Published: the hall of about 22 x 22 m with three shed-roof segments; the cube of gut 300 m2; the three-storey head
building at the west end, the two-storey brick production wing of eleven bays, the single-storey annex at the east end,
the three-storey clinker finishing building. Scaled from the elevations and section (estimates, +-1 m): head building
eaves 10.5 m, ridge 12.6 m (gable to the street); production wing eaves 8 m, ridge 11.5 m (attic with roof lights);
east annex 5.3 m with a lean-to against the wing; finishing building eaves 8.6 m, top 10.8 m; hall walls 4.8 m with
saw teeth to 6.8 m; cube 6.3 m; low entrance block on Toepferstrasse 4 m; concrete lift tower 12.5 m.

`along` runs east-north-east (bearing 75.3) with the street front on Grueuzenstrasse, from its south-west corner
(along 0) to the east end (along 45.3); `out` runs south-south-east, so the street front is at out = 0 and the back
of the hall, towards Toepferstrasse, at out = -34.5. The pin stands inside the outline, on the hall.
"""

LAT, LON, BEARING = 47.4960753, 8.7385936, 75.3


def draw(h):
    s = h.site(BEARING, LAT, LON)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # street front: head building, production wing, east annex
    add(0, 9.4, -11.7, 0, 0, 12.6, 2.1, 'gabled')          # three storeys, gable to the street
    add(9.4, 39.7, -11.7, 0, 0, 11.5, 3.5, 'gabled')       # weaving wing, eleven bays, attic
    add(39.7, 45.3, -11.2, -1.9, 0, 5.3)                    # single-storey annex
    add(39.7, 42.0, -11.2, -1.9, 5.3, 6.8)                  # its lean-to against the wing

    # 1913 production hall with three shed segments, the teeth stepped
    add(15.2, 37.3, -34.5, -11.7, 0, 4.8)
    for i in range(3):
        a = 15.2 + i * 22.1 / 3
        w = 22.1 / 3
        for j, top in enumerate((5.3, 5.8, 6.3, 6.8)):
            add(a + w * j / 4, a + w * (j + 1) / 4, -34.0, -12.2, 4.8, top)

    # finishing building (1920s), its stair, and the low part behind
    add(37.3, 43.9, -25.0, -13.5, 0, 10.8, 2.2, 'hipped')
    add(42.2, 45.3, -13.5, -11.2, 0, 7.0)
    add(37.3, 43.9, -29.4, -25.0, 0, 4.3)

    # the new cube (RWPA, 2025), the entrance block on Toepferstrasse, the lift tower
    p.append(h.part(s.ring([(-2.4, -13.2), (4.2, -13.2), (4.2, -11.6), (12.1, -11.4), (12.1, -13.7), (14.9, -13.6),
                            (15.1, -27.7), (-2.3, -27.8)]), 0, 6.3))
    add(9.4, 15.1, -34.5, -27.7, 0, 4.0)
    add(13.0, 16.0, -14.5, -11.7, 0, 12.5)

    main = s.ring([(15.2, -34.5), (37.3, -34.1), (37.3, -29.4), (43.9, -29.4), (43.8, -14.0), (42.2, -14.1),
                   (42.3, -11.3), (45.3, -11.2), (45.3, -1.9), (43.5, -1.9), (43.5, 0), (0, 0), (-0.1, -11.7),
                   (12.1, -11.4), (12.1, -13.7), (14.9, -13.6)])
    cube = s.ring([(-2.4, -13.2), (4.2, -13.2), (4.2, -11.6), (12.1, -11.4), (12.1, -13.7), (14.9, -13.6),
                   (15.1, -27.7), (-2.3, -27.8)])
    entry = s.box(9.4, 15.1, -34.5, -27.7)

    mark = [
        '.#.........',
        '###........',
        '###.#####..',
        '#########..',
        '#########..',
        '#.#.#.#.###',
        '###########',
        '#.#.#.#.###',
        '###########',
    ]
    return {'o': [main, cube, entry], 'p': p, 'v': 345, 'g': mark}
