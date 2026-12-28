"""Palazzo Massari and the Palazzina dei Cavalieri di Malta, Ferrara: the Museo Giovanni Boldini and the city's other modern art museums.

The brick palace fills the corner of corso Porta Mare and via Borso, with a taller block rising out of its roof behind the
portal; the paler three-storey palazzina continues the street front to the west. The Boldini rooms are on the palace's main
floor; the museums of the nineteenth and twentieth centuries and De Pisis fill the rest. Closed since the earthquake of 2012,
it is due to open again at the end of 2027 (Finestre sull'Arte, November 2026).

Plan: OpenStreetMap, checked against Esri's aerial picture of 16 March 2025, which gives the roofs. Heights, none of them
surveyed on the spot: people walking by the wall in a street photograph give 16.5 to 17.5 m to the palace's eaves, and the lean of
its walls in the aerial picture agrees; the palazzina's eaves are 0.79 of that in two photographs (13.3 m; the regional map,
as passed on by EUBUCCO, has 15 m for it, 20 m for the palace). The taller block (ridge about 23 m) is worked out from its long
slope in the aerial picture and is not visible in any photograph seen; the parts round the small inner court are estimated.
Left out: chimneys, portals, the balcony, and the Spazio Antonioni in the park, a museum of its own.

`along` runs east (100 degrees) with corso Porta Mare; `out` runs south, towards that street.
"""


def draw(h):
    s = h.site(100, 44.84205, 11.62468)
    part, box = h.part, s.box
    hip = lambda b, eaves, rise: part(b, 0, eaves + rise, rise, 'hipped')
    f, t = -1.8, 17                               # the street wall, the palace's eaves
    r = -18.5                                     # the ridge of the taller block
    p = [
        # The palace: the street range, the side range on via Borso and its arm towards the park.
        hip(box(-23.2, 39.4, -12.0, f), t, 2.1),
        hip(s.ring([(30.9, -38.3), (37.4, -38.3), (39.5, f), (30.9, f)]), t, 1.8),
        hip(box(19.5, 37.4, -38.3, -26.5), t, 2.3),
        part(box(22.2, 30.9, -26.5, -17.1), 0, 15),
        # The taller block, whose front slope runs up from the street eaves.
        part(box(-5.4, 22.2, r, f), 0, t),
        [[box(-5.4, 22.2, r, f)], t, 23.3, 6.3, 'skillion', 190, 0],
        part(box(-5.4, 22.2, -24.1, r), 0, 21.2),
        [[box(-5.4, 22.2, -24.1, r)], 21.2, 23.3, 2.1, 'skillion', 10, 0],
        # The low parts at the back of the west end.
        hip(box(-23.2, -14.7, -19.2, -8.0), 15, 1.8),
        part(box(-14.7, -5.4, -14.0, -12.0), 0, 15),
        # The palazzina of the Knights of Malta and its wing to the park.
        hip(box(-65.6, -23.2, -11.7, f), 13.3, 2.0),
        hip(s.ring([(-47.0, -31.8), (-37.2, -31.8), (-34.3, -9.0), (-46.6, -9.0)]), 13.3, 2.0),
        part(box(-51.7, -46.8, -16.5, -11.7), 0, 12),
    ]
    ring = s.ring([(-65.6, f), (-65.6, -11.7), (-51.7, -11.7), (-51.7, -16.5), (-46.8, -16.5), (-47.0, -31.8), (-37.2, -31.8),
                   (-34.4, -11.8), (-23.2, -11.8), (-23.2, -19.2), (-14.7, -19.2), (-14.7, -14.0), (-5.4, -14.0), (-5.4, -24.1),
                   (19.5, -24.1), (19.5, -38.3), (37.4, -38.3), (39.5, f)])
    # Its mark: the long street front in two storeys of windows with the portal, the lower palazzina to the left.
    mark = ['...########',
            '...########',
            '####.#.#.#.',
            '#.##.#.#.#.',
            '###########',
            '#.##.#.#.#.',
            '####.#...#.',
            '#.####...##',
            '######...##']
    return {'o': [ring], 'p': p, 'v': 335, 'g': mark}
