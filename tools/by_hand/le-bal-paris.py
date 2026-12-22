"""Le BAL, 6 impasse de la Defense, Paris 18e: a dance hall, cabaret and hotel of the 1920s at the end of a cobbled
impasse off the place de Clichy, taken over by the Ville de Paris in 2006 and opened in 2010 by Raymond Depardon and
Diane Dufour as an exhibition space for documentary images (two halls, a bookshop and the Bal Cafe).

The record is an association, but it has a building of its own: OpenStreetMap maps it as way 76031543, named "Le BAL",
amenity arts_centre, 6 impasse de la Defense, Wikidata Q21203853 (whose coordinates fall inside the outline). The
outline, from the cadastre, is kept as mapped: a near rectangle 17.8 m along the impasse and 21.8 m deep, with a
shallow recess in the middle of the front for the entrance. OpenStreetMap gives no height.

Seen: two Wikimedia Commons views up the impasse ("Impasse de la Defense, Paris 18 February 2017.jpg" and "Impasse
Defense - Paris XVIII (FR75) - 2021-08-04 - 2.jpg"): a tall, plain rendered front with the name in big letters set
vertically, standing above the three-storey neighbour at the mouth of the impasse, lower walls on either side. The
roof and the back are not seen in any view found. No published heights or architect for the 2010 conversion were
found. Estimated: the front at 13 m (above the three-storey neighbour, below the five-storey blocks behind), the hall
behind it at 11 m with a flat roof.

`along` runs north-east up the impasse (bearing 48.7), `out` runs south-east, from the impasse into the building; the
front is at out = -11.3 and the back at out = 10.5. The pin stands inside the building.
"""

FRONT = 13.0
HALL = 11.0


def draw(h):
    s = h.site(48.7)
    part = h.part
    outline = s.ring([
        (8.9, -11.3), (4.2, -11.3), (4.2, -8.9), (1.7, -8.9), (1.7, -9.7), (-4.0, -9.7), (-4.0, -8.7), (-5.8, -8.7),
        (-5.8, -11.0), (-8.6, -11.0), (-8.9, -2.3), (-6.5, -2.4), (-7.1, -0.3), (-7.3, 10.6), (8.6, 10.3),
        (8.7, 1.7)])
    p = [
        # The hall, on the whole outline.
        part(outline, 0, HALL),
        # The tall front on the impasse, with the recessed entrance in the middle.
        part(s.ring([(8.9, -11.3), (4.2, -11.3), (4.2, -8.9), (1.7, -8.9), (1.7, -9.7), (-4.0, -9.7), (-4.0, -8.7),
                     (-5.8, -8.7), (-5.8, -11.0), (-8.6, -11.0), (-8.7, -7.5), (8.9, -7.5)]), HALL, FRONT),
    ]
    return {
        'o': [outline],
        'p': p,
        'v': 138.7,
        'g': [
            '...........',
            '.#########.',
            '.#.......#.',
            '.#.##.##.#.',
            '.#.#..#..#.',
            '.#.##.##.#.',
            '.#.#..#..#.',
            '.#.##.##.#.',
            '.#.......#.',
            '.#..###..#.',
            '.####.####.',
        ],
    }
