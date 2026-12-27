"""Museo Provincial de Bellas Artes Timoteo Navarro, 9 de Julio 44, San Miguel de Tucuman: the former Banco de Tucuman, with a
gabled middle bay and, behind it, an eight-sided dome. Albert Pelsmaeckers, 1908 (Wikipedia).

OpenStreetMap has no outline for it, only a point inside it. Measured: the plan, 17.5 m wide and 35 m deep, on an aerial
photograph (Esri World Imagery, about 0.27 m to the pixel): the front block, the dome, the lightwell on the south side, the
raised hall with its roof light and the lower aisles round it. The aerial may lie a few metres off the street map here. Read
from photographs of the front on Flickr, scaled by its width: the cornice at 10.4 m, the parapet with its scrolls at 11.8 m,
the gable at 13.8 m. Estimated: the dome, its drum just visible over the parapet in one photograph and its shadow on the
aerial, about 18 m; the hall, 13 m, from a view of the inside and its shadow.

`along` runs east, away from 9 de Julio, `out` runs south along the street.
"""


def draw(h):
    s = h.site(98, -26.8315, -65.2047)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The front block: ground floor, upper floor, cornice, parapet with its scrolls.
    box(-20, -13, 9.2, 26.6, 5.2)
    box(-20.2, -13, 9.0, 26.8, 5.6, 5.2)
    box(-19.8, -13, 9.4, 26.4, 9.9, 5.6)
    box(-20.7, -13, 8.8, 27.0, 10.5, 9.9)
    box(-20, -19.4, 9.2, 26.6, 11.1, 10.5)
    for o in (9.2, 11.5, 13.2, 21.8, 23.5, 25.8):
        box(-20.3, -19.3, o, o + 0.8, 11.8, 10.5)
    # The middle bay with its arch and gable, the entrance porch and balcony.
    box(-21.0, -19.5, 14.0, 15.6, 10.6)
    box(-21.0, -19.5, 20.2, 21.8, 10.6)
    box(-21.0, -19.5, 15.6, 20.2, 10.6, 9.2)
    p.append([[s.box(-21.5, -17.5, 13.6, 22.2)], 10.6, 13.8, 2.6, 'gabled', 8, 0])
    for o in (15.2, 19.8):
        box(-22.2, -21.0, o, o + 0.8, 4.9)
    box(-22.4, -20.0, 14.8, 21.0, 5.6, 4.9)
    box(-22.4, -22.1, 15.3, 20.5, 6.5, 5.6)
    # The low wall in front, and the entrance steps.
    box(-22.0, -21.7, 9.2, 14.8, 1.6)
    box(-22.0, -21.7, 21.0, 26.6, 1.6)
    box(-22.0, -20.0, 16.2, 19.6, 0.9)
    # The dome behind the middle bay, and the rest of the front block round the lightwell.
    p.append(h.part(s.circle(-13.8, 17.9, 4.8, 8), 10.5, 12.8))
    p.append(h.part(s.circle(-13.8, 17.9, 5.1, 8), 12.8, 13.2))
    p.append(h.part(s.circle(-13.8, 17.9, 4.7, 8), 13.2, 17.0, 3.8, 'dome'))
    p.append(h.part(s.circle(-13.8, 17.9, 0.9, 8), 16.6, 18.2, 0.8, 'dome'))
    p.append(h.part(s.circle(-13.8, 17.9, 0.12, 6), 18.2, 20.2))
    box(-13, -6.5, 10.5, 23, 10.5)
    # The link, the aisles, the raised hall and its roof light.
    box(-6.5, -1.5, 12.5, 27, 8.5)
    box(-1.5, 14.5, 8.5, 27.5, 8.5)
    box(-1.5, 10.5, 12.0, 23.7, 12.6, 8.5)
    p.append([[s.box(0.6, 8.0, 14.6, 21.0)], 12.6, 13.8, 1.2, 'hipped', 8, 0])
    box(4.0, 12.0, 5.0, 8.5, 5.0)
    ground = s.ring([(-22.2, 9.2), (-13, 9.2), (-13, 10.5), (-6.5, 10.5), (-6.5, 12.5), (-1.5, 12.5), (-1.5, 8.5), (4, 8.5), (4, 5), (12, 5),
                     (12, 8.5), (14.5, 8.5), (14.5, 27.5), (-1.5, 27.5), (-1.5, 27), (-6.5, 27), (-6.5, 23), (-13, 23), (-13, 26.6), (-22.2, 26.6)])
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '#.#######.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    # Seen from 9 de Julio, from the west.
    return {'o': [ground], 'p': p, 'v': 75, 'g': mark}
