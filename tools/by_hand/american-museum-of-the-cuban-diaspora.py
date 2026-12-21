"""American Museum of the Cuban Diaspora (The Cuban), 1200 Coral Way, Miami (an older two-storey neoclassical building,
bought and rebuilt with a 2004 Miami-Dade County bond; opened 2016). Architect and year built: not found.

OpenStreetMap maps the building (way 435738306, from the City of Miami building import) as one block 15 m high. Its
outline is kept as the ground the building covers. The massing comes from one photograph of the north-west front, on
SW 3rd Avenue where it meets Coral Way (Wikimedia Commons, American_Museum_of_the_Cuban_Diaspora.jpg), and from Esri
satellite imagery: a pale two-storey block, its front pressed back between two pairs of square piers and round
columns, a rounded drum where the front turns towards Coral Way, a lower wing at the north corner, a stair tower at the
back right, and a lower flat roof over the east part of the footprint. No dimensions are published (the museum gives
15,000 sq ft). Every height is estimated from the photograph, scaled from its doors (about 2.6 m high): cornice
9.5 m, balustrade top 10.8 m, lower wing 9 m, tower about 14.5 m (OpenStreetMap's 15 m). The plan figures come from
the mapped outline and the imagery.

`along` runs north-east along the front on SW 3rd Avenue, from the west corner of the mapped outline; `out` runs
south-east, into the building.
"""
import math


def draw(h):
    s = h.site(53, 25.7508731, -80.2144569)          # the outline's west corner
    part = h.part
    o = [[-80.2140155, 25.7509501], [-80.2140182, 25.7508922], [-80.2139057, 25.7508932], [-80.2139032, 25.7508042],
         [-80.2139986, 25.7508058], [-80.2139995, 25.7508516], [-80.2140199, 25.7508533], [-80.2140218, 25.7508007],
         [-80.2142563, 25.7506361], [-80.2144569, 25.7508731], [-80.214346, 25.7509495], [-80.2143301, 25.7509493],
         [-80.2143072, 25.7509417], [-80.2142848, 25.7509234], [-80.214269, 25.7509348], [-80.2142488, 25.7509494],
         [-80.2140155, 25.7509501]]
    # The lower parts: the wing at the north corner, on Coral Way, and the flat roof over the east of the footprint
    # (mapped corners 14 to 7, closed along the main block's north-east side).
    low = [s.of(q) for q in o[14:16] + o[0:8]]
    p = [part(s.ring([(17.5, 5.9)] + low + [(20, 32.8), (20, 9), (17.5, 9)]), 0, 9.0)]
    # The main block: the portico recess at the south-west end, then the drum (mapped corners 10 to 13) curving round
    # towards Coral Way.
    arc = [(10.5 + 7 * math.cos(math.radians(t)), 7 + 7 * math.sin(math.radians(t))) for t in range(-90, 1, 10)]
    p.append(part(s.ring([(0, 3), (10.5, 3)] + arc + [(17.5, 9), (20, 9), (20, 33), (0.2, 33.2)]), 0, 10.8))
    # The portico: two square piers, two round columns and the entablature over them.
    p.append(part(s.box(0, 1.4, 0, 3), 0, 8.6))
    p.append(part(s.box(9.1, 10.5, 0, 3), 0, 8.6))
    for a in (3.6, 6.9):
        p.append(part(s.circle(a, 1.2, 0.5, 16), 0, 8.6))
    p.append(part(s.box(0, 10.5, 0, 3), 8.6, 10.8))
    # The balustrades on the portico's attic and along the north wing's parapet.
    p.append(part(s.box(0, 10.5, 0, 1), 10.8, 11.6))
    p.append(part(s.box(17.5, 21.8, 5.9, 6.9), 9.0, 9.7))
    # The stair tower at the back of the south-west side.
    p.append(part(s.box(0.6, 6.6, 24, 30), 0, 14.5))
    mark = [
        '........##.',
        '........##.',
        '..#########',
        '.##########',
        '##...##.#.#',
        '##..###.#.#',
        '##..###.#.#',
        '##..###.#.#',
        '##..#######',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 143, 'g': mark}
