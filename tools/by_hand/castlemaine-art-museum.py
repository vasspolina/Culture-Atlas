"""Castlemaine Art Museum, 14 Lyttleton Street: Percy Meldrum's Art Deco gallery of 1931, a windowless cream brick
front under a sandstone frieze with a taller entrance pylon in the middle, raised on a terrace with steps; the
later galleries (1960s to 2000) run back behind it at about the same height.

The plan is read from the State of Victoria's aerial picture, with OpenStreetMap's outline (way 189509609,
"Castlemaine Art Gallery and Museum") for place: the building is 20 m wide and 47.7 m deep, with a strip 3.2 m
wide added on the west side at the back; the mapped outline has the east wall about 2 m too far east. The front
comes from photographs that show the name cut over the door (artdeco.org.au, Mount Alexander Shire, pgav.org.au,
victorianplaces.com.au). No height is published. The front wall stands about 6 m over the door sill, read from a
man standing at the door, and the sill about 1.3 m over the street (eight steps), so 7.2 m; the pylon rises
0.4 m more. The heights behind the 1931 part (6.5, 6 and 4.5 m) are estimates from the shadows in the aerial
picture. The street falls to the east; the drawing stands on level ground.

`along` runs east-south-east along the front (bearing 98.8), `out` runs back from the street; zero is the pin.
"""


def draw(h):
    s = h.site(98.8, -37.0646369, 144.2159994)
    P = h.part
    c = -1.5                                                  # the middle of the front
    parts = [
        P(s.box(-11.5, 8.5, -17.0, 6.5), 0, 7.2),             # the 1931 galleries behind the frieze
        P(s.box(c - 2.2, c + 2.2, -17.6, -15.5), 0, 7.6),     # the entrance pylon
        P(s.box(-11.5, 8.5, 6.5, 17.5), 0, 6.5),              # the galleries added behind
        P(s.box(-11.5, 8.5, 17.5, 30.7), 0, 6.0),             # the back
        P(s.box(-14.7, -11.5, 17.3, 30.7), 0, 4.5),           # the strip on the west side of the back
        P(s.box(-11.5, c - 2.2, -20.3, -17.0), 0, 1.5),       # the terrace, west of the steps
        P(s.box(c + 2.2, 8.5, -20.3, -17.0), 0, 1.5),         # the terrace, east of the steps
        P(s.box(c - 2.2, c + 2.2, -20.3, -19.3), 0, 0.45),    # the steps
        P(s.box(c - 2.2, c + 2.2, -19.3, -18.3), 0, 0.9),
        P(s.box(c - 2.2, c + 2.2, -18.3, -17.0), 0, 1.3),
    ]
    outline = s.ring([(-11.5, -20.3), (8.5, -20.3), (8.5, 30.7), (-14.7, 30.7), (-14.7, 17.3), (-11.5, 17.3)])
    return {
        'o': [outline],
        'p': parts,
        'v': 188.8,
        'g': [
            '...........',
            '....###....',
            '###########',
            '#.#.###.#.#',
            '###########',
            '####...####',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '...#####...',
            '###########',
        ],
    }
