"""Natural History Museum, Pyongyang, beside the Central Zoo at the foot of Mount Taesong (opened 2016 with the rebuilt zoo;
architect not published).

OpenStreetMap maps the museum (way 265623270, "자연박물관") as one outline with no height, and the pin stands in its
middle, under the dome. The outline is kept as it is. The rest is from two aerial pictures (Esri World Imagery, a summer
view leaning from the west; Google's satellite layer, a winter view from nearly overhead) and one photograph of the
entrance (Rocky Road Travel, "Pyongyang Zoo in Pictures"): a long body with rounded ends and a swelling in the middle,
wrapped in balcony bands; a flat roof with a raised spine down its length, a block at each end of it and an oval glass
dome over the central hall; small domed look-out pods hung outside the balconies in four clusters; the entrance in the
middle of the east side, behind a portal of artificial rock; a short link at the south end to the zoo's main building.

Published: the floor space only, 35,000 square metres. Everything else is measured or estimated. Plan sizes come from
the aerial pictures against the mapped outline (about 116 m by 60 to 70 m; the dome about 40 m by 36 m). All heights are
estimates: the storeys are counted in the entrance photograph (a tall ground storey of about 8.5 m, two balcony floors
of about 4 m, a deep roof fascia), which gives about 18 m to the roof edge; the dome's rise (8 m), the spine and the
pods' heights are judged from the leaning aerial view.

`along` runs up the building's long axis from the zoo's main building (south-south-east) to the far end (bearing 337);
`out` runs toward the entrance forecourt (east-north-east). The pin is the origin.
"""
import math


def draw(h):
    s = h.site(337)
    part = h.part
    # The roof edge, as OpenStreetMap outlines the building, in (along, out).
    edge = [(-31.3, 29.6), (-32.4, 30.0), (-37.6, 30.8), (-42.8, 30.4), (-47.7, 29.1), (-52.4, 26.7), (-53.9, 25.1), (-56.5, 20.5),
            (-58.1, 15.6), (-58.9, 10.4), (-58.8, 9.4), (-58.7, -9.5), (-58.6, -10.9), (-57.8, -15.9), (-55.8, -20.8), (-53.1, -25.2),
            (-51.5, -26.8), (-46.8, -28.9), (-41.7, -30.1), (-36.5, -30.2), (-31.4, -29.3), (-30.4, -29.0), (-28.5, -29.8),
            (-24.3, -30.5), (-20.7, -30.4), (-14.9, -32.9), (-7.3, -34.9), (0.5, -35.4), (8.2, -34.7), (15.8, -32.5), (20.9, -30.0),
            (24.2, -29.8), (28.4, -28.7), (29.1, -28.3), (31.2, -29.0), (36.4, -29.6), (41.6, -29.2), (46.6, -27.8), (51.2, -25.4),
            (52.7, -23.7), (55.2, -19.2), (56.8, -14.2), (57.4, -9.1), (56.8, 12.3), (55.8, 17.4), (53.9, 22.2), (51.1, 26.6),
            (49.6, 28.1), (44.7, 30.2), (39.7, 31.2), (34.4, 31.2), (29.3, 30.3), (28.0, 29.8), (25.7, 30.8), (21.6, 31.5),
            (18.4, 31.4), (14.9, 33.0), (7.2, 34.9), (-0.5, 35.5), (-8.3, 34.7), (-15.8, 32.5), (-19.9, 30.5), (-22.7, 31.0),
            (-27.0, 30.9)]

    def inset(d):
        """The edge moved inward by d metres (the ring runs clockwise in (along, out), so inward is to the right)."""
        n, r = len(edge), []
        for i in range(n):
            (a0, o0), (a1, o1), (a2, o2) = edge[i - 1], edge[i], edge[(i + 1) % n]
            ta, to = a2 - a0, o2 - o0
            t = math.hypot(ta, to) or 1
            # the normal that points toward the middle of the building
            na, no = -to / t, ta / t
            if na * -a1 + no * -o1 < 0:
                na, no = -na, -no
            r.append((a1 + na * d, o1 + no * d))
        return s.ring(r)

    def oval(a, o, ra, ro, n=36):
        return s.ring([(a + ra * math.cos(2 * math.pi * i / n), o + ro * math.sin(2 * math.pi * i / n)) for i in range(n)])

    full = s.ring(edge)
    p = []
    # The body: a tall ground storey set back, two balcony floors each with its projecting band, and the roof fascia.
    p.append(part(inset(2.6), 0, 8.5))
    p.append(part(full, 8.5, 9.7))
    p.append(part(inset(2.0), 9.7, 12.5))
    p.append(part(full, 12.5, 13.7))
    p.append(part(inset(2.0), 13.7, 16.2))
    p.append(part(full, 16.2, 18.0))
    # The entrance on the east side: the rock portal and the glazed bay that rises behind it through the balconies.
    p.append(part(s.box(-14, 14, 31, 38.5), 0, 6.5))
    p.append(part(s.box(-9, 9, 30, 35.2), 6.5, 16.2))
    # The roof's spine: a raised strip down the long axis, lower strips beside it, and a block at each end.
    for sign in (1, -1):
        a0, a1 = sorted((sign * 17, sign * 42))
        p.append(part(s.box(a0, a1, -12.5, 12.5), 18.0, 19.0))
        p.append(part(s.box(a0, a1, -7.5, 7.5), 19.0, 20.5))
        b0, b1 = sorted((sign * 41, sign * 55))
        p.append(part(s.box(b0, b1, -9, 9), 18.0, 21.5))
    # The oval glass dome over the central hall, on a low drum.
    p.append(part(oval(0, 0, 20.5, 18.5), 18.0, 19.0))
    p.append(part(oval(0, 0, 20.0, 18.0), 19.0, 27.0, 8.0, 'dome'))
    # The look-out pods outside the balconies, at the two balcony floors: three and two on the east, two and three on the west.
    pods = [(38, 33.5, 12.5), (31, 33.8, 8.5), (22, 34.0, 12.5), (-25, 33.5, 8.5), (-35, 33.5, 12.5),
            (33, -31.8, 8.5), (23.5, -32.5, 12.5), (-26, -33.0, 12.5), (-35, -32.8, 8.5), (-44, -32.5, 12.5)]
    for a, o, base in pods:
        p.append(part(s.circle(a, o, 2.8, 16), base, base + 3.2, 1.4, 'dome'))
    # The link at the south end toward the round tower of the zoo's main building.
    p.append(part(s.box(-66, -57, -8, 8), 0, 8.5))
    # Its mark: the east front, the dome over three bands of balconies and the dark entrance.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '###########',
            '...........',
            '###########',
            '...........',
            '###########',
            '####.#.####']
    # Seen from the forecourt on the zoo's side: the camera looks west-south-west at the entrance front.
    return {'o': [full], 'p': p, 'v': 247, 'g': mark}
