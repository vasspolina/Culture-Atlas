"""West Den Haag in the former United States embassy, Lange Voorhout 102, The Hague (Marcel Breuer, designed 1956,
built 1957 to 1959; a rijksmonument since 2017, owned by the city since 2018, run by ANNA Vastgoed and West since 2019).

The record is an organisation, but it occupies this building and names it, so the building is drawn. Breuer set two
rectangular wings of four storeys at right angles on the corner of the Lange Voorhout and the Korte Voorhout: the
chancery, its long side and entrance on the Lange Voorhout, and the slightly larger public (USIS) wing along the Korte
Voorhout, joined by a recessed four-storey glass link. The chancery's end stands a few metres forward of the USIS
wing on the Korte Voorhout. Both wings are load-bearing concrete clad in Muschelkalk with the trapezoid windows, and
stand on a dark brick plinth set back under them, the ground floor raised 1.5 m. Behind them a raised court holds a
garden, screened from the neighbours by a high wall of black glazed brick, and a trapezoid auditorium whose roof rises
towards the chancery; behind it a ramp drops to the car park under the court.

Sources: the city's cultural-historical survey "Bouwen aan diplomatie" (Galema and Hooimeijer, 2008: text, floor plans
with a scale bar, photographs of the Korte Voorhout front, the link, the court and the auditorium); the Rijksmonumenten
register (532222: embassy, court with wall over the car park, auditorium, security unit); the OpenStreetMap outline
(way 29406485), which matches the survey's plans and is used for `o` and for the wings' positions.
Published: four storeys, ground floor 1.5 m above the street, two wings at right angles, the height set to the eaves
of the Koninklijke Schouwburg opposite; 18 m is the zoning maximum. Estimated: walls 16.5 m (scaled from the 1959
photograph of the Korte Voorhout front against the 39 m wing), the link 15.5 m, the plinth set back 0.4 m, the
auditorium 9.5 m falling to 6 m, the court wall 9 m, the Lange Voorhout balcony at the second floor. Wing widths
(chancery 12.5 m, USIS 12 m) and the link's place come from the outline and the plans.

`along` runs east-north-east (bearing 59) along the Korte Voorhout front from the chancery's south-west corner;
`out` runs south-south-east towards the Korte Voorhout, so the building lies at negative out: the Lange Voorhout front
is along = 0, out = 0 to -40. The pin stands just inside the chancery, on the building.
"""

TOP = 16.5       # both wings
LINK = 15.5      # the glass link
PLINTH = 1.5     # the raised ground floor over the recessed brick plinth
SET = 0.4        # how far the plinth stands back


def draw(h):
    s = h.site(59, 52.0824207, 4.3150813)
    part = h.part
    o = s.ring([
        (57.5, -1.9), (18.5, -2.3), (18.6, -9.8), (12.7, -9.9), (12.5, 0.1), (0.0, 0.0), (0.5, -40.0), (33.8, -39.7),
        (33.8, -36.4), (31.1, -36.3), (31.1, -31.3), (60.7, -24.2), (60.6, -14.2), (57.6, -14.2)])
    p = []

    def wing(a0, a1, o0, o1):
        # the recessed plinth, then the stone box floating over it
        p.append(part(s.box(a0 + SET, a1 - SET, o0 - SET, o1 + SET), 0, PLINTH))
        p.append(part(s.box(a0, a1, o0, o1), PLINTH, TOP))

    wing(0.0, 12.5, 0.0, -40.0)          # chancery, long side on the Lange Voorhout
    wing(18.5, 57.5, -2.0, -14.2)        # USIS wing on the Korte Voorhout, set back 2 m
    p.append(part(s.box(12.5, 18.5, -9.9, -14.2), 0, LINK))      # the recessed glass link
    # The ambassador's balcony on the Lange Voorhout front, second floor.
    p.append(part(s.box(-0.9, 0.0, -31.9, -25.4), 8.6, 9.8))
    # The raised court (garden half) and its high black-brick wall to the neighbours.
    p.append(part(s.box(12.5, 31.0, -14.2, -39.6), 0, PLINTH))
    p.append(part(s.box(12.5, 33.8, -39.0, -39.7), 0, 9.0))
    # The auditorium: a trapezoid, narrow end to the Smidsplein, roof rising towards the chancery (stepped).
    west, east = (34.0, -16.8, -30.5), (47.0, -18.5, -26.5)
    steps = [9.5, 8.6, 7.7, 6.8, 6.0]
    n = len(steps)
    for i, top in enumerate(steps):
        f0, f1 = i / n, (i + 1) / n
        a0 = west[0] + (east[0] - west[0]) * f0
        a1 = west[0] + (east[0] - west[0]) * f1
        s0 = west[1] + (east[1] - west[1]) * f0
        n0 = west[2] + (east[2] - west[2]) * f0
        s1 = west[1] + (east[1] - west[1]) * f1
        n1 = west[2] + (east[2] - west[2]) * f1
        p.append(part(s.ring([(a0, s0), (a1, s1), (a1, n1), (a0, n0)]), 0, top))

    mark = [
        "...........",
        "###.#######",
        "#.#.#.#.#.#",
        "###.##.#.##",
        "#.#.#.#.#.#",
        "###.##.#.##",
        "#.#.#.#.#.#",
        "###.#######",
        ".#...#####.",
    ]
    return {'o': [o], 'p': p, 'v': 20, 'g': mark}
