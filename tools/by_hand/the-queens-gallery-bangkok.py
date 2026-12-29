"""The Queen's Gallery, 101 Ratchadamnoen Klang Road, Bangkok: a former Bangkok Bank branch by Phan Fa bridge, a gallery since 2003.

From photographs of both street sides (thaiholidayguide.com, gpsmycity.com, thaiwaysmagazine.com and visitthailandtoday.com;
see sources) and Esri World Imagery from above. Footprint: OpenStreetMap way 205637198. The building is a square block
with a fluted round tower at each corner; between the towers four deep balconies with bevelled ends are stacked over a glazed
ground floor, under a broad band that carries the name. OpenStreetMap says 8 levels; the photographs show the ground floor, four balcony
floors and the band. No height is published: about 24 m to the roof edge and 27 m to the tower tops, scaled from the front
photograph against the mapped width. The two sides away from the streets are drawn plain (seen only from above).
Along runs bearing 61, from Phra Sumen Road to the canal; out runs bearing 151, to Ratchadamnoen Klang.
"""
import math


def draw(h):
    la, lo = 13.756740422, 100.505047309
    s = h.site(61, la - 17.1 / 111320, lo - 10.1 / (111320 * math.cos(math.radians(la))))
    P = h.part
    A, O = 28.7, 26.4
    p = [P(s.box(2.4, A, 0, O - 2.4), 0, 23.0)]
    # the band under the roof edge, on the two street sides, and a plain parapet behind
    p += [P(s.box(.3, 2.8, 1, O - 1), 20.9, 24.0), P(s.box(1, A - 1, O - 2.8, O - .3), 20.9, 24.0)]
    p += [P(s.box(2.4, A, 0, .5), 23.0, 24.0), P(s.box(A - .5, A, 0, O - 2.4), 23.0, 24.0)]
    # four balconies a side, bevelled at the ends
    for z in (4.7, 8.7, 12.7, 16.7):
        p.append(P(s.ring([(2.4, 2.6), (.2, 5.2), (.2, O - 5.2), (2.4, O - 2.6)]), z, z + 3.0))
        p.append(P(s.ring([(2.6, O - 2.4), (5.2, O - .2), (A - 5.2, O - .2), (A - 2.6, O - 2.4)]), z, z + 3.0))
    # corner towers
    for a in (.9, A - .9):
        for o in (.9, O - .9):
            p.append(P(s.circle(a, o, 2.1, 20), 0, 27.0))
    # plant floor along the canal side of the roof
    p.append(P(s.box(A - 6.5, A - .5, 3.2, O - 5), 23.0, 26.0))
    return {'o': [s.box(-.2, A + .2, -.2, O + .2)], 'p': p, 'v': 26, 'g': [
        '##.......##',
        '###########',
        '##.......##',
        '###########',
        '##.#####.##',
        '##.......##',
        '##.#####.##',
        '##.......##',
        '##.#####.##',
        '##.......##',
        '##.#.#.#.##']}
