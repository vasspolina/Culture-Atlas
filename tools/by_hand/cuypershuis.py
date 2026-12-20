"""Cuypershuis, Pierre Cuypersstraat 1, Roermond (Pierre Cuypers, house and workshops from 1853; the two top-lit
exhibition halls behind, by Joseph Cuypers, 1931-32; refitted by Merkx + Girod, reopened 2011).

Rijksmonument 32547. The footprint is the monument's outline in OpenStreetMap (BAG way 289821362), which matches the
PDOK aerial photograph; the massing is from that aerial and two Wikimedia Commons photographs: "Atelierwohnhaus Cuypers
I.jpg" (the front on Kapellerpoort, the main road, seen from the east) and "Atelierwohnhaus Cuypers III.jpg" (the
workshop wing along Pierre Cuypersstraat). From south to north the front shows a low red-tiled house, a stepped gable
wing, the recessed house itself (roof ridge along the road, two stepped wall dormers and a small middle gable) and the
stepped gable of the workshop wing with its tall arched window. No heights are published: all are estimated from the
front photograph against a 21 m wide house (eaves about 10 m, gables about 14.5 m, the red house about 8 m); the halls'
height is a guess from the aerial. The plan positions are BAG's. The neighbouring 1853 building to the west (BAG
start date 1853, outside the monument's outline) is left out.

`along` runs south down Kapellerpoort (bearing 166) from the corner of Pierre Cuypersstraat; `out` runs west, away
from the road into the block. The gable wings stand at out = -11.5, the house is set back to out = -7.7.
"""


def draw(h):
    s = h.site(166)
    part = h.part
    p = []

    def stepped(a0, a1, face, eave, top):
        """A stepped gable wall at the street face, in three steps above the eave."""
        w, mid, d = a1 - a0, (a0 + a1) / 2, (top - eave) / 3
        for i, f in enumerate((0.78, 0.5, 0.22)):
            p.append(part(s.box(mid - w * f / 2, mid + w * f / 2, face, face + 0.7), eave + d * i, eave + d * (i + 1)))

    # The workshop wing along Pierre Cuypersstraat: its stepped gable with the arched window ends on the main road.
    p.append(part(s.box(-7.9, 0.3, -11.6, 14.5), 0, 14.0, 4.5, 'gabled'))
    stepped(-7.9, 0.3, -11.6, 9.5, 14.4)
    # The low link behind it, on the garden.
    p.append(part(s.box(-6.2, 0.6, 14.5, 22.2), 0, 8.5, 2.5, 'gabled'))
    # The house: set back from the road, ridge along it.
    p.append(part(s.box(0.3, 21.4, -7.7, 6.0), 0, 15.5, 5.5, 'gabled'))
    p.append(part(s.box(7.7, 14.0, 6.0, 7.4), 0, 10.0))
    # Its two stepped wall dormers and the small middle gable on the street front.
    for a0, a1 in ((2.2, 6.6), (15.1, 19.5)):
        p.append(part(s.box(a0, a1, -7.9, -3.5), 10.0, 13.6, 2.4, 'gabled'))
        stepped(a0, a1, -7.9, 10.0, 14.4)
    p.append(part(s.box(9.6, 11.8, -7.9, -5.5), 10.0, 15.7, 2.0, 'gabled'))
    # The south wing: its stepped gable faces the road, the ridge runs back to the halls.
    p.append(part(s.box(21.4, 29.5, -11.4, 13.8), 0, 14.2, 4.0, 'gabled'))
    stepped(21.4, 29.5, -11.4, 10.4, 14.6)
    # The low red-tiled house at the south end of the front.
    p.append(part(s.box(29.5, 33.8, -11.3, -6.3), 0, 8.3, 2.5, 'gabled'))
    # Joseph Cuypers's two top-lit halls behind, under one hipped roof.
    p.append(part(s.box(21.1, 43.9, 13.8, 34.7), 0, 12.5, 5.0, 'hipped'))

    # The ground the monument covers, as BAG outlines it, in metres along and out.
    outline = [(-7.9, -11.7), (-7.9, 14.5), (-6.2, 14.5), (-6.2, 21.7), (0.0, 22.2), (0.7, 22.2), (0.5, 6.0), (7.7, 6.0),
               (7.7, 7.4), (14.0, 7.4), (13.9, 6.1), (21.5, 6.1), (21.5, 13.8), (21.1, 34.2), (43.9, 34.7), (42.8, 13.7),
               (29.5, 13.8), (29.3, -6.3), (33.7, -6.3), (33.8, -11.3), (29.6, -11.4), (21.8, -11.5), (21.4, -7.4),
               (16.9, -7.4), (15.7, -8.4), (14.0, -8.4), (13.4, -7.7), (8.3, -7.7), (7.7, -8.4), (5.9, -8.4), (5.2, -7.7),
               (0.2, -7.6), (0.3, -11.2), (-0.1, -11.6), (-7.4, -11.6)]
    o = s.ring(outline)
    # Its mark: the front on the main road, two stepped gables either side of the house and its dormers.
    mark = ['.#.......#.',
            '###..#..###',
            '###.###.###',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#####.#####']
    # The front faces east-north-east onto Kapellerpoort: the camera looks west-south-west at it.
    return {'o': [o], 'p': p, 'v': 256, 'g': mark}
