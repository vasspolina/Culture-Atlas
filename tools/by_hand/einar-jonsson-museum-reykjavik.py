"""Einar Jonsson Museum (Hnitbjorg), Hallgrimstorg 3, Reykjavik, built from 1916 and opened on 24 June 1923. The sculptor
designed it himself, with the architect Einar Erlendsson, who signed the drawing of 1916 (Icelandic Wikipedia).

Drawn: the tall middle block with its narrower back, the two lower wings, the projecting entrance, the landing with a
flight of steps to each side, and the single-storey flat-roofed annex at each end. The ribs of the walls, the garden and
the street wall are left out.

Sources: OpenStreetMap way 102269963 for the overall outline and the depths; photographs on Wikimedia Commons (square on
from the front, from the front corner, and from the tower of Hallgrimskirkja) for the shape and the proportions; dated
satellite pictures, which agree with the outline once their lean is allowed for.

No published or measured height was found. The heights are scaled from the front photograph against the mapped length of
the main building (20.7 m): middle 12.1 m, wings 9.3, entrance 6.2, landing 2.6; annexes 4.2. They may be out by about
a metre. The front photograph shows two equal wings, so the middle block is centred, where the map has it a little to
the south. The ground is the lawn, a metre or so above the street.

`along` runs along the front from south-east to north-west (bearing 329.5), `out` runs toward the church square (59.5).
"""


def draw(h):
    s = h.site(329.5, 64.141877, -21.928901)
    P, B = h.part, s.box

    def steps(a0, a1, falls):
        q = P(B(a0, a1, 8.4, 10.2), 0, 2.6, 2.6, 'skillion')
        q[5] = falls
        return q

    p = [
        P(B(-4.3, 5.0, -3.2, 4.9), 0, 12.1),
        P(B(-2.2, 2.9, -6.0, -3.2), 0, 11.6),
        P(B(-10.0, -4.3, -3.2, 4.2), 0, 9.3),
        P(B(5.0, 10.7, -3.2, 4.2), 0, 9.3),
        P(B(-2.4, 3.1, 4.9, 7.0), 0, 6.2),
        P(B(-2.6, 3.3, 7.0, 10.2), 0, 2.6),
        steps(-7.6, -2.6, 149.5),
        steps(3.3, 8.3, 329.5),
        P(B(-16.7, -10.0, -6.4, 7.4), 0, 4.2),
        P(B(10.7, 17.4, -6.5, 6.9), 0, 4.2),
    ]
    outline = s.ring([(-16.7, -6.4), (-10.0, -6.4), (-10.0, -3.2), (-2.2, -3.2), (-2.2, -6.0), (2.9, -6.0), (2.9, -3.2), (10.7, -3.2),
                      (10.7, -6.5), (17.4, -6.5), (17.4, 6.9), (10.7, 6.9), (10.7, 4.2), (5.0, 4.2), (5.0, 4.9), (3.1, 4.9),
                      (3.1, 8.4), (8.3, 8.4), (8.3, 10.2), (-7.6, 10.2), (-7.6, 8.4), (-2.4, 8.4), (-2.4, 4.9), (-4.3, 4.9),
                      (-4.3, 4.2), (-10.0, 4.2), (-10.0, 7.4), (-16.7, 7.4)])
    g = ['...........',
         '...#.#.#...',
         '...#####...',
         '...#.#.#...',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '####...####',
         '####.#.####',
         '###########',
         '...........']
    return {'o': [outline], 'p': p, 'v': 262, 'g': g}
