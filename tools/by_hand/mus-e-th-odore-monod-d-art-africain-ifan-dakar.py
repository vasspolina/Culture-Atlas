"""Musee Theodore Monod d'Art Africain (IFAN), Place Soweto, Dakar (built 1931 for the government of French West
Africa, neo-Sudanese style; museum of the IFAN since the 1930s, renovated 1995 and 2010).

The museum's grounds hold two long blocks of the same size. The museum is the eastern one: the photographs of the
"Musee de Dakar" entrance (Wikimedia Commons, Category:Building of the Musee Theodore Monod d'Art africain: the view
through the gates from Place Soweto, the front views "IFAN - Facade" and "Dakar - IFAN, exterieur") show a two-storey
front with zigzag openwork parapets and a stepped central bay over the door, crowned by a small octagonal open lantern
with a cap. Esri satellite imagery shows that block (OpenStreetMap way 340121042) with the lantern's round cap on the
middle of its north-west side and two low hipped tiled roofs, hidden behind the parapets, on the wings either side of
a flat middle. The western block (way 340121043, flat grey roof) is the second building and is not drawn.

The mapped outline is right: a rectangle 43 by 13.8 m, kept here. No dimensions are published; heights are estimated
from the photographs against the door and a person on the steps: wings to the parapet about 10.5 m, the central bay
12.5 m with a stepped top to 13.3 m, the lantern to about 17 m. The central bay's projection (2 m) and the front
stair are estimated. `along` runs north-east along the main front from its west corner; `out` runs south-east, into
the building (the front is out = 0, the back out = 13.8).
"""


def draw(h):
    s = h.site(42.2, 14.6634338, -17.4383487)
    part = h.part
    D = 13.8
    p = []
    # The two wings, to the top of the parapet, and their low hipped tiled roofs behind it.
    for a0, a1 in ((0, 16.5), (26.5, 43)):
        p.append(part(s.box(a0, a1, 0, D), 0, 10.5))
        p.append(part(s.box(a0 + 1.2, a1 - 1.2, 1.2, D - 1.2), 9.0, 11.2, 2.2, 'hipped'))
    # The flat middle through the depth of the block.
    p.append(part(s.box(16.5, 26.5, 0, D), 0, 11.0))
    # The central bay over the door, standing forward of the wings, and its stepped top.
    p.append(part(s.box(17, 26, -2, 2.5), 0, 12.5))
    p.append(part(s.box(18.5, 24.5, -2, 1.5), 12.5, 13.3))
    # The front stair up to the door.
    p.append(part(s.box(16.5, 26.5, -5, -2), 0, 0.9))
    # The lantern: a square base, the octagonal open drum, its cap and finial.
    p.append(part(s.box(19.3, 23.7, -2.2, 2.2), 13.3, 14.0))
    p.append(part(s.circle(21.5, 0, 2.0, 8), 14.0, 16.0))
    p.append(part(s.circle(21.5, 0, 2.2, 8), 16.0, 16.4))
    p.append(part(s.circle(21.5, 0, 1.7, 16), 16.4, 17.2, 0.8, 'dome'))
    o = [s.box(0, 43, 0, D)]
    # Its mark: the front, with the stepped central bay and the lantern on it.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '...#####...',
            '##.#####.##',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The front faces north-west, to the gates on Place Soweto; the camera looks south-east.
    return {'o': o, 'p': p, 'v': 132, 'g': mark}
