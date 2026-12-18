"""Museu Paulista (Museu do Ipiranga), Sao Paulo (Tommaso Gaudenzio Bezzi, 1885 to 1890; restored and extended
2019 to 2022, when a lookout was opened on top of the central block).

OpenStreetMap outlines the palace well (way 166784137, Museu Paulista) but stands its wings at 13 m and its centre at
about 21 m with no tower. Published: the building is 123 m long and 16 m deep in its wings (Portuguese Wikipedia); the
mapped outline gives 122.5 m and 15.4 m and is kept here, squared to its own axis. The heights are estimates scaled
from a frontal photograph across the fountains of the Parque da Independencia (Wikimedia Commons, 2022), with the
wings' width as the yardstick: wings to the top of their balustrade 17.3 m, the pavilions flanking the portico
20.6 m, the portico's entablature 21.8 m and its pediment 26 m, the attic block behind it (the 2022 lookout, people
stand on its roof in a photograph from the garden) 28.4 m, the end pavilions 22.7 m. The museum's own model of the
building (Commons, 2022) gives the arrangement: the pedimented portico with the square attic rising behind it, small
domes on the flanking pavilions, two-storey wings, taller end pavilions. The back of the central block was not seen
and is drawn at the entablature height.

`along` runs east, with the main facade (bearing 85); `out` runs south, away from the garden: the colonnaded facade
faces north, towards the garden and the Monumento a Independencia, at out = -19.
"""


def draw(h):
    s = h.site(85, -23.58558, -46.60972)
    part = h.part
    p = []
    # The two wings, two storeys behind a balustrade.
    p.append(part(s.box(-44.0, -20.7, -7.5, 7.9), 0, 17.3))
    p.append(part(s.box(21.5, 44.8, -7.6, 7.9), 0, 17.3))
    # The end pavilions, a storey taller.
    p.append(part(s.box(-60.8, -44.0, -8.4, 8.9), 0, 22.7))
    p.append(part(s.box(44.8, 61.7, -8.6, 8.8), 0, 22.7))
    # The pavilions flanking the portico, each with a small dome.
    p.append(part(s.box(-20.7, -12.3, -9.1, 9.4), 0, 20.6))
    p.append(part(s.box(13.2, 21.5, -9.1, 9.5), 0, 20.6))
    p.append(part(s.circle(-16.5, 0, 2.4, 16), 20.6, 22.6, 2.0, 'dome'))
    p.append(part(s.circle(17.3, 0, 2.4, 16), 20.6, 22.6, 2.0, 'dome'))
    # The central block, to the portico's entablature, and the portico standing forward of it.
    p.append(part(s.box(-12.3, 13.2, -17.5, 17.9), 0, 21.8))
    p.append(part(s.box(-11.9, 12.7, -19.0, -17.5), 0, 21.8))
    # The pediment, its ridge running back from the facade.
    p.append([[s.box(-11.9, 12.7, -19.0, -9.0)], 21.8, 26.0, 4.2, 'gabled', None, 1])
    # The square attic behind the pediment, the lookout on its roof.
    p.append(part(s.box(-10.5, 11.5, -10.0, 5.0), 21.8, 28.4))
    outline = s.ring([(-60.8, -8.4), (-44.0, -8.4), (-44.0, -7.5), (-20.7, -7.5), (-20.7, -9.1), (-12.3, -9.1),
                      (-12.3, -17.5), (-11.9, -17.5), (-11.9, -19.0), (12.7, -19.0), (12.7, -17.5), (13.2, -17.5),
                      (13.2, -9.1), (21.5, -9.1), (21.5, -7.6), (44.8, -7.6), (44.8, -8.6), (61.7, -8.6),
                      (61.7, 8.8), (44.8, 8.8), (44.8, 7.9), (21.5, 7.9), (21.5, 9.5), (13.2, 9.5), (13.2, 17.9),
                      (-12.3, 17.9), (-12.3, 9.4), (-20.7, 9.4), (-20.7, 7.9), (-44.0, 7.9), (-44.0, 8.9),
                      (-60.8, 8.9)])
    # Its mark: the long front, the end pavilions, the pediment with the attic behind it.
    mark = ['...#####...',
            '..#######..',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the garden, looking south at the colonnaded front.
    return {'o': [outline], 'p': p, 'v': 175, 'g': mark}
