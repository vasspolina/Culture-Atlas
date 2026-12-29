"""The Courtyard, Edgar Street, Hereford: theatre and arts centre, opened 1998, Glenn Howells Architects.

A long glass foyer with a flat roof, slatted canopies on thin posts in front of its two ends, and behind it the closed boxes of the
main house: stage, auditorium and, past a glazed gap, the studio. The rooms at the back stand under a roof as low as the foyer's.

Seen: the architects' own page (two photographs, ground plan, east elevation, long section), one photograph from Visit Herefordshire,
satellite picture. Measured on the Environment Agency's open 1 m lidar, above the pavement at the foyer (54.4 m above sea): stage 13 m,
auditorium 11.4, studio 11.4, scene dock and side stage 11.2, foyer and back rooms 8.6, canopies 8.4. (The architects' drawings, scaled,
had given 13.5, 11.6 and 8.6.) The plan comes from the architects' drawings; OpenStreetMap's outline and the lidar agree on the position,
2.9 m further from the road than the satellite picture shows it.
Estimated: post thickness, the canopies' exact depth. The new entrance and upstairs room of 2020 are inside this outline. Left out:
plant and solar panels on the roof, the sunk plant decks in the scene dock's roof, the slats, the small hut by the car park.

Frame: h.site(18.7) at 52.061235, -2.718986: `along` runs from the foyer to the back, north-north-east, `out` east-south-east towards the
studio, in metres.
"""


def draw(h):
    s = h.site(18.7, 52.061235, -2.718986)
    P, b = h.part, s.box
    p = [P(b(-16.3, -8.7, -27.5, 28), 0, 8.6), P(b(-8.7, 15.4, 10.2, 16.3), 0, 8.6), P(b(-8.7, -6.5, 16.3, 28), 0, 8.6),       # foyer
         P(b(9.3, 15.4, -8, 28), 0, 8.6),
         P(b(-8.7, 15.4, -27.5, -21.7), 0, 11.2), P(b(10.5, 15.4, -21.7, -7.5), 0, 11.2),
         P(b(-9.5, 10.5, -21.7, -7.5), 0, 13), P(b(-9.3, -6, -7.5, 10.2), 0, 10.9), P(b(-6, 9.3, -7.5, 10.2), 0, 11.4), P(b(-6.5, 9.3, 16.3, 28), 0, 11.4),
         P(b(-23.3, -16.3, 9.4, 28), 8.1, 8.4), P(b(-23.3, -16.3, -27.5, -8.5), 8.1, 8.4), P(b(-19.6, -16.3, -8.5, 9.4), 8.1, 8.4)]
    for a, os in ((-23.1, [9.6 + 3.64 * i for i in range(6)] + [-27.3 + 3.72 * i for i in range(6)]), (-19.4, [-5, -1.4, 2.2, 5.9])):
        for o in os:
            p.append(P(b(a - .16, a + .16, o - .16, o + .16), 0, 8.1))
    return {'o': [b(-16.3, 15.4, -27.5, 28)], 'p': p, 'v': 345, 'g': [
        '......####.',
        '......####.',
        '...########',
        '...########',
        '###########',
        '###########',
        '#.#.#.#####',
        '#.#.#.#####',
        '#.#.#.#####',
        '#.#.#.#####']}
