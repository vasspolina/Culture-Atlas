"""Museum of New Zealand Te Papa Tongarewa, Cable Street, Wellington (Jasmax, Pete Bossley and Ivan Mercep, 1992 to 1998).

OpenStreetMap outlines the whole building as one way (Museum of New Zealand Te Papa Tongarewa, 6 levels, no height),
and the outline fits the Esri aerial view, so it is kept as it is. The parts are laid out from that aerial view and
from photographs on Wikimedia Commons: the forecourt ("Museum of New Zealand Te Papa Tongarewa unsaturated.jpg",
"Exterior of Te Papa, 2016-01-25.jpg", "Wellington Te Papa n.jpg"), Cable Street ("Te Papa (National Museum),
Wellington.jpg") and the harbour side ("Museum of New Zealand Te Papa Tongarewa (harbour side).jpg", "Wellington
Harbour, Te Papa, 2016-01-25.jpg", "Exterior view of Te Papa from the Wellington Waterfront.jpg"). Published: six
floors, 36,000 m2. No height is published; every height here is estimated from the photographs (people at the doors,
the building's width seen across the harbour): the sandstone west wing with its curved front about 22 m, the glazed
foyer about 18 m, the dark grey stone block on the corner of Cable Street 25 m under its curved blade of a roof, the
long Cable Street block 21 m under its overhanging roof, the main roof 22 m, the harbour end 16 m, and the curved roof
whose arch is seen from the harbour rising to about 34 m. A narrow glazed strip (the axis) runs from the foyer
north-east between the west wing and the rest.
`along` runs east-south-east down Cable Street (bearing 113); `out` runs square to it, south-south-west, so the harbour
side lies at negative out and the Cable Street front at out = 59. The pin is the frame's origin, on the roof.
"""

# OpenStreetMap's outline (way 190557095), in metres (along, out) from the pin.
OUT = [(-21.5, -7.5), (-20.4, -11.3), (-19.6, -14.0), (-21.2, -14.2), (-19.6, -23.4), (-17.7, -23.1), (-17.4, -25.8),
       (-17.2, -27.2), (-17.0, -29.2), (-16.8, -33.4), (-15.6, -33.4), (-15.6, -32.4), (-15.4, -32.3), (-15.2, -34.0),
       (-13.9, -33.2), (-13.8, -33.6), (-2.8, -27.9), (8.3, -50.4), (8.5, -50.3), (15.5, -64.3), (13.5, -65.3),
       (14.4, -67.3), (14.8, -68.2), (15.1, -68.1), (16.2, -67.6), (17.3, -70.0), (16.3, -70.5), (17.5, -73.0),
       (18.5, -72.4), (20.8, -77.1), (21.7, -76.7), (29.1, -91.6), (32.3, -97.9), (32.7, -97.7), (36.9, -105.8),
       (40.9, -103.8), (37.9, -97.5), (35.1, -91.7), (52.8, -82.9), (51.4, -80.3), (48.5, -75.0), (51.1, -58.3),
       (53.1, -45.3), (53.4, -43.5), (54.7, -42.8), (55.3, -44.0), (56.1, -43.6), (55.2, -41.4), (54.7, -39.5),
       (54.6, -38.7), (54.4, -36.8), (54.4, -34.0), (54.5, -31.1), (54.9, -27.6), (55.1, -25.0), (55.6, -24.8),
       (65.3, -20.2), (65.9, -19.9), (66.7, -21.3), (75.9, -16.7), (74.2, -14.6), (72.9, -12.8), (71.4, -10.8),
       (69.1, -4.3), (69.1, -3.7), (70.5, -2.8), (71.4, -1.9), (72.2, -0.8), (72.8, 0.4), (73.0, 1.7), (72.9, 3.0),
       (72.3, 4.2), (71.4, 5.3), (69.8, 6.3), (68.5, 6.7), (67.5, 7.0), (66.8, 7.0), (65.8, 7.0), (65.0, 7.0),
       (65.0, 7.9), (65.1, 29.2), (65.7, 31.1), (67.1, 36.0), (65.1, 35.9), (65.1, 42.9), (65.1, 47.3), (65.7, 48.4),
       (67.1, 51.1), (71.2, 59.1), (62.5, 59.1), (55.7, 59.1), (37.9, 59.2), (20.3, 59.2), (2.2, 59.2), (-5.1, 59.2),
       (-11.9, 59.1), (-21.8, 59.1), (-40.4, 59.2), (-41.6, 61.9), (-43.1, 64.9), (-44.5, 67.8), (-48.9, 65.5),
       (-47.4, 62.2), (-45.9, 59.1), (-32.8, 32.7), (-33.0, 32.4), (-36.8, 28.5), (-40.6, 24.5), (-41.3, 25.0),
       (-42.3, 25.5), (-43.2, 26.0), (-44.2, 26.3), (-45.3, 26.6), (-46.5, 26.8), (-47.5, 26.9), (-48.4, 27.0),
       (-48.8, 26.9), (-49.5, 26.9), (-50.6, 26.8), (-51.9, 26.5), (-52.6, 26.3), (-54.6, 25.6), (-56.2, 24.6),
       (-57.5, 23.6), (-58.9, 22.1), (-60.0, 20.5), (-70.2, 2.9), (-68.2, 1.6), (-73.7, -7.8), (-69.6, -7.7),
       (-67.0, -7.6), (-67.0, -10.9), (-32.8, -10.8), (-32.8, -7.5)]


def axis(o):
    """The along of the north-west face of the main body (the line the glazed axis follows) at a given out."""
    return -32.8 - 0.495 * (o - 32.7)


def clip(pts, f):
    """The part of a polygon where f(along, out) >= 0, f linear."""
    res = []
    for i, p in enumerate(pts):
        q = pts[(i + 1) % len(pts)]
        fp, fq = f(*p), f(*q)
        if fp >= 0:
            res.append(p)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            res.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return res


def draw(h):
    s = h.site(113)
    part = h.part
    p = []
    i_ne, i_sw, i_drum = OUT.index((-2.8, -27.9)), OUT.index((-45.9, 59.1)), OUT.index((-40.6, 24.5))
    body = OUT[i_ne:i_sw + 1] + [(-32.8, 32.7)]                   # everything east of the axis
    east = clip(body, lambda a, o: a - axis(o) - 4.5)              # less the glazed strip
    # The harbour end, lower: 16 m north of out = -65, with two pavilions on its roof (teal in the photographs).
    p.append(part(s.ring(clip(body, lambda a, o: -65 - o)), 0, 16.0))
    p.append(part(s.box(18, 38, -84, -68), 16.0, 21.0))
    p.append(part(s.box(30, 42, -98, -88), 16.0, 19.0))
    # The main body under its flat roof, from the harbour end to the Cable Street block.
    p.append(part(s.ring(clip(clip(east, lambda a, o: o + 65), lambda a, o: 44 - o)), 0, 22.0))
    # The glazed axis: a lower strip from the foyer north-east.
    p.append(part(s.ring([(-32.8, 32.7), (-2.8, -27.9), (1.7, -27.9), (-28.3, 32.7)]), 0, 20.0))
    # The west wing: sandstone, its curved front on the forecourt; the sandstone block north of it, on the lagoon.
    west = OUT[i_drum:] + [(-21.5, -7.5), (axis(-7.5), -7.5), (-36.0, 21.0)]
    p.append(part(s.ring(west), 0, 22.0))
    p.append(part(s.ring(OUT[:i_ne + 1] + [(axis(-7.5), -7.5)]), 0, 22.0))
    # The foyer: glass, between the curved wall and the grey block.
    p.append(part(s.ring([(-40.6, 24.5), (-36.8, 28.5), (-32.8, 32.7), (axis(-7.5), -7.5), (-36.0, 21.0)]), 0, 18.0))
    # The grey stone block on the corner of Cable Street, and the curved blade on its roof.
    grey = [(-45.9, 59.1), (-32.8, 32.7), (-14.9, 32.7), (-28.0, 59.1)]
    p.append(part(s.ring(grey), 0, 25.0))
    p.append(part(s.ring([(-36.5, 52.0), (-29.0, 37.0), (-20.0, 37.0), (-27.5, 52.0)]), 25.0, 26.2))
    p.append(part(s.ring([(-41.0, 57.0), (-31.5, 35.0), (-17.0, 35.0), (-26.5, 57.0)]), 26.2, 27.6))
    # The long block on Cable Street, and its roof overhanging the street, highest at the edge.
    band = clip(clip(body, lambda a, o: o - 44), lambda a, o: a - (-28.0 + 0.495 * (59.1 - o)))
    p.append(part(s.ring(clip(band, lambda a, o: 57.0 - o)), 0, 21.0))
    p.append(part(s.ring(clip(band, lambda a, o: 50.0 - o)), 21.0, 23.0))
    p.append(part(s.ring(clip(band, lambda a, o: o - 50.0)), 21.0, 24.5))
    # On the main roof: a long raised roof behind the Cable Street block and the tallest box over it.
    p.append(part(s.box(-10, 46, 32, 44), 22.0, 25.0))
    p.append(part(s.box(5, 30, 21, 39), 22.0, 30.0))
    # The fan: a tapering block from the axis towards the round tower, under a curved roof whose wide end is the arch
    # seen from the harbour (about 34 m), built as four lengths of three stacked layers.
    p.append(part(s.ring([(1, -30), (54, -4), (57, 3.75), (1, 3.75)]), 0, 26.0))
    def centre(a):
        t = (a - 1) / 54
        return -13.1 + 13.1 * t, 16.9 + (3.9 - 16.9) * t
    for a0, a1 in ((1, 14.5), (14.5, 28), (28, 41.5), (41.5, 55)):
        rise = 8.0 * centre((a0 + a1) / 2)[1] / 16.9
        for k, f in enumerate((0.986, 0.866, 0.553)):
            (c0, w0), (c1, w1) = centre(a0), centre(a1)
            p.append(part(s.ring([(a0, c0 - w0 * f), (a1, c1 - w1 * f), (a1, c1 + w1 * f), (a0, c0 + w0 * f)]),
                          round(26.0 + rise * k / 3, 2), round(26.0 + rise * (k + 1) / 3, 2)))
    # The round glazed tower at the east end.
    p.append(part(s.circle(67.5, 1.4, 5.6, 24), 0, 26.0))
    outline = s.ring(OUT)
    # Its mark: the forecourt view, the curved west wing, the foyer, and the grey block with its two square openings
    # and the blade on top.
    mark = ['......#####',
            '.......###.',
            '.###..#####',
            '####..###.#',
            '#####.###.#',
            '#####.#####',
            '#####.###.#',
            '#####.###.#',
            '#####.#####',
            '#####.#####',
            '###########']
    # Seen from the forecourt, as in the photographs: the camera looks east-north-east at the foyer.
    return {'o': [outline], 'p': p, 'v': 70, 'g': mark}
