"""Colosseum (Amphitheatrum Flavium), Rome, the monument the Parco archeologico del Colosseo is named for and seated in
(begun under Vespasian about AD 72, opened under Titus AD 80; buttresses Raffaele Stern 1807 and Giuseppe Valadier 1820s).

The record is the park, an institution that runs the Colosseum, the Forum, the Palatine and the Domus Aurea; its address
is the Colosseum and its pin falls on the amphitheatre's north rim, so the amphitheatre is drawn. OpenStreetMap maps it
(relation 1834818) as a stack of 12, 24, 36 and 48.5 m rings with many small 15 m pieces; its outline is about 172 m
by 142 m, short of the published size, and it is drawn here from published dimensions instead, centred where that
outline is centred. Published (Wikipedia): the oval 189 m by 156 m, the outer wall 48 m high, the arena 87 m by 55 m, 80
bays round the perimeter; the north side of the outer wall stands, closed at each end by a 19th-century brick wedge, and
the rest of the present exterior is the original inner ring. The surviving stretch is taken as the 32 bays numbered
XXIII to LIV on the arches, centred on the north entrance. Estimated from photographs (the view from the Via Sacra past
the Valadier buttress, Wikimedia Commons "Colosseo 2020.jpg" and "Colosseum in Rome, Italy - April 2007.jpg", and
aerial imagery): the inner ring on the south at about 30 m, the galleries behind the north wall at 37 m, the stepped
cavea falling to the podium at about 5 m, the buttresses' steps. The bearing of the long axis, 110 degrees, is fitted to
the OpenStreetMap outline. `along` runs down the long axis from the Forum end (west-north-west) to the Via Labicana end
(east-south-east); `out` runs square to it, positive to the south-south-west (the Palatine side), negative to the north.
Angles below are parametric on the oval: 0 at the east end, 90 south, -90 north, 180 west.
"""
import math

A, B = 94.5, 78.0            # the outer oval's half-axes
ARENA = 51.0                 # how far in from the outer face the arena begins (94.5 - 43.5, 78 - 27.5)


def draw(h):
    s = h.site(110.0, 41.890267, 12.492345)
    part = h.part

    def pt(d, t):
        r = math.radians(t)
        return ((A - d) * math.cos(r), (B - d) * math.sin(r))

    def band(d0, d1, t0, t1, n=None):
        """A piece of the oval between d0 and d1 metres in from the outer face, from angle t0 to t1."""
        n = n or max(4, int(abs(t1 - t0) / 5))
        ts = [t0 + (t1 - t0) * i / n for i in range(n + 1)]
        return s.ring([pt(d0, t) for t in ts] + [pt(d1, t) for t in reversed(ts)])

    def ring_all(d0, d1, base, top):
        for t0 in (-180, -90, 0, 90):
            p.append(part(band(d0, d1, t0, t0 + 90), base, top))

    # Where the outer wall stands: 32 of the 80 bays, centred on the north entrance (angle -90), measured along the rim.
    ts = [i / 10 for i in range(-1800, 1801)]
    seg = [math.hypot(A * math.sin(math.radians(t)), B * math.cos(math.radians(t))) * math.radians(0.1) for t in ts]
    perim = sum(seg)
    half = perim * 32 / 80 / 2
    t, run = -90.0, 0.0
    while run < half:
        t -= 0.1
        run += math.hypot(A * math.sin(math.radians(t)), B * math.cos(math.radians(t))) * math.radians(0.1)
    tw = round(t, 1)          # the west end, where Valadier's buttress closes the wall
    te = round(-180 - tw, 1)  # the east end, Stern's buttress
    bay = 360 / 80 * 1.15     # about one bay, in degrees, near the ends

    p = []
    # The north side: the four-storey outer wall to the attic's top, 48 m, and the galleries behind it.
    p.append(part(band(0, 2.6, tw, te), 0, 48.0))
    p.append(part(band(2.6, 12, tw, te), 0, 37.0))
    # Valadier's buttress at the west end: the arcade carried on in brick, stepping down to the inner ring.
    p.append(part(band(0, 12, tw - bay, tw), 0, 37.0))
    p.append(part(band(0, 7, tw - 2 * bay, tw - bay), 0, 31.0))
    # Stern's buttress at the east end: a brick wedge sloping down in steps.
    p.append(part(band(0, 12, te, te + bay * 0.7), 0, 42.0))
    p.append(part(band(0, 9, te + bay * 0.7, te + bay * 1.4), 0, 33.0))
    p.append(part(band(0, 6, te + bay * 1.4, te + bay * 2.1), 0, 22.0))
    # The rest of the round, where the outer ring fell in 1349: its paved ground, the inner ring standing to about
    # 30 m as the present outer face, and the vaults behind it lower.
    south = (te, tw + 360)
    step = (south[1] - south[0]) / 4
    for i in range(4):
        a0, a1 = south[0] + step * i, south[0] + step * (i + 1)
        p.append(part(band(0, 6, a0, a1), 0, 0.8))
        p.append(part(band(6, 11, a0, a1), 0, 30.0))
        p.append(part(band(11, 20, a0, a1), 0, 25.0))
    p.append(part(band(12, 20, tw, te), 0, 30.0))
    # The cavea: the ruined tiers of vaults falling in steps to the podium round the arena, all the way round.
    for d0, d1, top in ((20, 28, 20.0), (28, 36, 15.0), (36, 44, 10.0), (44, ARENA, 5.0)):
        ring_all(d0, d1, 0, top)
    # The arena itself is the open hypogeum below ground: nothing stands in it.

    # The ground the amphitheatre covers: the whole oval at its published size.
    o = s.ring([pt(0, t) for t in range(-180, 180, 5)])
    # Its mark: the view past the Valadier buttress, the full-height north wall on the left, the lower inner ring
    # running off to the right.
    mark = ['##.........',
            '####.......',
            '#.#.#......',
            '#####......',
            '#.#.#.####.',
            '##########.',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The camera stands on the Via Sacra by the Arch of Titus and looks east-south-east at the west end.
    return {'o': [o], 'p': p, 'v': 115, 'g': mark}
