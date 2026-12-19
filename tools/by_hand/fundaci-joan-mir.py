"""Fundació Joan Miró, Parc de Montjuïc, Barcelona (Josep Lluís Sert, opened 1975; extended by Jaume Freixa, 1988 and
1999-2001).

From the PNOA orthophoto (Instituto Geográfico Nacional) and Esri imagery, laid over OpenStreetMap's multipolygon
(relation 3347844, "Fundació Joan Miró"), and from photographs on Wikimedia Commons: the lawn front with Calder's red
sculpture ("Fundació Miró.JPG"), the entrance canopy, the roof terrace, the gallery lanterns, and an oblique aerial from
the south-east. The Catalan Wikipedia article describes the parts: galleries round a square patio with an olive tree, a
second patio with a carob tree, an octagonal tower holding the auditorium, library and a gallery, and roofs lit by
quarter-cylinder skylights. The building is low and white: galleries of about two storeys whose quarter-round
lanterns, glass on the north face, rise above flat terraces paved in red tile.

Plan positions are taken from the orthophoto and OpenStreetMap's outline, which is right except that it leaves out the
block on the north-west slope (seen in both orthophotos, joined to the galleries; drawn here as a separate ring). No
heights are published: the walls (7.5 m), the lanterns (to 11.5 m), the octagon (14 m with its roof lantern to 16 m) and
the tower by the entrance (15 m) are estimated from the photographs, using door heights. The ground falls away to the
north-west; the model stands on one level.

`along` runs north-east (bearing 49), with the long front on Avinguda de Miramar; `out` runs south-east, toward the
avenue and the entrance. The frame is set at the pin, which falls in the entrance hall beside the olive-tree patio.
"""
import math


def draw(h):
    s = h.site(49.0)
    part = h.part
    W, L = 7.5, 11.5        # gallery walls, lantern tops
    p = []

    # The gallery ranges, flat-roofed terraces at about 7.5 m.
    for a0, a1, o0, o1 in (
            (-60, -37.6, -40, -1),     # the south-west range (the Calder lawn end)
            (-59, -46.5, -1, 8),       # its south end, on the lawn
            (-46.5, -37.6, 4.4, 13.3),  # the bay that steps out by the lawn
            (-37.6, -22.5, -23, -18),  # the range behind the olive-tree patio
            (-37.6, -20, -2, 4.5),     # in front of it, toward the entrance
            (-22.5, -13.5, -23, -2),   # between the two patios
            (-22.5, 23.5, -31.5, -18),  # the long north range over the city
            (13, 23.5, -40.5, -31.5),  # its north-east end
            (17, 24.5, -18, -4.5),     # the east range
            (-20, 24.5, -4.5, 6.2),    # the entrance hall along the patios
            (11, 23.5, 6.2, 21.6)):    # the 1988 wing south of the hall
        p.append(part(s.box(a0, a1, o0, o1), 0, W))
    # The lower roof over the gallery next to the carob-tree patio.
    p.append(part(s.box(-6, 10.3, -18, -4.5), 0, 4.5))
    # The east block with the red-tiled roof terrace, a storey above the rest.
    p.append(part(s.box(10.3, 24, -18, -4.5), 0, 10.5))
    # The block on the north-west slope, below the north range.
    p.append(part(s.box(-34, -20, -40, -23), 0, 6.0))
    p.append(part(s.box(-20, -7, -45, -31.5), 0, 6.0))
    p.append(part(s.box(-36, -20, -46, -40), 0, 6.0))

    # The quarter-cylinder lanterns: a tall glass face on the north-west, curving down to the south-east (skillion
    # sloping toward 139 degrees).
    def lantern(a0, a1, o0, o1, top=L, base=W, face=139):
        p.append([[s.box(a0, a1, o0, o1)], base, top, round(top - base - 0.5, 2), 'skillion', face, 0])
    for a0, a1, o0, o1 in (
            (-59, -52, -32, -25), (-51, -44, -32, -25),
            (-59, -52, -19, -12), (-51, -44, -19, -12),
            (-59, -52, -4, 3), (-46, -38.5, 5, 12),
            (-21.5, -14.5, -19, -12.5), (-21.5, -14.5, -10, -3.5),
            (-20, -11, -31, -24), (3, 12, -31, -24), (13, 22.5, -31, -24),
            (13.5, 22.5, -40, -33)):
        lantern(a0, a1, o0, o1)

    # The octagonal tower by the entrance (auditorium, library, a gallery), with the lantern on its tiled roof.
    oa, oo, r = -5.5, 15.8, 10.0
    rv = r / math.cos(math.pi / 8)     # flats square to along and out, as in the orthophoto
    p.append(part(s.ring([(oa + rv * math.cos(math.pi / 8 * (2 * i + 1)), oo + rv * math.sin(math.pi / 8 * (2 * i + 1))) for i in range(8)]), 0, 14.0))
    p.append(part(s.box(-10, -1, 12, 19), 14.0, 16.0))
    # The white tower beside the entrance, over the hall.
    p.append(part(s.box(-10, -4, -6, -1), W, 15.0))
    # The scalloped canopy over the door.
    p.append(part(s.box(-20, -13, 6.2, 9.5), 2.8, 4.0))

    # The ground: OpenStreetMap's outline, and the north-west block it leaves out.
    outline = [(-20.2, 4.6), (-25.5, 4.5), (-25.5, 9.3), (-31.0, 9.4), (-30.8, 4.4), (-37.7, 4.4), (-37.6, 13.3),
               (-46.5, 13.4), (-46.7, 7.7), (-59.1, 8.0), (-58.9, -1.2), (-60.0, -3.7), (-60.0, -30.9), (-59.6, -40.2),
               (-51.0, -40.1), (-51.0, -31.4), (-46.7, -31.4), (-46.7, -39.6), (-37.6, -39.7), (-37.7, -23.0),
               (-22.3, -22.9), (-22.7, -31.9), (-13.4, -31.9), (-13.4, -23.1), (-9.0, -23.0), (-8.7, -31.6),
               (8.5, -31.3), (8.7, -22.6), (13.2, -22.7), (13.0, -40.5), (23.4, -40.5), (23.6, -22.8), (27.0, -22.8),
               (27.1, -17.7), (23.2, -17.9), (24.3, -15.8), (24.5, -4.5), (23.3, -4.3), (23.6, 21.6), (12.0, 21.7),
               (11.0, 6.2), (-2.4, 6.2), (2.5, 13.0), (3.3, 19.8), (2.0, 19.9), (-2.3, 24.7), (-2.2, 25.9),
               (-8.9, 26.0), (-8.7, 24.6), (-14.2, 19.7), (-14.3, 13.5), (-12.9, 12.1)]
    nw = [(-36, -46), (-7, -46), (-7, -31.5), (-20, -31.5), (-20, -23), (-34, -23), (-34, -40), (-36, -40)]
    # Its mark: two quarter-round lanterns over the white gallery wall, the door below.
    mark = ['##....##...',
            '###...###..',
            '####..####.',
            '#####.#####',
            '###########',
            '###########',
            '###.....###',
            '###.....###']
    # Seen from the lawn by Avinguda de Miramar, as in the photographs: the camera looks north-west at the entrance
    # front, the octagon on the right.
    return {'o': [s.ring(outline), s.ring(nw)], 'p': p, 'v': 325, 'g': mark}
