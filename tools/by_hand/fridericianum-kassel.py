"""Fridericianum, Friedrichsplatz 18, Kassel (Simon Louis du Ry, built 1769 to 1779; the semicircular Staendesaal added
at the back in 1810; gutted in 1943 and rebuilt with three storeys after the war).

A three-wing classicist block: the main front, nineteen axes long, faces south-west onto the Friedrichsplatz, with a
portico of six free-standing Ionic columns on steps and a pediment ("MVSEVM FRIDERICIANVM"), and a raised attic behind
it carrying statues. Two wings run back to the north-east and close a court, in which the Staendesaal stands as a half
round under a flat dome. A balustrade with vases runs round the whole roof line, with a low dark hipped roof behind it.
At the end of the south-east wing, joined to it, stands the Zwehrenturm (a city tower of 1330, remodelled by du Ry and
used as an observatory): a tall square tower, turned 45 degrees to the building, with a balconied top storey.

Sources: OpenStreetMap (way 61690067 and its parts, way 128108936 the Zwehrenturm and its top part 892616937), whose
outline, column positions and steps are taken as they are; German Wikipedia "Museum Fridericianum" (du Ry, dates,
nineteen axes, six Ionic columns, Staendesaal, Zwehrenturm joined to the building); Wikimedia Commons photographs
"Kassel_asv2022-02_img22_Fridericianum.jpg" (main front from the square) and "Fridericianum_ZwehrenerTurm_Kassel.jpg"
(front and south-east wing with the tower). No published heights were found: all heights are estimated from the
photographs, scaled by the facade (two tall storeys, about 14.5 m to the cornice, the balustrade about 1 m over it);
the portico columns about 10 m on a 1 m plinth of steps; the pediment top about 16 m; the attic about 17.5 m; the hipped
roof about 18.5 m; the Staendesaal 10 m with its flat dome to 12.5 m; the Zwehrenturm about 21 m to its balcony and
27.5 m to its top balustrade. Measured from the outline: front 82.6 m, wings 43.8 m deep and 15.7 m wide, main block
about 17 m deep, portico 24.7 m wide and 4.5 m deep.

Frame: `along` runs south-east along the main front from its north-west corner, `out` runs south-west, toward the
square (the front wall at out = 0, the wings reach out = -43.8). The pin stands on the court, at the Staendesaal.
"""
import math

CORNER = (51.3138846, 9.4969387)          # north-west front corner (OSM)
TOWER = [(69.8, -51.7), (78.8, -60.9), (81.8, -57.9), (84.9, -54.8), (76.0, -45.6), (72.7, -48.8)]   # OSM way 128108936, in the frame


def draw(h):
    s = h.site(135.8, *CORNER)
    P = []

    def add(ring, base, top, roof=0, shape=''):
        P.append(h.part(ring, base, top, roof, shape))

    # Main block and wings: walls to the cornice and balustrade, low hipped roofs behind the balustrade.
    add(s.box(0, 82.6, -17, 0), 0, 15.5)
    add(s.box(0, 15.7, -43.8, -17), 0, 15.5)
    add(s.box(67, 82.6, -43.8, -17), 0, 15.5)
    add(s.box(1.5, 81.1, -15.5, -1.5), 15.5, 18.5, 3, 'hipped')
    add(s.box(1.5, 14.2, -42.3, -15.5), 15.5, 18.5, 3, 'hipped')
    add(s.box(68.5, 81.1, -42.3, -15.5), 15.5, 18.5, 3, 'hipped')
    # Raised attic behind the pediment, with the statues.
    add(s.box(31, 52.3, -7, 0), 15.5, 17.5)
    # The portico: steps, six columns (OSM positions), entablature, pediment stepped down from the front.
    add(s.box(29.3, 54.0, 0, 4.5), 0, 1)
    for a in (30.3, 34.7, 39.2, 43.8, 48.1, 52.6):
        add(s.circle(a, 3.9, 0.6, 12), 1, 11)
    add(s.box(29.3, 54.0, 0, 4.5), 11, 12.5)
    for i, half in enumerate((12.35, 9.3, 6.2, 3.1)):
        add(s.box(41.65 - half, 41.65 + half, 0, 4.5), 12.5 + i * 0.9, 13.4 + i * 0.9)
    # Low links in the court, and the Staendesaal: a half round of 13.6 m radius under a flat dome.
    add(s.box(15.7, 67, -20.5, -17), 0, 9)
    half = [(42 + 13.6 * math.cos(math.radians(d)), -20.5 + 13.6 * math.sin(math.radians(d))) for d in range(180, 361, 10)]
    add(s.ring(half), 0, 10)
    add(s.ring([(42 + 11 * math.cos(math.radians(d)), -20.5 + 11 * math.sin(math.radians(d))) for d in range(0, 360, 15)]),
        10, 12.5, 2.5, 'dome')
    # Zwehrenturm and the block that joins it to the south-east wing.
    add(s.ring([(77.6, -43.8), (82.6, -43.8), (82.3, -45.9), (81.4, -47.8), (79.9, -49.5), (75.9, -45.6)]), 0, 12)
    add(s.ring(TOWER), 0, 21)
    add(s.ring([(71.5, -50.2), (74.4, -53.2), (74.4, -56.2), (77.0, -58.8), (80.3, -59.1), (83.0, -56.5), (82.9, -53.0),
                (80.4, -50.4), (77.1, -50.5), (74.1, -47.6)]), 21, 27.5)

    outline = s.ring([(0, 0), (29.3, 0), (29.3, 4.5), (54.0, 4.5), (54.0, 0), (82.6, 0), (82.6, -43.8), (82.3, -45.9),
                      (81.4, -47.8), (84.9, -54.8), (81.8, -57.9), (78.8, -60.9), (69.8, -51.7), (72.7, -48.8),
                      (75.9, -45.6), (77.6, -43.8), (67, -43.8), (67, -20.5)] +
                     [(42 + 13.6 * math.cos(math.radians(d)), -20.5 + 13.6 * math.sin(math.radians(d))) for d in range(360, 179, -10)] +
                     [(15.7, -20.5), (15.7, -43.8), (0, -43.8)])
    return {
        'o': [outline],
        'p': P,
        # Looking north-east at the portico, a little from the south so the south-east wing and the tower show.
        'v': 60,
        'g': [
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
