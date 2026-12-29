"""MADMi, Museo de Arte y Diseno de Miramar, 607 Calle Cuevillas, San Juan: the Pink House (1913, the museum's own site)
and its annex, which SCF Arquitectos' page describes as a glass pavilion, a concrete module and a glass connector.

Measured: the house, 16.7 x 13.9 m with a bay of 8.2 m toward the street, from OpenStreetMap; the annex's length and width
from Esri World Imagery, since OpenStreetMap joins it to the tower next door. Seen in photographs (SCF Arquitectos, El
Nuevo Dia, 90grados): the north side, the street front and the annex's far end. The house has two storeys on a base, a
gabled roof with its ridge along the street and a gable over the street bay with a terrace before it; the annex stands on
a low podium with a stair up to the glass connector. OpenStreetMap gives 12.8 m, taken here as the ridge; the other
heights are scaled from the photographs. The south side was not seen.
`along` runs north with the street front from its south corner, `out` runs away from the street; the front is out = 0.
"""


def draw(h):
    k = h.site(0).k
    s = h.site(24, h.pin[0] - 8.1 / 111320, h.pin[1] - 3.7 / k)
    part = h.part
    p = []
    # The Pink House: base, walls, cornice, roof.
    p.append(part(s.box(-0.15, 16.85, -0.15, 14.05), 0, 1.3))
    p.append(part(s.box(0, 16.7, 0, 13.9), 1.3, 8.8))
    p.append(part(s.box(-0.1, 16.8, -0.1, 14.0), 4.9, 5.15))
    p.append(part(s.box(-0.4, 17.1, -0.4, 14.3), 8.8, 9.2))
    p.append([[s.box(-0.4, 17.1, -0.4, 14.3)], 9.2, 12.8, 3.6, 'gabled', 114, 0])
    # The street bay, its gable, and the terrace.
    p.append(part(s.box(4.8, 13.2, -2.3, 0), 0, 1.3))
    p.append(part(s.box(4.9, 13.1, -2.2, 0), 1.3, 8.8))
    p.append(part(s.box(4.8, 13.2, -2.35, 0), 4.9, 5.2))
    p.append(part(s.box(4.5, 13.5, -2.6, 0), 8.8, 9.2))
    p.append([[s.box(4.5, 13.5, -2.6, 7.0)], 9.2, 12.5, 3.3, 'gabled', 24, 0])
    p.append(part(s.box(5.2, 12.8, -5.0, -2.2), 0, 1.2))
    for a in (5.15, 7.55, 10.45, 12.85):
        p.append(part(s.box(a - .22, a + .22, -2.4, -2.2), 1.3, 8.8))
    # The annex: podium, glass connector, concrete module, glass pavilion; the stair up to the door.
    p.append(part(s.box(2.0, 15.6, 13.9, 45.5), 0, 1.5))
    p.append(part(s.box(3.0, 12.4, 13.9, 18.6), 1.5, 7.0))
    p.append(part(s.box(12.4, 14.4, 14.4, 20.0), 4.3, 4.45))
    p.append(part(s.box(2.0, 14.0, 18.6, 29.3), 1.5, 8.4))
    p.append(part(s.box(2.0, 13.7, 29.3, 45.0), 1.5, 7.0))
    p.append(part(s.box(1.8, 13.9, 29.3, 45.2), 7.0, 7.2))
    for i in range(4):
        p.append(part(s.box(15.6 + i * .7, 16.3 + i * .7, 14.6, 18.6), 0, round(1.2 - i * .3, 2)))
    o = s.ring([(0, 0), (4.9, 0), (4.9, -5), (13.1, -5), (13.1, 0), (16.7, 0), (16.7, 13.9), (15.6, 13.9), (15.6, 45.5),
                (2.0, 45.5), (2.0, 13.9), (0, 13.9)])
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [o], 'p': p, 'v': 155, 'g': mark}
