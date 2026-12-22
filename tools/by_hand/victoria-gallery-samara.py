"""Victoria Gallery, Nekrasovskaya ulitsa 2, Samara, on the corner of ulitsa Maksima Gorkogo above the Volga
embankment. A three-storey commercial building, rebuilt for the gallery from 2023 by the Samara studios RBTY and
link.bureau and reopened on 6 March 2026; since then the gallery uses the whole building (1,200 square metres, Snob),
so the record stands for all of it.

Sources: OpenStreetMap way 163313695 (3 levels, house 2), which holds the gallery's node; the architects' rendering of
the corner published by Snob and the gallery; the gallery's own photographs of the finished building (the entrance
under the VICTORIA canopy, the corner of dark ribbed cladding, and the roof terrace looking over the Volga, with a
taller roof pavilion and its overhanging box). The rebuilt building is a dark ribbed block on a street that climbs
from the river: full height on the corner to Gorkogo, the north part of the river front set back over the entrance
with terraces, a glazed pavilion on the roof at the north corner, and at the uphill end a plainer, lower
volume.

Plan from the mapped outline, which matches the photographs (a 45 by 20 m block with the river front's north part set
back 2.5 m). Published: three storeys and 1,200 square metres. Estimated from the rendering and photographs: the main
parapet 14.5 m above the low (river) end of the pavement, the uphill end 13 m, the set-back part over the entrance
13 m, the roof pavilion to 18.5 m with its overhanging box. The ground rises along Nekrasovskaya towards the south-east;
heights are taken from the low end. Igor Samolet's object "Solnyshko" on the roof terrace is an installation, left out.

`along` runs south-east down Nekrasovskaya ulitsa (bearing 113.5), from the river front (along = 0) to the uphill end
(along = 45); `out` runs south-west, so the Nekrasovskaya front is at out = 0 and the back at out = -20. The origin
is the west corner, on Gorkogo and Nekrasovskaya. The pin stands on the building.
"""

MAIN = 14.5      # parapet of the corner block, three storeys
UPHILL = 13.0    # the plainer volume at the uphill end
SETBACK = 13.0   # the set-back part over the entrance, with terraces


def draw(h):
    s = h.site(113.5, 53.1915476, 50.0859858)
    part = h.part
    outline = s.ring([(0.0, 0.0), (0.0, -8.78), (2.53, -8.77), (2.53, -20.07), (45.05, -20.06), (45.04, 0.01)])
    p = []
    # The corner block, full height, along the river front's southern half and down Nekrasovskaya.
    p.append(part(s.ring([(0.0, 0.0), (0.0, -8.78), (2.53, -8.77), (9.0, -8.77), (9.0, -20.07), (33.0, -20.07),
                          (33.0, 0.0)]), 0, MAIN))
    # The set-back part of the river front over the entrance: the ground floor, then the floors above set back over the entrance.
    p.append(part(s.box(2.53, 9.0, -8.77, -20.07), 0, 5.0))
    p.append(part(s.box(4.5, 9.0, -8.77, -20.07), 5.0, SETBACK))
    # The uphill end, plainer and a little lower.
    p.append(part(s.box(33.0, 45.05, 0.0, -20.07), 0, UPHILL))
    # The roof pavilion at the north corner, and the box that overhangs it towards the river.
    p.append(part(s.box(7.0, 17.0, -11.0, -20.07), MAIN, 17.3))
    p.append(part(s.box(5.0, 17.0, -10.0, -20.07), 17.3, 18.5))
    # The parapet of the roof terrace on the main roof.
    p.append(part(s.ring([(0.0, 0.0), (0.0, -8.78), (0.4, -8.78), (0.4, -0.4), (33.0, -0.4), (33.0, 0.0)]), MAIN, MAIN + 1.1))
    g = [
        '...........',
        '...####....',
        '...####....',
        '.##########',
        '.#.#####.##',
        '.##########',
        '.##.###.###',
        '###########',
        '#..##...#..',
        '#..##...#..',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 70, 'g': g}
