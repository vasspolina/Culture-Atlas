"""Manchester Art Gallery, Mosley Street, Manchester: the Royal Manchester Institution (Charles Barry, 1824 to 1835,
Greek Ionic), the Athenaeum (Barry, 1837, an Italian palazzo; attic and mansard roof added after a fire in the 1870s)
and the extension by Michael Hopkins and Partners (competition 1994 to 1995, opened 2002) that fills the rest of the
block and links the two.

No mapped file: the outline is OpenStreetMap's way 30957808 "Manchester Art Gallery", read from the OSM API, which
covers the whole block between Mosley Street, Princess Street, George Street and Nicholas Street with two open yards.
The parts were read from an aerial view (Esri World Imagery) and photographs on Wikimedia Commons: the Mosley Street
front from the north and south ("Manchester Art Gallery, Mosley Street", "Manchester Art Gallery, May 2020", geograph
1748756, 3188649, 7313031, 2943739, 5466851), the portico head on ("Manchester Art Gallery..jpg", "DSC05631"), the
Athenaeum from the Princess Street and George Street corner ("Athenaeum, Princess Street, Manchester (6527393187)")
and the glass link inside (geograph 7184189). From the aerial view: the Institution's flat roof with nine glazed roof
lights round the clerestory over the entrance hall, the glass link along its back, the Athenaeum's mansard with a
glazed top, Hopkins's middle volume on the portico's axis and his east block on George Street and Nicholas Street with
three long roof lights. Hopkins describes the new building as taking the scale of the Athenaeum.

Published: the 11-bay front (three-bay side ranges, a five-bay centre with a hexastyle Ionic portico and pediment),
two storeys on a raised plinth, the attic over the entrance hall; the Athenaeum's nine bays on Princess Street and
seven on George Street, two storeys with attic and mansard. Plan positions come from the mapped outline. No heights are
published; all are estimates from the photographs: the Institution's cornice and parapet 15 m, the portico's columns
10 m on a 1.8 m plinth, the pediment to 17.4 m, the clerestory to 20.5 m; the Athenaeum's cornice 17 m, attic 20 m,
mansard 24 m, chimneys 25.5 m; Hopkins's east block 20 m with roof lights to 21.5 m, the middle volume 18.5 m, the
glass link 16.5 m. The portico's width (15 m) is read from the aerial view and the head-on photographs.

`along` runs north-east along Mosley Street (bearing 41), from the Princess Street corner (along = 0) to the Nicholas
Street end (along = 52.5); `out` runs south-east, into the block, from the Mosley Street front (out = 0) to George
Street (out = 58 to 59). The Athenaeum holds the Princess Street and George Street corner; the pin stands on the
glass link in the middle of the block.
"""

RMI = 15.0           # the Institution's cornice and parapet
ATH = 17.0           # the Athenaeum's main cornice


def draw(h):
    s = h.site(41, 53.478653, -2.2419992)
    part = h.part
    p = []
    # The Royal Manchester Institution: the block on Mosley Street.
    p.append(part(s.ring([(0, 0), (52.2, 0.1), (52.8, 23.9), (0.8, 23.9)]), 0, RMI))
    # Its glazed roof lights round the clerestory.
    for a0, a1, o0, o1 in ((3, 11.5, 2, 10.5), (13, 19.5, 2, 10.5), (33, 40, 2, 10.5), (41.5, 50, 2, 10.5),
                           (3, 11.5, 13.5, 22), (13, 19.5, 13.5, 22), (22, 31, 15.5, 22), (33, 40, 13.5, 22),
                           (41.5, 50, 13.5, 22)):
        p.append(part(s.box(a0, a1, o0, o1), RMI, RMI + 1.3, 1.3, 'hipped'))
    # The portico: plinth and steps, six Ionic columns, entablature, and the pediment, its ridge running back.
    p.append(part(s.box(17.5, 35.0, -7.0, -4.5), 0, 0.9))
    p.append(part(s.box(18.25, 34.25, -4.5, 0), 0, 1.8))
    for i in range(6):
        p.append(part(s.circle(19.4 + i * 2.74, -3.6, 0.6, 12), 1.8, 11.8))
    p.append(part(s.box(18.75, 33.75, -4.3, 0), 11.8, 14.2))
    p.append(part(s.box(18.75, 33.75, -4.3, 13.0), 14.2, 17.4, 3.2, 'gabled'))
    # The attic over the entrance hall, a clerestory standing above the pediment.
    p.append(part(s.box(20.75, 31.75, 1.5, 14.5), 14.2, 20.5, 1.0, 'hipped'))
    # Hopkins's glass link along the Institution's back, up to the middle volume.
    p.append(part(s.ring([(16.8, 23.9), (37.1, 24.3), (37.4, 31.1), (40.0, 31.1), (40.0, 38.0), (18.5, 38.0),
                          (18.5, 31.3), (17.0, 31.3)]), 0, 16.5))
    # The middle volume on the portico's axis, and the east block on George Street and Nicholas Street.
    p.append(part(s.ring([(18.5, 38.0), (40.0, 38.0), (40.0, 58.0), (18.5, 58.5)]), 0, 18.5))
    p.append(part(s.ring([(40.0, 31.1), (55.3, 31.1), (56.3, 57.6), (40.0, 58.0)]), 0, 20.0))
    for o0, o1 in ((32.5, 39.5), (41.0, 48.5), (50.0, 56.5)):
        p.append(part(s.box(41.5, 54.5, o0, o1), 20.0, 21.5, 1.5, 'gabled'))
    # The Athenaeum on the Princess Street and George Street corner: the palazzo, its attic, the mansard and chimneys.
    p.append(part(s.ring([(-2.2, 32.0), (18.5, 31.3), (18.5, 58.5), (-2.1, 58.9)]), 0, ATH))
    p.append(part(s.ring([(-1.8, 32.4), (18.1, 31.7), (18.1, 58.1), (-1.7, 58.5)]), ATH, 20.0))
    p.append(part(s.ring([(-1.4, 32.8), (17.7, 32.1), (17.7, 57.7), (-1.3, 58.1)]), 20.0, 24.0, 4.0, 'mansard'))
    for a, o in ((-1.0, 33.4), (-1.0, 41.5), (-1.0, 49.5), (-0.9, 57.5), (8.2, 57.3), (17.2, 57.2), (17.2, 32.8),
                 (8.2, 33.1)):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), 19.5, 25.5))
    outline = s.ring([(0, 0), (17.5, 0), (17.5, -7.0), (35.0, -7.0), (35.0, 0.05), (52.2, 0.1), (52.8, 23.9),
                      (37.1, 24.3), (37.4, 31.1), (55.3, 31.1), (56.3, 57.6), (-2.1, 58.9), (-2.2, 32.0), (17.0, 31.3),
                      (16.9, 28.0), (16.8, 23.4), (0.8, 23.9)])
    # Its mark: the portico, the pediment and the attic rising behind it.
    mark = ['...#####...',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Mosley Street, a little from the Princess Street corner, so the Athenaeum shows behind on the right.
    return {'o': [outline], 'p': p, 'v': 115, 'g': mark}
