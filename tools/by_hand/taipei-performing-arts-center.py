"""Taipei Performing Arts Center, No. 1 Jiantan Road, Shilin (OMA: Rem Koolhaas and David Gianotten; 2012 to 2022).

A glass cube with three theatres plugged into it: the Grand Theater (1,500 seats) on the south face, the Blue Box on the
north face, the near-spherical Globe Playhouse (800 seats) on the east face over the plaza, and back-of-house towers on
the west face. Sources: the building's Wikipedia article; ASCE Civil Engineering (Jan 2023): cube 12 storeys and 55 m,
Grand and Blue Box projecting up to 37 m, the Globe projecting 26 m between levels 5 and 12, theatres on columns 10-22 m
up; the Skyscraper Center: 63.9 m overall (taken here as the western towers, which photographs show rising above the
cube's roof). Photographs seen: Wikimedia Commons "Taipei Performing Arts Center 20221215.jpg" and "...Bailing High
School and Jiantan Station aerial photograph 20201013.jpg", both from Mount Jiantan to the east-southeast.
Plan positions are OpenStreetMap's (its parts were right in place but wrong in height: cube 35.2 m, theatres 19.2 m).
Published: 55 m cube, 63.9 m overall, the projections. Estimated from the photographs: the theatres' undersides and
tops (Grand 12-36 m, Blue Box 16-37 m), the sphere (about 37 m across, 16-53 m, its middle 5 m outside the cube's face).
`along` runs up the cube's east face, toward the north (bearing 350.6); `out` runs east, out of that face toward the
Globe and the MRT station. The cube spans along -24.9..35, out -27.7..28.
"""
import math


def draw(h):
    s = h.site(350.6)
    part = h.part
    p = []
    # The glass cube, 55 m.
    p.append(part(s.box(-24.9, 35.0, -27.7, 28.0), 0, 55.0))
    # The back-of-house towers on the west face, two rising above the roof (63.9 m) with a lower block between them.
    p.append(part(s.box(17.0, 35.0, -46.7, -27.7), 0, 63.9))
    p.append(part(s.box(-24.6, -2.1, -46.7, -27.7), 0, 63.9))
    p.append(part(s.box(-2.1, 17.0, -46.7, -27.7), 0, 55.0))
    # The Grand Theater, a raised box on the south face, on a tapered pier.
    p.append(part(s.box(-60.5, -24.9, -28.1, 15.5), 12.0, 36.0))
    p.append(part(s.box(-52.0, -44.0, -6.0, 2.0), 0, 12.0))
    # The Blue Box on the north face, smaller and raised higher.
    p.append(part(s.box(35.0, 62.9, -25.7, 7.2), 16.0, 37.0))
    p.append(part(s.box(52.0, 58.0, -14.0, -6.0), 0, 16.0))
    # The Globe Playhouse: a sphere docked on the east face, lower half in stacked discs, upper half a dome.
    ca, co, cz, r = 4.85, 33.0, 34.5, 18.5
    n = 6
    for i in range(n):
        z0, z1 = cz - r + r * i / n, cz - r + r * (i + 1) / n
        zm = (z0 + z1) / 2
        p.append(part(s.circle(ca, co, r * math.sqrt(max(0.0, 1 - ((cz - zm) / r) ** 2)), 32), z0, z1))
    p.append(part(s.circle(ca, co, r, 32), cz, cz + r, r, 'dome'))
    # Its two slanted legs down to the plaza, drawn as two thin posts.
    p.append(part(s.circle(ca - 6, co + 10, 1.4, 12), 0, 18.0))
    p.append(part(s.circle(ca + 6, co + 10, 1.4, 12), 0, 18.0))
    # The ground it covers, as OpenStreetMap outlines it (the sphere's full circle included).
    outline = [(35.0, -46.5), (34.9, -25.7), (62.9, -25.6), (62.8, 7.2), (34.7, 7.1), (34.6, 28.0), (27.1, 27.9), (26.7, 32.5),
               (25.2, 36.9), (22.9, 40.9), (19.7, 44.3), (16.0, 47.1), (11.8, 49.0), (7.2, 49.9), (2.6, 50.0), (-2.0, 48.9),
               (-6.2, 47.1), (-10.0, 44.3), (-13.1, 40.9), (-15.5, 36.9), (-16.9, 32.5), (-17.4, 27.8), (-24.9, 27.8),
               (-24.8, 15.5), (-60.5, 15.3), (-60.3, -28.1), (-24.6, -28.0), (-24.5, -46.8)]
    o = s.ring(outline)
    # Its mark: the cube with the Grand Theater's box on the left and the Globe on the right, on its leg.
    mark = ['..##.......',
            '..######...',
            '..#####....',
            '..####.##..',
            '#####.####.',
            '#####.####.',
            '#####.####.',
            '..###..##..',
            '..####..#..',
            '..#####.#..',
            '..#####.#..']
    # From Mount Jiantan's side, as in the photographs: looking west-northwest at the Globe, the Grand Theater to the left.
    return {'o': [o], 'p': p, 'v': 290, 'g': mark}
