"""OGR Torino, Turin: the H-shaped hall of the Officine Grandi Riparazioni, the railway repair works of the Strade Ferrate
dell'Alta Italia (built 1885 to 1895; closed in the early 1990s; restored for Fondazione CRT and opened as OGR in 2017,
the south wing, OGR Tech, in 2019 to 2020).

Two long brick wings, each about 184 m by 51 m, joined across the middle by a lower transverse wing (the Snodo), so that
they enclose a west court and an east court opening onto Corso Castelfidardo. Each wing is three parallel naves under
long pitched roofs: two outer naves and a lower middle one, whose gabled head stands forward of the ends (at both ends
of the south wing, at the east end of the north wing). The north wing (OGR Cult, the former Officine Nord) holds the
Binari to the west, the Duomo, and the Sala Fucine to the east; in it the Duomo rises as a tall block over the middle
nave. The south wing (OGR Tech, the former Officine Sud) has a long glazed lantern along its middle nave.

OpenStreetMap outlines the H well (way 108444147, with its middle naves and the court lean-to as parts) but stands it at
6.4 m. The outline here follows it, squared off. Sources: the Italian Wikipedia article (an H of about 20,000 m2 and
16 m high; Officine Nord and Sud about 9,000 m2 each, which the outline matches); the OGR site (the Duomo hall 19 m
high); photographs on Wikimedia Commons (the east court looking west at the Snodo, with the green-painted lean-to on the
south wing and the brick naves above it; the end gables with their oculi; an early photograph of the works); and Esri
satellite imagery for the roofs: the pitched outer naves, the lower skylit middle naves (shadowed by the outer ones),
the Duomo block and a smaller roof monitor beside it, the two pitched roofs of the Snodo running across, and the
south wing's lantern. Published: the 16 m height (taken as the outer ridges) and the Duomo's 19 m (inside; its roof is
put at 21 m, which agrees with its shadow). Estimated: the eaves (12 m outer, 10 m middle), the middle ridges (13.5 m),
the Snodo (8 m eaves, 11 m ridges), the lean-to (6 m) and the lantern.

`along` runs east-south-east (bearing 116.3) along the wings, from the west ends (along = 0) to the east ends on
Corso Castelfidardo (along = 183.5); `out` runs south-south-west across them: the south wing lies between out = 0
and -51.6, the north wing between -89.8 and -140.1, the Snodo between along = 55.5 and 95.5. The frame's origin is
the south wing's south-west corner.
"""


def draw(h):
    s = h.site(116.3, 45.06635, 7.658389)
    part = h.part
    outline = s.ring([(0.5, -140.1), (0.4, -90.4), (55.5, -89.8), (55.3, -51.6), (0, -51.6), (0, -35.4), (-8.4, -35.4),
                      (-8.4, -17.6), (0, -17.6), (0, 0), (183.5, 0), (183.5, -17.6), (191.3, -17.6), (191.3, -35.4),
                      (183.5, -35.4), (183.4, -51.4), (171.4, -51.4), (171.3, -57.5), (95.5, -57.5), (95.5, -89.8),
                      (183.5, -89.8), (183.5, -106.3), (191.3, -106.3), (191.3, -123.8), (183.5, -123.8),
                      (183.4, -140.1)])
    p = []
    # The outer naves of both wings: 12 m to the eaves, ridges at 16 m.
    for o0, o1 in ((0, -17.6), (-35.4, -51.6), (-89.8, -106.3), (-123.8, -140.1)):
        a0 = 0.5 if o0 < -100 else 0
        p.append(part(s.box(a0, 183.5, o0, o1), 0, 16.0, 4.0, 'gabled'))
    # The middle naves, lower, their heads standing forward of the ends.
    p.append(part(s.box(-8.4, 191.3, -17.6, -35.4), 0, 13.5, 3.5, 'gabled'))
    p.append(part(s.box(0.3, 191.3, -106.3, -123.8), 0, 13.5, 3.5, 'gabled'))
    # The south wing's long glazed lantern along its middle nave.
    p.append(part(s.box(5, 178, -23.5, -29.5), 12.5, 15.0, 1.2, 'gabled'))
    # The Duomo: the tall block over the north wing's middle nave, and the roof monitor on the nave beside it.
    p.append(part(s.box(49.0, 72.0, -104.0, -123.5), 0, 21.0, 3.0, 'gabled'))
    p.append(part(s.box(60.0, 89.0, -95.0, -102.0), 14.0, 17.0, 1.5, 'gabled'))
    # The Snodo, across the middle: two pitched roofs running from wing to wing.
    p.append(part(s.box(55.4, 75.5, -51.6, -89.8), 0, 11.0, 3.0, 'gabled'))
    p.append(part(s.box(75.5, 95.5, -51.6, -89.8), 0, 11.0, 3.0, 'gabled'))
    # The single-storey lean-to along the south wing's side of the east court.
    p.append(part(s.box(95.5, 171.4, -51.4, -57.5), 0, 6.0))
    # Its mark: the end of a wing, two tall gables and the lower middle one, over two tiers of arched windows.
    mark = ['.##.....##.',
            '####...####',
            '####.#.####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Corso Castelfidardo, looking west-north-west into the east court, the wings' heads on either side.
    return {'o': [outline], 'p': p, 'v': 296, 'g': mark}
