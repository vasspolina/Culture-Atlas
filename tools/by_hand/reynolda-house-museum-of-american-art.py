"""Reynolda House, Winston-Salem (Charles Barton Keen for Katharine and R. J. Reynolds, 1912-1917), with the Mary and
Charlie Babcock Wing joined to its east end (2005, 31,619 sq ft).

Sources: the photographs on Wikimedia Commons ("Reynolda house front 2021.jpg", the garden front with its fountain;
"Winston-Salem - Reynolda House 01.jpg" and "02.jpg"; "Reynolda House south facade 1919.jpg"; "Reynolda north facade
1919 1.jpg", the curved porch on the lake side), Esri aerial imagery, and OpenStreetMap's outlines (way 31274569,
"Reynolda House", and way 31274570, the Babcock Wing, which share an edge). The house is a long bungalow under green
Ludowici tile in three lengths on three axes: a west wing running south-west, the two-storey centre block with its two
pedimented gables and a deep porch roof over the ground floor, and a two-storey east wing turned a few degrees further
east; a low link leads to a cross-gabled pavilion and on to the Babcock Wing (a green-tiled gabled range on the west,
flat white roofs to the east, a glass-roofed hall to the south). Only the dates and the wing's floor area are
published; every height (centre ridge about 13 m, wings about 11 m, porch eaves about 4.4 m) is estimated from the
photographs by counting storeys. The estate's village, gardens and conservatory are left out.

Frames: each wing has its own (`along` runs with its length, eastward; `out` is square to it, to the south). The
Babcock frame (bearing 93) sits at the pin, so there `along` is about metres east and `out` about metres south.
"""
import math


def draw(h):
    part = h.part
    s0 = h.site(90)                 # metres east (along) and south (out) of the pin

    def frame(bearing, e, n):
        lon, lat = s0.at(e, -n)
        return h.site(bearing, lat, lon)

    p = []
    # The centre block, from OpenStreetMap's corners (31.3 m by 21.6 m), its garden front to the south-south-east.
    c = frame(79, 2.55, 1.9)
    p.append(part(c.box(-15.6, 15.6, -10.8, 10.8), 0, 5.6, 1.2, 'mansard'))      # ground floor under the porch roof
    p.append(part(c.box(-15.2, 15.2, -6.0, 5.0), 4.4, 13.0, 4.2, 'hipped'))       # the upper storey and its roof
    for a in (-11.6, 11.6):                                                        # the two pedimented gables
        p.append(part(c.box(a - 2.8, a + 2.8, -2.0, 5.4), 4.4, 11.8, 3.0, 'gabled'))
    for a in (-13.4, 13.4):                                                        # the stone chimneys at the ends
        p.append(part(c.box(a - 1.0, a + 1.0, -3.5, -1.5), 0, 15.0))
    # The curved porch on the lake side, under a deck.
    ring = [(-2.0 + 7.0 * math.cos(math.pi * i / 18), -10.8 - 7.0 * math.sin(math.pi * i / 18)) for i in range(19)]
    p.append(part(c.ring(ring), 0, 4.4))
    # The west wing, running south-west from the centre block, with a porch roof along its south side.
    w = frame(60, -31.35, -12.3)
    p.append(part(w.box(0, 24.0, -4.7, 3.5), 0, 11.0, 3.8, 'hipped'))
    p.append(part(w.box(0, 22.0, -4.7, 6.5), 0, 4.6, 1.0, 'mansard'))
    p.append(part(w.box(6.5, 8.5, -3.0, -1.0), 0, 12.5))                          # its chimney
    # The east wing, two storeys, turned to bearing 94, with its own porch roof to the south.
    e = frame(94, 17.85, 5.05)
    p.append(part(e.box(0, 22.5, -4.5, 2.0), 0, 10.8, 3.4, 'hipped'))
    p.append(part(e.box(0, 22.5, -4.5, 4.5), 0, 4.4, 0.9, 'mansard'))
    p.append(part(e.box(14.0, 15.8, -3.5, -1.7), 0, 12.3))                        # its chimney
    # Babcock frame: the low link, the cross-gabled pavilion, the glass-roofed hall and the wing to the north.
    b = h.site(93)
    p.append(part(b.box(39.1, 48.0, -7.5, -3.2), 0, 4.6, 1.2, 'gabled'))
    p.append(part(b.box(47.8, 58.0, -6.5, 0.0), 0, 9.0, 4.5, 'gabled'))
    p.append(part(b.box(50.3, 55.8, -11.0, 5.5), 0, 9.5, 5.0, 'gabled'))
    p.append(part(b.box(57.9, 79.0, -10.0, 1.0), 0, 5.0))
    p.append(part(b.box(48.0, 56.5, -21.9, -11.0), 0, 4.5))                       # the connector north
    p.append(part(b.box(43.6, 56.0, -53.0, -21.9), 0, 11.0, 4.0, 'gabled'))       # the green-tiled range
    p.append(part(b.box(56.0, 61.0, -44.0, -20.0), 0, 5.0))
    p.append(part(b.box(58.0, 82.0, -53.0, -44.0), 0, 10.0))
    p.append(part(b.box(58.0, 82.0, -44.0, -31.0), 0, 7.5))
    p.append(part(b.box(61.0, 82.0, -31.0, -23.8), 0, 5.0))
    # The ground: OpenStreetMap's two outlines.
    o = [
        [[-80.2828908, 36.1257315], [-80.2829972, 36.125682], [-80.2830821, 36.1256425], [-80.2831347, 36.1257162],
         [-80.2829106, 36.1258205], [-80.2829241, 36.1258756], [-80.2825836, 36.1259301], [-80.2825704, 36.1258763],
         [-80.2823187, 36.1258627], [-80.2823206, 36.1258395], [-80.2823239, 36.1258003], [-80.2823254, 36.1257826],
         [-80.2825524, 36.1257949], [-80.2825388, 36.1257375], [-80.2828797, 36.1256846], [-80.2828908, 36.1257315]],
        [[-80.2822436, 36.1262457], [-80.2821117, 36.1262398], [-80.2821127, 36.1262252], [-80.2820992, 36.1262246],
         [-80.2820845, 36.1262239], [-80.2820834, 36.1262396], [-80.2818205, 36.1262278], [-80.2818387, 36.1259652],
         [-80.2820494, 36.1259747], [-80.2820481, 36.1259941], [-80.2820725, 36.1259953], [-80.2820769, 36.1259325],
         [-80.2821147, 36.1259342], [-80.2821184, 36.1258812], [-80.2821102, 36.1258808], [-80.2821121, 36.1258532],
         [-80.2818775, 36.1258424], [-80.2818845, 36.1257431], [-80.2821179, 36.1257539], [-80.2821186, 36.1257431],
         [-80.2821691, 36.1257454], [-80.2821711, 36.1257166], [-80.2822261, 36.1257191], [-80.2822242, 36.1257468],
         [-80.2822345, 36.1257473], [-80.2822311, 36.1257961], [-80.2823239, 36.1258003], [-80.2823206, 36.1258395],
         [-80.2822241, 36.1258351], [-80.2822212, 36.1258774], [-80.282195, 36.1258762], [-80.2821906, 36.1259404],
         [-80.282205, 36.125941], [-80.2822035, 36.1259633], [-80.2822627, 36.125966], [-80.2822436, 36.1262457]],
    ]
    # Its mark: the garden front, the chimneys and two gables over the long tiled roof, the porch's doors below.
    mark = ['.#.......#.',
            '.#.#...#.#.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The camera looks north-north-west at the garden front, as in the 2021 photograph across the fountain.
    return {'o': o, 'p': p, 'v': 349, 'g': mark}
