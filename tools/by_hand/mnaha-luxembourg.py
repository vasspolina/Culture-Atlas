"""National Museum of Archaeology, History and Art (MNAHA), Marché-aux-Poissons, Luxembourg.

A closed box of pale stone on the fish market, with one long low window at its foot and a glass slit at its eastern corner.
Behind it lie glass-roofed halls, a long roofed range, and older wings to the west and along the bend of rue Wiltheim.

Plan: OpenStreetMap (ways 48994767 and 171495667), which agree with each other; the divisions inside that outline come from
the aerial photograph (Esri World Imagery), whose north-south scale is squeezed on this cliff-top and was fitted to the map.
Seen in photographs: the front, its eastern end and the old house at its western side (Wikimedia Commons, 2015 to 2026).
The box is 16 m high, scaled from two photographs of its 29 m front (about 2 m either way). The old house and the glass hall
beside it are set against the box in those photographs. The rear range, the curved wing and the flat block at the
north-west were seen from the air only, and their heights are guesses. The museum's rooms in the houses across rue Wiltheim
are left out, and the ground, which falls to the east, is drawn level.

`along` runs north and `out` east, from the pin, which stands about 55 m west-north-west of the building.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def r(*pts):  # points as (east, north)
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The stone box: walls over the recessed window, a parapet, and the louvred glass roof inside it.
    front = [(43.3, -37.3), (72.2, -39.8)]
    p.append(part(r((42.9, -28.6), (43.2, -36.5), (72.1, -39), (72.8, -29.6)), 0, 3.6))
    p.append(part(r(front[0], (44.6, -37.4), (44.6, -36.4), (43.2, -36.3)), 0, 3.6))
    p.append(part(r((66.5, -39.3), front[1], (72.3, -38.6), (66.5, -38.2)), 0, 3.6))
    p.append(part(r((42.9, -28.6), *front, (72.8, -29.6)), 3.6, 15.4))
    p.append(part(r((42.9, -28.6), *front, (72.25, -38.9), (43.3, -36.4)), 15.4, 16.2))
    p.append(part(r((42.9, -28.6), (72.8, -29.6), (72.8, -30.4), (42.9, -29.5)), 15.4, 16.2))
    p.append(part(r((42.9, -29.5), (43.3, -36.4), (44.4, -36.5), (44, -29.5)), 15.4, 16.2))
    p.append(part(r((71.7, -30.4), (72.8, -30.4), (72.2, -38.9), (71.1, -38.8)), 15.4, 16.2))
    p.append(part(r((45.2, -30.2), (45.5, -35.8), (70.4, -38), (71, -31)), 15.4, 15.9))
    # The glass-roofed halls behind it.
    p.append(part(r((29.6, -21), (69.1, -24), (69.2, -29.5), (42.9, -28.6), (29.6, -26)), 0, 13.5))
    p.append(part(r((29, -26), (42.9, -28.6), (42.9, -30.5), (37.8, -30.5), (29, -29.5)), 0, 11.5))
    # The long range, ridged, with a strip of glass along the ridge.
    p.append(part(r((24.2, -11.4), (47.5, -13.2), (62, -19.2), (69.2, -24), (24.2, -20.6)), 0, 14))
    p.append([[r((28.6, -13.4), (52.4, -14.4), (61, -18.6), (61, -20.4), (28.6, -17.8))], 14, 15.6, 1.6, 'gabled', None, 0])
    # The old wing on the west and the old house at the corner of the square.
    p.append(part(r((24.2, -14), (29.4, -14), (29.4, -31), (23.9, -31)), 0, 17, 4, 'hipped'))
    p.append(part(r((23.3, -29.8), (37.6, -29), (36.9, -37.8), (23.6, -39.1)), 0, 18.5, 4.5, 'hipped'))
    # The curved wing on rue Wiltheim, in three lengths, and the small glass court inside it.
    for q in (((26, 3.2), (38.9, 3.3), (38.4, -5.6), (27.7, -5.3)),
              ((38.9, 3.3), (50.7, -2.6), (58.4, -9.4), (52.6, -14), (38.4, -5.6)),
              ((58.4, -9.4), (71.1, -24), (69.3, -24), (61, -18.1), (52.6, -14))):
        p.append(part(r(*q), 0, 12))
    p.append(part(r((28.5, 1.4), (38.2, 1.6), (37.8, -3.8), (29.4, -3.6)), 12, 15, 3, 'gabled'))
    p.append([[r((38.2, 1.6), (50, -4.2), (57, -10.4), (53, -12), (37.8, -3.8))], 12, 15, 3, 'gabled', None, 0])
    p.append(part(r((30.4, -5.4), (38.4, -5.7), (38.2, -12.4), (30.2, -11.8)), 0, 10.5))
    p.append(part(r((38.4, -5.6), (52.6, -14), (47.5, -13.2), (38.2, -12.4)), 0, 11.5))
    # The flat-roofed block at the north-west.
    p.append(part(r((17.3, 1.1), (26, 3.2), (27.7, -5.3), (30.4, -5.4), (30.2, -11.7), (24.2, -11.3), (24.2, -16.1), (23.1, -16.1)), 0, 10))

    outline = r((17.3, 1.1), (31.1, 4.4), (38.9, 3.3), (50.7, -2.6), (58.4, -9.4), (63.3, -14.9), (71.1, -24), (69.2, -24), (69.2, -29.5),
                (72.8, -29.6), (72.2, -39.8), (43.3, -37.3), (42.9, -30.5), (37.7, -30.4), (36.9, -37.8), (23.6, -39.1), (23.2, -29.8), (24.2, -29.8), (24.2, -16.1), (23.1, -16.1))
    # The blank stone front with its banner, and the long window with the door at its foot.
    mark = ['...........',
            '###########',
            '###########',
            '########.##',
            '########.##',
            '########.##',
            '###########',
            '###########',
            '#.......###',
            '#..#....###',
            '###########']
    return {'o': [outline], 'p': p, 'v': 330, 'g': mark}
