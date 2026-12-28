"""Zveju rumai (Fishermen's Palace), Taikos pr. 70, Klaipeda (J. Baltrenas, 1982: a list of the town's Soviet-time
buildings by Architekturos fondas).

A long red-brick block with three storeys of windows and flat brick panels standing forward on the square. The hall
rises behind in two steps to the stage tower, whose side walls run on past its back like a U. A lower wing reaches back
from the south end.

Sources: OpenStreetMap (way 98885081, the state's survey outline, kept as it is; Esri's aerial agrees within 2 m); a
drone picture from the south (atviraklaipeda.lt), three views from the square (atviraklaipeda.lt 2026, structum.lt,
kaveikti.lt), the city's concept drawing for the U-shaped tower (structum.lt, 2022).
Heights: Lithuania's laser scans are not open without an account, so they were solved from the drone picture and two
views from the square together, on the plan's corners, above the square in front: front block 11 (10.7 to 11.4 by
corner), low wing 7, hall 12.5 and 14.1, stage tower 24.6; error about 0.7 m. The ground behind lies about 2 m lower,
which a flat map cannot show. The tower's place and length (32 to 58.5 m north of the pin's line) came from the same fit.
Estimated: the low annex on the yard side, 5.5 (from its shadow), the box on the tower's roof, 26.3.

`along` runs east-north-east (bearing 59.1) from the record's pin, towards the square; `out` runs south-south-east.
"""


def draw(h):
    s = h.site(59.1, 55.682222, 21.161389)
    P = lambda pts, b, t: h.part(s.ring(pts), b, t)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    o = [(-31.5, 14.9), (-31.5, 32.0), (33.6, 32.0), (33.6, 25.5), (36.6, 25.5), (36.6, 14.1), (33.4, 14.1), (33.4, -3.7),
         (37.4, -3.7), (37.4, -15.4), (33.7, -15.4), (33.7, -21.8), (36.3, -21.8), (36.4, -64.4), (2.5, -64.5), (2.5, -42.4),
         (-5.5, -42.4), (-5.5, -16.8), (2.1, -16.8), (2.1, 14.9)]
    front = [(2.1, 32)] + o[2:16] + [(2.1, -42.4)]
    p = [P(front, 0, 11),
         B(-31.5, 2.1, 14.9, 32, 0, 7),
         B(-5.5, 2.1, -42.4, -16.8, 0, 5.5),
         # the hall: a lower front roof between higher side walls, then the higher roof
         B(4.9, 27.4, -2.5, 17, 11, 12.5),
         B(4.9, 5.4, -2.5, 17, 11, 14.1),
         B(26.9, 27.4, -2.5, 17, 11, 14.1),
         B(4.9, 27.4, -32.1, -2.5, 11, 14.1),
         # stage tower with its two side walls running on
         B(5.5, 27.9, -49, -32.1, 11, 24.6),
         B(5.5, 9, -58.5, -49, 11, 24.6),
         B(24.4, 27.9, -58.5, -49, 11, 24.6),
         B(11.5, 17.5, -46.5, -35, 24.6, 26.3)]
    return {'o': [s.ring(o)], 'p': p, 'v': 268, 'g': [
        '......####.',
        '......####.',
        '......####.',
        '.....#####.',
        '###########',
        '##.#.##.#.#',
        '##.#.##.#.#',
        '##.#.##.#.#',
        '###########']}
