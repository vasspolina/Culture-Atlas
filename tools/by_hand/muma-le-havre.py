"""MuMa, Musee d'art moderne Andre Malraux, Le Havre, 2 boulevard Clemenceau: a glass and steel box on a concrete
base facing the sea, by Guy Lagneau, Michel Weill, Jean Dimitrijevic and Raymond Audigier, with Jean Prouve; opened
24 June 1961 and reworked 1995-1999 by Laurent and Emmanuelle Beaudouin.

Its mark is the flat sunscreen of aluminium blades held on thin posts well above the glass roof and reaching past the
walls to the sea and to the north. White concrete walls carry a terrace along the sea front and close a sunken court at
the south end, which a footbridge crosses to the door.

Sources: the museum's architecture page and photographs (muma-lehavre.fr); open street photographs (Panoramax);
OpenStreetMap's outline from the cadastre; IGN's aerial photograph and LiDAR HD heights. Measured, to about half a
metre and taken from street level on the east side: the outline, the sunscreen (13.6 m), the glass box (10 m at the
roof edge), the terrace (2.4 m) and the court wall (3.8 m). Estimated: the thickness of the sunscreen, its posts (their
spacing follows the seams seen from the air), and the ridges of the glass roof under it, drawn as three with 1.8 m of
rise. The sunken court is drawn level with the street. The sculpture Le Signal by Adam, before the entrance, is left out.

Frame: h.site(58.5, 49.484990, 0.102700): `along` runs inland from the sea front, `out` runs south-south-east, in metres.
"""


def draw(h):
    s = h.site(58.5, 49.484990, 0.102700)
    P = h.part
    b = s.box
    p = [
        # terrace on the sea front, and the plinth before it
        P(b(-26.9, -16.5, -25.2, 22.8), 0, 2.4),
        P(b(-33.5, -26.9, -13.0, -7.9), 0, 2.1),
        # the glass box and the ridges of its roof
        P(b(-16.5, 14.7, -25.6, 30.3), 0, 10.0),
        P(b(-16.5, -6.1, -25.6, 25.6), 10.0, 11.8, 1.8, 'gabled'),
        P(b(-6.1, 4.3, -25.6, 25.6), 10.0, 11.8, 1.8, 'gabled'),
        P(b(4.3, 14.7, -25.6, 25.6), 10.0, 11.8, 1.8, 'gabled'),
        # the sunscreen
        P(b(-18.6, 16.3, -26.8, 25.6), 13.1, 13.6),
        # walls of the court and the footbridge
        P(b(-27.1, -26.7, 22.8, 37.6), 0, 3.8),
        P(b(-26.7, -9.0, 37.2, 37.6), 0, 3.8),
        P(b(-5.5, 17.6, 37.2, 37.6), 0, 3.8),
        P(b(-9.0, -5.5, 30.3, 37.6), 1.2, 1.7),
    ]
    # posts of the sunscreen, on the edges of the box
    for i in range(8):
        o = -22.7 + 6.03 * i
        p += [P(b(a - .2, a + .2, o - .2, o + .2), 10.0, 13.1) for a in (-15.8, 14.0)]
    p += [P(b(a - .2, a + .2, o - .2, o + .2), 10.0, 13.1) for a in (-6.1, 4.3) for o in (-25.0, 25.2)]
    out = [(-26.9, -25.2), (-16.5, -25.6), (14.7, -25.6), (14.7, 30.3), (-5.5, 30.3), (-5.5, 37.6), (-9.0, 37.6), (-9.0, 30.3), (-16.5, 30.3),
           (-16.5, 22.8), (-26.9, 22.8), (-26.9, -7.9), (-33.5, -7.9), (-33.5, -13.0), (-26.9, -13.0)]
    return {
        'o': [s.ring(out)],
        'p': p,
        'v': 100,
        'g': [
            '###########',
            '.#..#..#..#',
            '.##########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.##########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '###########',
        ],
    }
