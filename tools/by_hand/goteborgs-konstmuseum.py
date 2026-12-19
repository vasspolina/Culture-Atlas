"""Göteborgs konstmuseum, Götaplatsen 6, Gothenburg (Sigfrid Ericson and Arvid Bjerke, drawn from 1919, built 1921 to
1923 for the city's jubilee exhibition; extension to the east by Rune Falk and White, 1966 to 1968). Göteborgs
Konsthall, by the same architects and of the same year, stands against the museum's south-west end, forward of it on
the square; it is drawn here as part of the whole.

The museum is a tall yellow-brick block at the head of Götaplatsen, its front to the north-west: seven deep arched
loggias in a plain wall under a cornice and a two-step attic, standing on a granite terrace that holds the entrance
(Hasselblad Center to the left, Konsthallen to the right) with stairs rising sideways to the terrace at both ends.
Behind it, on the south-east, the 1968 wing has five glazed ridge roofs that run back from the main block. The
Konsthall is a lower block with tall arched windows on its north-east face and a railing on its roof, its front wing
reaching forward onto the square beside the museum's terrace.

Sources: the footprints of the museum and of the Konsthall in OpenStreetMap (relations 16887890 and 16887891; the
museum's matches the aerial view and is used as it is), Esri World Imagery for the roofs (the main block's flat roof
with roof lights, a pale band behind it, the five ridges of the 1968 wing), and photographs on Wikimedia Commons:
"KonstmuseetGbg.jpg" (the front, square on), "Konstmuseet goteborg sweden 20100717.jpg", "Götaplatsen, 2019 (01).jpg"
and "Göteborg - KMB - 16001000313524.jpg" (the museum with the Konsthall beside it), "Konstmuseets trappa Gbg.jpg"
(the loggias from the stairs). Published: the dates and architects, the seven arches, the 1968 wing's three levels.
Measured from the square-on photograph, scaled by the 78.7 m front of the mapped footprint: the brick wall 18.6 m
from the terrace to the cornice, cornice and attic about 4 m, the arches about 4 m wide at 7 m centres and 12 m high.
Estimated: the terrace 7 m above the entrance forecourt, so the attic stands at 29.8 m; the 1968 wing 14 m with ridges
of 2.5 m (OpenStreetMap gives 9.6 m; the ground rises behind the museum); the Konsthall 17 m and its front wing
18 m, about six tenths of the museum's height in the photographs; the low strip along the north-east side 6 m.

`along` runs north-east along the front (bearing 52.4); `out` runs south-east, away from the square. The museum's
front wall is at out = -3.6 from along = -52.2 to 26.5, the terrace's front at out = -23.1 to -29.5, the main block's
back at out = 16.6 and the 1968 wing's back at out = 48. The Konsthall lies at along = -41 to -81, out = -14 to -60.
The pin stands on the main block.
"""

TERRACE = 7.0       # the granite terrace in front of the loggias, over the entrance hall
WALL = 25.6         # the brick wall's top, under the cornice
CORNICE = 26.8
ATTIC = 28.3        # the first step of the attic
TOP = 29.8          # the second
FRONT = -3.6        # the front wall
BACK = 16.6         # the main block's back
W0, W1 = -52.2, 26.5


def draw(h):
    s = h.site(52.4)
    part = h.part
    museum = s.ring([
        (-7.2, 16.6), (-7.1, 24.6), (-3.5, 24.6), (-3.5, 48.1), (38.5, 48.1), (38.6, -29.4), (33.1, -29.5),
        (31.8, -32.0), (29.5, -34.2), (27.1, -35.2), (24.8, -35.5), (22.5, -35.1), (19.6, -33.4), (17.2, -30.0),
        (18.0, -29.5), (1.8, -29.5), (1.7, -23.1), (-26.5, -23.1), (-26.5, -29.5), (-41.2, -29.5), (-41.1, -19.4),
        (-44.8, -19.3), (-44.8, -16.1), (-48.2, -16.0), (-49.0, -15.1), (-50.3, -14.7), (-51.5, -15.1), (-52.4, -16.1),
        (-53.3, -16.0), (-55.0, -10.1), (-52.9, -6.5), (-52.2, -3.6), (-52.2, 16.2), (-37.3, 16.2), (-37.3, 16.7)])
    konsthall_front = [(-41.2, -29.5), (-59.2, -29.7), (-59.5, -51.3), (-54.9, -51.4), (-55.1, -59.8), (-41.6, -60.1)]
    konsthall = s.ring([
        (-41.2, -29.5), (-41.1, -19.4), (-44.8, -19.3), (-44.8, -16.1), (-48.1, -16.1), (-49.0, -15.1), (-50.3, -14.7),
        (-51.6, -15.1), (-52.4, -16.0), (-55.6, -16.0), (-55.7, -17.5), (-68.3, -17.3), (-68.3, -16.0), (-75.0, -15.9),
        (-74.9, -13.7), (-76.9, -13.7), (-76.9, -15.8), (-81.0, -15.8), (-81.1, -28.9), (-68.5, -29.1), (-68.4, -29.6),
        (-66.7, -29.6), (-66.7, -32.6), (-68.9, -32.6), (-69.0, -38.6), (-60.0, -38.7), (-59.9, -32.7), (-63.7, -32.6),
        (-63.7, -29.6), (-59.2, -29.7), (-59.5, -51.3), (-54.9, -51.4), (-55.1, -59.8), (-41.6, -60.1)])
    p = []

    # The terrace over the entrance hall, from the front of the forecourt back to the loggias, and round the west end.
    p.append(part(s.ring([(-41.2, -23.1), (18.0, -23.1), (18.0, -29.5), (38.6, -29.4), (38.5, -3.4), (W0, FRONT),
                          (-52.9, -6.5), (-55.0, -10.1), (-53.3, -16.0), (-48.2, -16.0), (-44.8, -16.1),
                          (-44.8, -19.3), (-41.1, -19.4)]), 0, TERRACE))
    # The round end of the terrace at the north-east corner.
    p.append(part(s.ring([(33.1, -29.4), (31.8, -32.0), (29.5, -34.2), (27.1, -35.2), (24.8, -35.5), (22.5, -35.1),
                          (19.6, -33.4), (17.6, -30.5), (18.0, -29.4)]), 0, TERRACE))
    # The two stairs that rise sideways from the forecourt to the terrace, outward from the entrance.
    for a_in, a_out in ((-26.5, -41.2), (1.8, 18.0)):
        step = (a_out - a_in) / 4
        for i in range(4):
            a0, a1 = sorted((a_in + i * step, a_in + (i + 1) * step))
            p.append(part(s.box(a0, a1, -29.5, -23.1), 0, round(TERRACE * (i + 1) / 4, 2)))
    # The low strip along the north-east side, from the terrace back to the 1968 wing's corner.
    p.append(part(s.box(26.4, 38.5, -3.4, 48.1), 0, 6.0))

    # The main block: the brick body behind the loggias, its back wall and ends to the cornice.
    p.append(part(s.box(W0, W1, 0.0, BACK), TERRACE, WALL))
    # The front wall, 3.6 m deep: solid at both ends, seven piers between the arches, the wall over them.
    arch_w, pitch, mid = 4.0, 7.0, (W0 + W1) / 2
    centres = [mid + pitch * (i - 3) for i in range(7)]
    edges = [W0] + [x for c in centres for x in (c - arch_w / 2, c + arch_w / 2)] + [W1]
    for a0, a1 in zip(edges[0::2], edges[1::2]):
        p.append(part(s.box(a0, a1, FRONT, 0.0), TERRACE, WALL))
    p.append(part(s.box(W0, W1, FRONT, 0.0), 19.0, WALL))
    # The round heads of the arches, as a narrower step under the wall over them.
    for c in centres:
        p.append(part(s.box(c - arch_w / 2, c - 0.9, FRONT, 0.0), 17.6, 19.0))
        p.append(part(s.box(c + 0.9, c + arch_w / 2, FRONT, 0.0), 17.6, 19.0))
    # The cornice, standing out from the walls, and the attic in two steps.
    p.append(part(s.box(W0 - 0.7, W1 + 0.7, FRONT - 0.7, BACK + 0.7), WALL, CORNICE))
    p.append(part(s.box(W0, W1, FRONT, BACK), CORNICE, ATTIC))
    p.append(part(s.box(W0 + 0.7, W1 - 0.7, FRONT + 0.7, BACK - 0.7), ATTIC, TOP))
    # The roof lights along the flat roof.
    p.append(part(s.box(-47.0, 21.0, 2.0, 6.5), TOP, TOP + 0.8, 0.8, 'hipped'))

    # The 1968 wing behind: three levels of galleries under five glazed ridges that run back from the main block.
    p.append(part(s.ring([(-7.2, BACK), (-7.1, 24.6), (-3.5, 24.6), (-3.5, 48.1), (26.4, 48.0), (26.5, BACK)]), 0, 14.0))
    ridge = (26.4 + 7.2) / 5
    for i in range(5):
        a0 = -7.2 + i * ridge
        p.append(part(s.box(a0 + 0.3, a0 + ridge - 0.3, 19.5, 47.2), 14.0, 16.5, 2.5, 'gabled'))

    # Göteborgs Konsthall: the whole block, its front wing on the square, and a glazed lantern over the hall behind.
    p.append(part(konsthall, 0, 17.0))
    p.append(part(s.ring(konsthall_front), 17.0, 18.0))
    p.append(part(s.box(-78.0, -61.0, -35.0, -19.5), 17.0, 18.6, 1.6, 'hipped'))

    return {
        'o': [museum, konsthall],
        'p': p,
        'v': 142,
        'g': [
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '####...####',
        ],
    }
