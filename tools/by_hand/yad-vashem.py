"""Yad Vashem, Mount of Remembrance, Jerusalem: the Holocaust History Museum (Moshe Safdie, opened 2005).

The record stands for the institution; its main building is Safdie's museum, a triangular concrete prism driven through
the ridge of the hill. Most of it is buried and only a glazed skylight along the apex shows above the ground. The two
ends come out of the hill: the south-east end beside the entrance plaza, and the north-west end, where the two walls
peel apart into wings over a terrace cantilevered above the Jerusalem Forest valley. That end is the famous view. The
top of the Hall of Names cone shows as a round drum north-east of the prism. The other buildings on the campus are
separate and left out: the Visitors' Centre, the Hall of Remembrance (1961), the archive and the schools.

Sources: Safdie Architects' project page (the prism 16.5 m high and 183 m long; the Hall of Names cone about 9 m);
the aerial photograph by Andrew Shiva and the view of the north end by Hagai Agmon on ArchEyes; Safdie's photograph of
the terrace inside the north end; Esri World Imagery at zoom 18; OpenStreetMap's outline of the museum (way 74078313,
"The Holocaust History Museum"), used as `o` and for every position. The mapped outline lies on the dark roof seen in
the imagery and is 201 m long with the wings (published: 183 m for the prism, 198 m in another description).
Published: the prism's height. Estimated from the photographs: how much of it stands above the ground along its length
(the full 16.5 m at the south-east end, falling to a ridge about 2 m high in the buried middle, rising again to the
north end), the base under the north terrace (about 5 m), the wings' slope down to tips near the ground, and the drum
(about 9 m across, 2.5 m high). The ground falls away steeply to the north; heights there are from the valley side.

`along` runs up the prism from the middle of its south-east end towards the north-west end (bearing 304.9); `out` runs
square to it, positive to the north-east. The record's pin is at the entrance by the road, about 120 m east of the
prism's south-east end; the museum's middle is near 31.77445, 35.17521.
"""


def draw(h):
    s = h.site(304.9, 31.7736757, 35.17610275)
    part = h.part
    p = []
    w0, w1 = -6.4, 6.4          # the prism's sides at the ground

    def prism(a0, a1, base, top):
        # A triangular section: a gabled roof as tall as the part, its ridge along the prism. The page runs a ridge along
        # a part's longer side, so a piece shorter than it is wide is marked to turn it (the last field, `across`).
        q = part(s.box(a0, a1, w0, w1), base, top, top - base, 'gabled')
        if a1 - a0 < w1 - w0:
            q[6] = 1
        p.append(q)

    # The south-east end out of the hill by the entrance plaza, and the prism sinking into the ground behind it.
    prism(-0.6, 8, 0, 16.5)
    prism(8, 20, 0, 12.0)
    prism(20, 32, 0, 8.0)
    prism(32, 44, 0, 4.5)
    # The buried middle: the glazed apex is all that shows.
    prism(44, 150, 0, 2.0)
    # Rising again as the hill falls to the north.
    prism(150, 160, 0, 5.0)
    prism(160, 168, 0, 11.0)
    prism(168, 176, 0, 17.0)
    # The north end: the concrete base under the terrace, the full prism on it, and the terrace between the wings.
    p.append(part(s.box(168, 196, -6.0, 5.0), 0, 5.0))
    prism(176, 188, 5.0, 21.5)
    p.append(part(s.ring([(188, -4.5), (197, -6.5), (197, 4.0), (188, 3.0)]), 4.2, 5.4))
    # The wings: each wall peels outward from the apex and falls to a tip near the ground at the end of the outline,
    # drawn as five sloping steps.
    for side, tip in ((-1, 13.0), (1, 10.6)):
        for j in range(5):
            o0, o1 = 0.6 + (tip - 0.6) * j / 5, 0.6 + (tip - 0.6) * (j + 1) / 5
            reach = 188 + 12.5 * (j + 1) / 5
            top = 21.5 - 19.0 * (j + 0.5) / 5
            p.append(part(s.box(182, reach, side * o0, side * o1) if side > 0 else s.box(182, reach, side * o1, side * o0),
                          max(top - 2.2, 0), top))
    # The top of the Hall of Names cone, a round drum on the hillside north-east of the prism.
    p.append(part(s.circle(148, 14, 4.5, 24), 0, 2.5))

    # The ground the museum covers, as OpenStreetMap outlines it (along, out), and the drum.
    outline = [(200.1, -13.0), (188.8, -8.8), (179.0, -6.2), (176.0, -5.4), (0.6, -6.4), (-0.6, 6.4), (18.4, 6.3),
               (167.3, 5.6), (183.5, 6.7), (192.5, 8.5), (201.0, 10.6), (201.1, 3.8), (194.6, 1.3), (187.8, 0.3),
               (187.7, -1.7), (195.2, -4.0), (200.9, -7.0)]
    o = [s.ring(outline), s.circle(148, 14, 4.5, 24)]
    # Its mark: the north end as one sees it from the valley, the wings spread from the skylight ridge over the base.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...##.##...',
            '..##...##..',
            '.##.....##.',
            '##.......##',
            '#..#####..#',
            '...#####...',
            '...#####...']
    # Seen from the north-west, looking back up the prism at the wings, as in the photographs.
    return {'o': o, 'p': p, 'v': 125, 'g': mark}
