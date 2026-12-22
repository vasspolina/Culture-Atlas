"""Erarta, Museum and Galleries of Contemporary Art, 29th Line of Vasilyevsky Island 2, St Petersburg: a five-storey
building in Stalinist neoclassicism, built in 1951 for the Vasileostrovsky district committee of the Communist Party,
later the Lebedev Synthetic Rubber Research Institute, a private museum of contemporary art since 2010. Architect not
named in the sources read.

Sources: English and Russian Wikipedia (1951, five storeys, the style; no dimensions), the OpenStreetMap outline of
way 45966528 (29-ya liniya 2, 5 levels; the museum's node stands inside it), and two Wikimedia Commons photographs of
the street front ("Muziy SPb 2010 3180.jpg", "Музей современного искусства Эрарта.jpg"): a long plastered front on the
garden towards the 28th-29th Lines, two storeys of base with a balustrade on top, above it a giant order of eight white
columns through floors three to five in front of a recessed wall, a full entablature and a plain attic over the
colonnade carrying the lettering (the ERARTA sign on the roof is left out), end sections stepping forward, and the
modern white entrance portal of square piers at the foot of the colonnade.

Published: five storeys, 1951. Plan from the mapped outline (the front on the garden steps forward at both ends and at
the colonnade, which is where the columns are put). Estimated from the photographs: base storeys and balcony 9 m,
columns to 21 m, entablature to 23.5 m, main cornice 22.5 m, attic over the colonnade to 26 m, the entrance portal
7 m, the colonnade's wall set back about 2.5 m behind the columns.

`along` runs north-north-west (bearing 330.3) with the 28th-29th Lines, from the south corner of the mapped outline;
`out` runs east-north-east, from the back on the Srednegavansky prospekt (out = 0) to the street front on the garden
(out = 35 to 40); the street itself is at out = 71 to 79. The pin is about 15 m east of the front, in the garden
in front of it; the building's middle is at about 59.93214, 30.25120.
"""

CORNICE = 22.5
BASE = 9.0


def draw(h):
    s = h.site(330.3, 59.9316968, 30.2512576)
    part = h.part
    front = [(0.0, 0.0), (13.4, 0.0), (53.4, 0.0), (53.4, 22.5), (65.8, 22.5), (65.8, 17.3), (74.9, 17.3),
             (74.9, 22.2), (89.3, 22.2), (89.3, 39.8), (72.4, 39.8), (72.4, 34.5)]
    end = [(14.9, 34.9), (14.9, 39.0), (0.0, 39.0)]
    outline = s.ring(front + [(57.1, 34.5), (57.1, 36.8), (44.8, 36.8), (30.5, 36.7), (30.5, 35.0)] + end)
    upper = s.ring(front + [(57.1, 34.5), (57.1, 32.5), (30.5, 32.5), (30.5, 35.0)] + end)
    p = []
    # The base storeys on the whole outline, with the colonnade's balcony on top of them.
    p.append(part(outline, 0, BASE))
    # Floors three to five, the wall behind the colonnade set back.
    p.append(part(upper, BASE, CORNICE))
    # The end sections, a little higher at the cornice.
    p.append(part(s.box(0.0, 14.9, 33.0, 39.0), CORNICE, CORNICE + 1.0))
    p.append(part(s.box(72.4, 89.3, 33.0, 39.8), CORNICE, CORNICE + 1.0))
    # The giant order: eight columns through floors three to five.
    for i in range(8):
        a = 31.6 + i * (55.9 - 31.6) / 7
        p.append(part(s.circle(a, 35.6, 0.65, 16), BASE, 21.0))
    # Entablature and attic over the colonnade.
    p.append(part(s.box(30.5, 57.1, 32.5, 36.8), 21.0, 23.5))
    p.append(part(s.box(31.5, 56.1, 32.5, 36.0), 23.5, 26.0))
    # The modern entrance portal of square piers at the foot of the colonnade.
    p.append(part(s.box(37.5, 51.5, 36.8, 40.5), 0, 7.0))
    return {
        'o': [outline],
        'p': p,
        'v': 240,
        'g': [
            "...........",
            "..#######..",
            "###########",
            "#.#.#.#.#.#",
            "#.#.#.#.#.#",
            "#.#.#.#.#.#",
            "###########",
            "#.#.#.#.#.#",
            "#.#.###.#.#",
            "#####.#####",
        ],
    }
