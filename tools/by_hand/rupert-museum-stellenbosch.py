"""Rupert Museum, Stellenbosch: long white Cape barns by the Eerste River, with vineyards on two sides.

The museum was commissioned by Huberte Rupert and designed by Hannes Meiring (Art Times). Three long gabled halls under
dark roofs, each ended by white gable walls that stand above the roof: one along the garden, two square to it, joined
by a fourth short roof into an H. A flat-roofed foyer ties the first hall to the others, and a later flat range
carrying solar panels lies along its back.

Measured: the plan of every roof, from two aerial photographs by Esri, checked against OpenStreetMap, which has not
got the whole of the new range; two open canopies from OpenStreetMap.
Seen in photographs: the garden hall from its gable end and its long side, with the next hall behind (Flickr, 2011).
Estimated: all the heights. The roofs are drawn at 45 degrees, as the gables show, so the ridge follows from the
width; the eaves are read off the gable. No photograph found shows the new range from the ground.

`along` runs up the garden hall, to the north-east; `out` runs away from the road, to the south-east.
"""


def draw(h):
    s = h.site(52.3, -33.9418053, 18.8498235)
    part = h.part

    def gable(a0, a1, o0, o1):
        """An end wall a little thicker and higher than the roof it stops; its ridge runs the short way."""
        return part(s.box(a0, a1, o0, o1), 0, 11.1, 5.6, 'gabled')[:6] + [1]
    p = [
        # The garden hall.
        part(s.box(-58.4, -18.2, -4.6, 7.0), 0, 10.6, 5.4, 'gabled'),
        gable(-59.0, -58.3, -4.8, 7.2), gable(-18.3, -17.6, -4.8, 7.2),
        # The range with the solar panels behind it, its parapet at the end.
        part(s.box(-58.7, -16.8, 7.0, 20.5), 0, 5.0),
        part(s.box(-59.0, -58.4, 7.0, 20.8), 0, 5.6),
        # The foyer and the walled yard.
        part(s.box(-17.7, -3.6, -6.2, 8.4), 0, 5.0),
        part(s.box(-17.7, -3.6, -6.4, -5.9), 5.0, 5.6),
        part(s.box(-15.5, -3.6, 9.0, 9.4), 0, 3.4),
        part(s.box(-15.5, -15.1, 9.4, 20.3), 0, 3.4),
        part(s.box(-15.5, -3.6, 19.9, 20.3), 0, 3.4),
        # The two halls across, and the short roof that joins them, between walls that stand above its eaves.
        part(s.box(-3.6, 7.6, -24.0, 26.4), 0, 10.6, 5.4, 'gabled'),
        gable(-3.8, 7.8, -24.7, -24.0), gable(-3.8, 7.8, 26.4, 27.1),
        part(s.box(24.4, 35.6, -24.0, 26.4), 0, 10.6, 5.4, 'gabled'),
        gable(24.2, 35.8, -24.7, -24.0), gable(24.2, 35.8, 26.4, 27.1),
        part(s.box(2.0, 30.0, -5.8, 8.0), 0, 10.6, 5.4, 'gabled'),
        part(s.box(7.6, 24.4, -6.3, -5.8), 0, 5.8),
        part(s.box(7.6, 24.4, 8.0, 8.5), 0, 5.8),
        # Open canopies: before the joining roof, by the foyer door, at the end of the garden hall.
        part(s.box(8.8, 24.0, -11.0, -6.3), 2.8, 3.1),
        part(s.box(-18.0, -7.4, -12.8, -10.5), 2.8, 3.1),
        part(s.box(-67.7, -59.0, -5.8, 3.4), 2.8, 3.1),
    ]
    o = s.ring([(-59.0, -4.8), (-17.7, -4.8), (-17.7, -6.4), (-3.8, -6.4), (-3.8, -24.7), (7.8, -24.7), (7.8, -6.3), (24.2, -6.3), (24.2, -24.7),
                (35.8, -24.7), (35.8, 27.1), (24.2, 27.1), (24.2, 8.5), (7.8, 8.5), (7.8, 27.1), (-3.8, 27.1), (-3.8, 20.3), (-15.5, 20.3), (-16.8, 20.8),
                (-59.0, 20.8)])
    # Its mark: the gable of the barn, a loft door over the great door.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..###.###..',
            '.####.####.',
            '###########',
            '###########',
            '####...####',
            '####...####',
            '####...####',
            '####...####']
    # From the road, with the end of the garden hall on the right.
    return {'o': [o], 'p': p, 'v': 85, 'g': mark}
