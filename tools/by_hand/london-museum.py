"""London Museum, West Smithfield: the former Smithfield General Market (Horace Jones, 1879-83; corner towers rebuilt
in stone after war damage, central concrete dome 1950s), converted by Stanton Williams and Asif Khan; opened 28 November
2026. The record's pin is on the museum's old home at London Wall, about 540 m east; the model stands on the General
Market, where the museum now is. The Poultry Market next door (phase two, due 2028) is still being converted and is
left out, as are the Fish Market and Red House to the south.

Sources: OpenStreetMap (the General Market outline, way 568378548, and its parts: the market hall's four long roofs
either side of the dome, the transverse roofs beside it, the dome, about 17 m across); Esri satellite imagery (the
roof pattern, the dome, the curved range at the south-west corner); Wikimedia Commons photographs of the corner of
Farringdon Road and Charterhouse Street (2015, 2023, four from 2025: the stone corner tower over two-storey brick
ranges with slate mansards and a shop canopy, and a second scaffolded block at the south-west end); London Museum
pages (which galleries are in which building). No heights are published: the ranges' cornice (9.5 m) and mansard
ridge (12.5 m), the towers (17.5 m and 16 m), the hall roofs and the dome (15.5 m) are scaled from the photographs
against a 5.5 m ground storey, and are estimates. The West Poultry Avenue canopy, the museum's entrance, is drawn as a
low gabled roof.

`along` runs up Charterhouse Street, from the corner tower at Farringdon Road towards West Poultry Avenue (bearing
63); `out` runs square to it, south-east towards West Smithfield. The origin is the north corner of the mapped outline
at Farringdon Road; the Charterhouse Street front is out = 0, West Smithfield out = 74.8, West Poultry Avenue along =
55 to 66.5, and the Farringdon Road front slants from along = -2 at out = 0 to along = -29 at out = 68.
"""
import math


def draw(h):
    s = h.site(63.1, 51.5185367, -0.1050606)
    part = h.part
    p = []
    # The block up to the avenue, as the mapped outline runs, with the curved south-west corner and the narrow range
    # along Farringdon Road beyond it: shops below, offices above, to the cornice.
    block = [(0, 0), (53.9, 0), (55.1, 1.4), (55.1, 73.5), (54.4, 74.7), (20.3, 74.8), (-7.4, 74.8), (-9.0, 74.8),
             (-10.5, 74.5), (-11.8, 73.8), (-12.7, 73.0), (-13.5, 72.2), (-14.1, 70.6), (-14.5, 68.7), (-14.6, 66.3),
             (-14.6, 63.9), (-14.2, 60.7), (-13.5, 57.4), (-11.4, 51.3), (-14.3, 50.4), (-16.9, 49.6), (-20.8, 60.9),
             (-20.7, 72.0), (-20.7, 73.5), (-21.5, 74.7), (-23.0, 75.3), (-24.4, 74.6), (-25.3, 73.5), (-28.8, 68.5),
             (-28.6, 62.9), (-26.0, 54.7), (-23.5, 47.3), (-14.7, 21.2), (-10.2, 7.9), (-9.5, 5.8), (-7.5, 4.2),
             (-6.0, 3.0), (-4.3, 1.6), (-2.2, 0)]
    p.append(part(s.ring(block), 0, 9.5))
    # The slate mansards of the four ranges round the hall, about 9 m deep.
    for ring in (s.box(-4, 55.1, 0, 9), s.box(46, 55.1, 0, 74.8), s.box(-10, 55.1, 66, 74.8),
                 s.ring([(-10.2, 7.9), (-23.5, 47.3), (-14.0, 47.3), (-0.7, 7.9)])):
        p.append(part(ring, 9.5, 12.5, 3.0, 'gabled'))
    p.append(part(s.ring([(-16.9, 49.6), (-20.8, 60.9), (-20.7, 73.5), (-25.3, 73.5), (-28.8, 68.5), (-28.6, 62.9),
                          (-23.5, 47.3)]), 9.5, 11.5, 2.0, 'gabled'))
    # The market hall's iron and glass roof: two long roofs either side of the dome, running with Charterhouse Street,
    # and the shorter cross roofs east and west of it.
    for o0, o1 in ((15, 22), (22, 29), (46.5, 53.5), (53.5, 61)):
        p.append(part(s.box(-1.3, 44.6, o0, o1), 9.5, 13.0, 3.5, 'gabled'))
    for a0, a1 in ((-1.4, 12.8), (30.5, 44.7)):
        p.append(part(s.box(a0, a1, 29, 46.5), 9.5, 12.5, 3.0, 'gabled'))
    # The concrete dome over the middle of the hall, on a low drum.
    p.append(part(s.circle(21.6, 37.8, 9.0), 9.5, 11.0))
    p.append(part(s.circle(21.6, 37.8, 8.6), 11.0, 15.5, 4.5, 'dome'))

    # The stone towers: an octagon on the corner of Farringdon Road and Charterhouse Street, its broad face to the
    # corner, and the block at the south-west end of the Farringdon Road range.
    def octagon(a, o, across):
        r = across / 2 / math.cos(math.pi / 8)
        return s.ring([(a + r * math.cos(math.pi / 8 + i * math.pi / 4), o + r * math.sin(math.pi / 8 + i * math.pi / 4))
                       for i in range(8)])
    p.append(part(octagon(-1.5, 8.5, 14), 0, 17.5))
    p.append(part(octagon(-17.5, 44.0, 12), 0, 16.0))
    # West Poultry Avenue, the entrance: the covered street between the General Market and the Poultry Market.
    p.append(part(s.box(55.1, 66.5, 6.5, 68.5), 0, 10.5, 3.0, 'gabled'))

    outline = [(66.5, 68.5), (55.4, 68.4), (55.4, 73.5), (54.4, 74.7)] + block[5:] + [(0, 0), (53.9, 0), (55.1, 1.4),
               (55.1, 6.5), (66.3, 6.5), (66.4, 13.8), (66.6, 61.7), (66.6, 65.2)]
    # Its mark: the corner tower over the long brick ranges and their shop canopy, as seen from Farringdon Road.
    mark = ['...#####...',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '##.#.#.#.##',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the junction of Farringdon Road and Charterhouse Street, looking south-east at the corner tower.
    return {'o': [s.ring(outline)], 'p': p, 'v': 117, 'g': mark}
