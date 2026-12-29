"""Museu de Arte Popular da Paraíba, the "Museu dos Três Pandeiros", on the edge of the Açude Velho, Campina Grande
(Oscar Niemeyer; inaugurated December 2012: the record's own sources).

Three round drums of mirror glass like three tambourines, lifted off the ground: two stand on the shore on short white
stems, the third reaches out over the water. A three-armed bridge under a flat white roof joins them, and round each of
the two shore drums a white ramp climbs almost a full turn to it. From six Flickr photographs: one from the air, the
street side, the promenade from both ends, and the bridge.

Mapped by OpenStreetMap and matched to the photograph from the air and a coarse satellite picture: the circles (17.2 m across) and the bridge.
Estimated from the photographs, in proportion to the drums' width and to people: the heights (glass from 3 to 9.5 m,
bridge roof 7.8 m) and the ramps' width, radius and rise. The stems and the haunch under the third drum are
simplified. The paved platform and the glazed stair to the basement are left out.

Coordinates are metres east and north of the point given to h.site; bearings of the ramps are compass bearings.
"""
import math


def draw(h):
    s = h.site(90, -7.224166, -35.878888)
    part = h.part
    ring = lambda pts: s.ring([(e, -n) for e, n in pts])
    disc = lambda c, r: s.circle(c[0], -c[1], r, 36)
    north, west, lake = (8.1, 18.4), (-14.6, 1.4), (10.4, -9.4)
    R = 8.62
    p = []
    # The drums: the shallow underside, the glass, and the thin white rim of the roof.
    for c in (north, west, lake):
        p.append(part(disc(c, 6.2), 2.4, 2.75))
        p.append(part(disc(c, R), 2.75, 3.1))
        p.append(part(disc(c, R - 0.12), 3.1, 9.25))
        p.append(part(disc(c, R), 9.25, 9.5))
    # The stems of the two on the shore.
    for c in (north, west):
        p.append(part(disc(c, 2.7), 0, 2.4))
    # The bridge: its deck with a white parapet, the glass set back, the flat roof.
    arms = [(-3.0, 3.7), (-1.1, 2.9), (0.5, 1.6), (4.3, -3.4), (6.5, -1.7), (8.3, -1.1), (4.9, 4.5), (4.1, 6.4), (3.8, 8.1),
            (3.9, 10.9), (2.4, 12.0), (1.2, 13.3), (0.2, 15.0), (-0.5, 17.6), (-1.5, 16.5), (-7.5, 10.4), (-10.0, 8.6),
            (-8.2, 7.2), (-7.1, 5.7), (-6.4, 4.0), (-6.2, 3.1), (-4.7, 3.5)]
    m = (-0.6, 6.4)
    inner = [(m[0] + (e - m[0]) * 0.88, m[1] + (n - m[1]) * 0.88) for e, n in arms]
    p.append(part(ring(arms), 2.7, 4.5))
    p.append(part(ring(inner), 4.5, 7.1))
    p.append(part(ring(arms), 7.1, 7.8))
    p.append(part(disc((0.6, 5.6), 1.6), 0, 2.7))

    # The ramps: each starts on the ground beside the bridge and turns outward round its drum up to the deck.
    def ramp(c, start, sweep, n=17):
        for i in range(n):
            b = [math.radians(start + sweep * (i + k / 3) / n) for k in range(4)]
            out = [(c[0] + 12.7 * math.sin(x), c[1] + 12.7 * math.cos(x)) for x in b]
            back = [(c[0] + 10.5 * math.sin(x), c[1] + 10.5 * math.cos(x)) for x in reversed(b)]
            top = 0.5 + 3.4 * (i + 0.5) / n
            p.append(part(ring(out + back), round(max(0, top - 1.1), 2), round(top, 2)))
    ramp(north, 252, 300)
    ramp(west, 22, -290)
    o = [ring([(c[0] + R * math.sin(math.radians(10 * i)), c[1] + R * math.cos(math.radians(10 * i))) for i in range(36)]) for c in (north, west, lake)]
    o.append(ring(arms))
    # Its mark: the three tambourines from above, joined in the middle.
    mark = ['.###...###.',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '.#########.',
            '....###....',
            '....###....',
            '...#####...',
            '...#####...',
            '...#####...',
            '....###....']
    return {'o': o, 'p': p, 'v': 96, 'g': mark}
