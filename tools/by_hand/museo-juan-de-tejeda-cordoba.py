"""Museo de Arte Religioso Juan de Tejeda, Independencia 122, Cordoba: the old part of the Carmelite monastery of San Jose,
low tiled ranges round a planted court behind a blank street wall with a baroque portal dated 1770 on its lintel.

Only the ranges round the museum's court are drawn; the church of Santa Teresa beside it (Independencia 148), the nuns' part
of the monastery and the shops on the corner are left out. The museum's own site says the collection hangs round the court.
Measured: OpenStreetMap's outline of the street range, 30 by 11 m; the ranges on the other sides on an aerial photograph
(Esri World Imagery), dark but clear enough to show tiled roofs and the court. Read from photographs on Flickr: the street
wall, about 5.5 m, in views of the church, and the portal, 7.2 m to the top of its shell, scaled by its door. Estimated:
where along the wall the portal stands, the ridges of the roofs (about 7 m), and how far the museum's rooms run into the
west range.

`along` runs north-north-east up Independencia, `out` runs east-south-east to the street.
"""


def draw(h):
    s = h.site(20.3, -31.4173, -64.1849)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def roof(a0, a1, o0, o1, top, rise, fall, shape='gabled'):
        p.append([[s.box(a0, a1, o0, o1)], 0, top, rise, shape, fall, 0])

    # The street range: the wall, its cornice, the tiled roof behind it.
    box(-14.7, 15.3, 23.4, 24.2, 5.5)
    box(-14.7, 15.3, 23.3, 24.45, 5.2, 4.9)
    roof(-14.7, 15.3, 16.6, 23.4, 7.0, 2.2, 110.3)
    roof(-14.7, 13.0, 14.0, 16.6, 4.6, 1.0, 290.3, 'skillion')
    # The range across the court, in two slopes, and the flat-roofed one on the north side.
    roof(-13.0, 15.3, -9.3, 0.3, 7.2, 2.4, 110.3)
    box(13.0, 18.0, 0.3, 16.6, 5.0)
    # The gallery against the church.
    roof(-14.7, -11.5, 0.3, 14.0, 4.6, 1.0, 20.3, 'skillion')
    # The portal: twin columns each side, the broken arch, the shell.
    for a in (-1.9, 1.3):
        box(a, a + 0.6, 24.2, 24.8, 3.9)
    box(-2.2, 2.2, 24.2, 24.9, 4.8, 3.9)
    box(-1.7, 1.7, 24.1, 24.7, 5.5, 4.8)
    box(-1.5, 1.5, 24.0, 24.5, 6.4, 5.5)
    box(-0.7, 0.7, 24.0, 24.4, 7.2, 6.4)
    outer = s.ring([(-14.7, -9.3), (15.3, -9.3), (15.3, 0.3), (18.0, 0.3), (18.0, 16.6), (15.3, 16.6), (15.3, 24.2), (-14.7, 24.2)])
    mark = ['....#.#....',
            '...#####...',
            '....###....',
            '..#######..',
            '###########',
            '...#...#...',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    # Seen from Independencia, from the south-east.
    return {'o': [outer, s.box(-11.5, 13.0, 0.3, 14.0)], 'p': p, 'v': 310, 'g': mark}
