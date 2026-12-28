"""The Courtyard, Edgar Street, Hereford: theatre and arts centre, opened 1998, Glenn Howells Architects.

A long glass foyer with a flat roof, slatted canopies on thin posts in front of its two ends, and behind it the closed boxes of the
main house: stage, auditorium and, past a glazed gap, the studio. The rooms at the back stand under a roof as low as the foyer's.

Seen: the architects' own page (two photographs, ground plan, east elevation, long section), one photograph from Visit Herefordshire,
satellite picture. Taken from the drawings, scaled to the building's 55.5 m on the satellite picture: stage 13.5 m, auditorium, studio
and scene dock 11.6, foyer and back rooms 8.6, canopies at the foyer's roof; the plan. OpenStreetMap's outline gives the position.
Estimated: post thickness, the canopies' exact depth. The new entrance and upstairs room of 2020 are inside this outline. Left out:
plant and solar panels on the roof, the slats, the small hut by the car park.

Frame: h.site(18.7) at 52.06121, -2.719 (the record's pin was about 150 m to the north-east): `along` runs from the foyer to the back,
north-north-east, `out` east-south-east towards the studio, in metres.
"""


def draw(h):
    s = h.site(18.7, 52.06121, -2.719)
    P, b = h.part, s.box
    p = [P(b(-16.3, -8.7, -27.5, 28), 0, 8.6), P(b(-8.7, 15.4, 9.6, 16.3), 0, 8.6), P(b(-8.7, -4.7, -8.5, 28), 0, 8.6),   # foyer
         P(b(9.7, 15.4, -8.5, 28), 0, 8.6),
         P(b(-8.7, 15.4, -27.5, -21.7), 0, 11.6), P(b(10.5, 15.4, -21.7, -8.5), 0, 11.6),
         P(b(-8.7, 10.5, -21.7, -8.5), 0, 13.5), P(b(-4.7, 9.7, -8.5, 9.6), 0, 11.6), P(b(-4.7, 9.7, 16.3, 28), 0, 11.6),
         P(b(-23.3, -16.3, 9.4, 28), 8.3, 8.6), P(b(-23.3, -16.3, -27.5, -8.5), 8.3, 8.6), P(b(-19.6, -16.3, -8.5, 9.4), 8.3, 8.6)]
    for a, os in ((-23.1, [9.6 + 3.64 * i for i in range(6)] + [-27.3 + 3.72 * i for i in range(6)]), (-19.4, [-5, -1.4, 2.2, 5.9])):
        for o in os:
            p.append(P(b(a - .16, a + .16, o - .16, o + .16), 0, 8.3))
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
