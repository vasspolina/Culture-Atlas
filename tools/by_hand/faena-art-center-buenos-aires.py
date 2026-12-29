"""Faena Art Center, Puerto Madero: the machine room of an early flour mill, with two plain boxes set on its street corners.

The mill's old machine room is the exhibition hall; the center opened in September 2011 (Wikipedia). It stands at Aime Paine
1169, on the corner of Azucena Villaflor, as OpenStreetMap also has it; that outline gives the hall's walls to the street and
the wall it shares with the Los Molinos flats. The flats, their gable and their tower are not the museum and are left out.
From Esri's aerial picture: the white roof of the hall, the terrace beside it, the north box and the podium before it.
Estimated from street photographs against vehicles and doors: hall 17.5 m, boxes 19 m, the glass floor under the
corner box 4.5 m, the podium 3 m, how far the bays are set back, and the rise of the hall roof.

`along` runs south with the front on Aime Paine, `out` runs west, away from that street.
"""


def draw(h):
    s = h.site(173.7, -34.6113, -58.3621)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The hall: the part under the terrace along the street, and the tall part under the white roof.
    box(-24, 23, -4.9, 6.5, 16.6)
    box(-24, 23, 6.5, 18.4, 16.6)
    p.append(h.part(s.box(-24, 22.4, 6.5, 18.4), 16.6, 18.6, 2.0, 'gabled'))
    # The street front between the boxes: four piers, a plinth and the deep band with the name, round three tall bays.
    for a in (-24.4, -12.9, -1.4, 10.1):
        box(a, a + 2.4, -5.7, -4.9, 17.5)
    box(-24.4, 12.5, -5.7, -4.9, 4.0)
    box(-24.4, 12.5, -5.7, -4.9, 17.5, 14.4)
    # The same order on Azucena Villaflor, beside the flats, and on the north end behind the podium.
    for a0, a1 in ((23, 23.8), (-24.8, -24)):
        for o in (6.0, 16.4):
            box(a0, a1, o, o + 2.0, 17.5)
        box(a0, a1, 6.0, 18.4, 4.0)
        box(a0, a1, 6.0, 18.4, 17.5, 14.4)
    # The box on the south-east corner, over a set-back glass floor.
    box(13.2, 23.6, -5.2, 5.2, 4.5)
    box(12.5, 25.0, -7.0, 6.0, 19.0, 4.5)
    # The box at the north end, on its low base, and the stone podium with steps to the door.
    box(-36, -24.4, -6.2, 5.6, 4.0)
    box(-36.4, -24.4, -6.6, 6.0, 19.0, 4.0)
    box(-36, -24.8, 6.0, 14.5, 3.0)
    box(-36, -24.8, 14.5, 16.0, 1.5)
    ring = s.ring([(-36.4, -6.6), (12.5, -6.2), (12.5, -7.0), (25.0, -7.0), (25.0, 6.0), (23.8, 6.0), (23.8, 18.4), (-24.8, 18.4),
                   (-24.8, 16.0), (-36.4, 16.0)])
    mark = ['###......##',
            '###########',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '.##########',
            '.##.#.#.###']
    # Seen from the crossing at the south-east corner.
    return {'o': [ring], 'p': p, 'v': 310, 'g': mark}
