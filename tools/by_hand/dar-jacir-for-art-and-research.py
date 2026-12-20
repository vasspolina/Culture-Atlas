"""Dar Jacir for Art and Research, Bethlehem: the Jacir family house on the Jerusalem-Hebron road.

A limestone house of two storeys over a basement, built from 1888 by Yusuf Ibrahim Jacir, mukhtar of Bethlehem
(darjacir.com; AramcoWorld 2020). It stands just south of the Suleiman Jacir palace (1910-14, now the Jacir Palace
Hotel), set back from the road behind terraces and a garden. The art centre opened here in 2014.

Sources: OpenStreetMap way 339908754 ("Jacir Family Historical House"), the footprint used here as it is mapped,
about 16.3 m by 14.3 m with a shallow 1 m projection on its north side, facing the palace. The massing comes
from a Scholten photograph of the palace taken from the north-east in the 1920s-30s (Wikimedia Commons, "Building,
NINO F Scholten Weg Jerusalem Bethlehem 056"), where the house shows beside the palace gate: a taller block at the
back (west), a lower part towards the road with paired pointed windows, and a small gabled roof room on the lower
roof. A 2022 street photograph (Commons, "Holy Land 2022 (1) P461") shows the same taller stone block south of
the palace. No published heights: the 10.5 m and 7.5 m are estimates from the photograph's courses and windows
against the palace's two storeys; the plan split between the two parts is estimated too.

The record's pin (31.715, 35.201) is rounded and lies about 220 m south-west of the house, which stands at about
31.71707, 35.20111.

along runs north-north-east (bearing 26.5) up the west wall from its south-west corner; out runs east-south-east,
towards the Jerusalem-Hebron road.
"""


def draw(h):
    s = h.site(26.5, 31.7170058, 35.2010072)
    outline = s.ring([(0, 0), (16.3, 0), (16.3, 5.7), (17.4, 5.7), (17.4, 10.3), (16.4, 10.3), (16.4, 14.3), (0, 14.3)])
    P = h.part
    parts = [
        P(s.box(0, 16.3, 0, 7.5), 0, 10.5),                # the taller back block, two full storeys and parapet
        P(s.box(0, 16.4, 7.5, 14.3), 0, 7.5),              # the lower front towards the road
        P(s.box(16.3, 17.4, 5.7, 10.3), 0, 7.5),           # the shallow projection on the north side
        P(s.box(2.5, 8.5, 8.5, 13.0), 7.5, 9.5, 2.0, 'gabled'),   # the small gabled roof room
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 296.5,
        'g': [
            '...........',
            '......####.',
            '.#....#..#.',
            '###...#..#.',
            '#####.#..#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
