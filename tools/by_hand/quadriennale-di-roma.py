"""Quadriennale di Roma: its head office, the casino nobile of Villa Carpegna, Piazza di Villa Carpegna, Rome (a
farmhouse rebuilt as a villa by Giovanni Antonio De Rossi for Cardinal Gaspare Carpegna after 1684; altered in the
19th century; reordered 1998-2000 for the Quadriennale). The Quadriennale's exhibitions run at the Palazzo delle
Esposizioni on Via Nazionale (drawn in palazzo-delle-esposizioni.py), 5 km away; the pin, and OpenStreetMap's node for
the Fondazione La Quadriennale di Roma, stand on the villa, so the villa is drawn here.

Sources: OpenStreetMap's way 153058942 (Villa Carpegna, Wikidata Q4011866), which gives the run of the building, 50 m
north-northeast to south-southwest, but draws it too narrow in the middle; the Esri aerial, which shows the main block
about 20 m deep across the middle, the square roof of the tower at its northwest corner, and lower ranges running off
north and south. Italian Wikipedia ("rectangular, with two small towers"). Photographs on Wikimedia Commons: from the
west ("Villa Carpegna - la villa P1000740.JPG": the long low north range with its frescoed loggia, the tower, the main
block projecting beyond them) and from the east ("... P1000743.JPG": the main block with its raised middle bay over the
arched door and balcony, the tower behind, the low north range), and the garden front ("... P1000746.JPG").

No heights or dimensions are published. Plan sizes are measured from the aerial (whose roofs lie about 2.5 m west of
OpenStreetMap's outline; split the difference); heights are estimated from the photographs by storeys: the low ranges
two storeys, eaves 7.5-8 m, ridges 10 m; the main block two tall storeys, eaves 11 m, hipped roof to 13.5 m; its
raised middle bay on the east front 14 m, roof to 15.5 m; the tower 15.5 m, pyramid roof to 17 m. The loggia, the little
lookout on the north range and the chimneys are placed from the west photograph only; the aerial does not show them
clearly under the trees.

`along` runs up the west side of the building, north-northeast (bearing 13.3); `out` runs east-southeast towards the
garden path and the pin. The pin is at along 0, out 0, just off the main block's east front.
"""


def draw(h):
    s = h.site(13.3)
    part = h.part
    p = []
    # The south range: two storeys under a tiled gable running with the building.
    p.append(part(s.box(-22, -8, -18.8, -8.3), 0, 10.0, 2.2, 'gabled'))
    # The main block (De Rossi's casino): two tall storeys under a hipped roof.
    p.append(part(s.box(-8, 9, -21, -7), 0, 13.5, 2.5, 'hipped'))
    # Its east range towards the garden, a little lower.
    p.append(part(s.box(-8, 9, -7, -1.5), 0, 12.0, 1.8, 'hipped'))
    # The raised middle bay of the east front, over the arched door and the balcony.
    p.append(part(s.box(-3, 3, -9, -1.5), 0, 15.5, 1.5, 'gabled'))
    # The north range: two storeys, long and low, with the frescoed loggia on its west side.
    p.append(part(s.box(9, 26, -16.5, -8), 0, 10.0, 2.2, 'gabled'))
    p.append(part(s.box(9, 13, -8, -3), 0, 9.0, 1.5, 'hipped'))
    # The open loggia against the north range's west wall, next to the tower, under a lean-to roof.
    p.append(part(s.box(15.5, 21, -19.5, -16.5), 0, 6.5, 1.2, 'skillion'))
    # The little gabled lookout rising from the north range's roof by the loggia.
    p.append(part(s.box(17, 19.5, -15, -12.5), 7.8, 11.5, 1.0, 'gabled'))
    # The tower at the corner of the main block and the north range.
    p.append(part(s.box(9, 15.5, -17.5, -11), 0, 17.0, 1.5, 'pyramidal'))
    # Chimneys on the main block.
    p.append(part(s.box(6, 7.2, -10.5, -9.3), 11.0, 14.8))
    p.append(part(s.box(-6.5, -5.3, -4.5, -3.3), 10.2, 13.2))
    o = [s.ring([(-22, -18.8), (-22, -8.3), (-8, -8.3), (-8, -1.5), (9, -1.5), (9, -3), (13, -3), (13, -8),
                 (26, -8), (26, -16.5), (21, -16.5), (21, -19.5), (15.5, -19.5), (15.5, -17.5), (9, -17.5), (9, -21), (-8, -21), (-8, -18.8)])]
    # Its mark: the east front, the low ranges either side, the raised middle bay and the tower.
    mark = ['.......#...',
            '...#..###..',
            '..###.###..',
            '.#########.',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '###########']
    return {'o': o, 'p': p, 'v': 283, 'g': mark}
