"""DrikPath Bhobon, 16 Sukrabad, Panthapath, Dhaka: Drik's building, one of the last designs of Bashirul Haq.

A bare concrete tower with nearly blank sides. The north and south fronts are cut back in the middle between solid
corners, with a band of windows on each floor, a double-height studio near the top and an open terrace over it. The
stairs and tanks stand above the roof at the north-west; the south-east corner stops a floor lower, as a terrace.

Measured: the footprint, 22 by 17 m, off a dated satellite image (Esri Wayback release 1049, January 2021). It was
matched to the photographs by its neighbours: the taller tower to the east, the five-storey house to the west and
Panthapath to the south. OpenStreetMap still maps the small houses that stood here before.
Estimated: the heights, from the floors counted in Shahidul Alam's photographs of the north and east faces (Flickr,
2020) at 3.3 m each. The south front is drawn from one steep view; the west side was not seen.

`along` runs east, `out` runs south, from the record's pin, which stands on the north edge of the building.
"""

def draw(h):
    s = h.site(91)
    W, E, N, S = -9.5, 12.7, -3.5, 13.2
    a0, a1 = -2.2, 7.3                  # the recess, between the solid corners
    F, top = 3.3, 34
    foot = s.box(W, E, N, S)
    p = [
        h.part(s.box(W, a0, N, S), 0, top),                       # west side, solid
        h.part(s.box(a1, E, N, 6.8), 0, top),                     # east side, solid
        h.part(s.box(a1, E, 6.8, S), 0, top - F),                 # its south end stops at the terrace
        h.part(s.box(a0, a1, N + 1.3, S - 1.3), 0, top - F),      # the glazed middle, set back
        h.part(s.box(a0, a1, N + 4.5, 6.8), top - F, top),        # behind the top terraces
        h.part(s.box(a1 - 2, a1 - 1.2, N, N + 1.3), 0, top),      # the pier that runs up the north recess
    ]
    # spandrels between the bands of windows, both fronts; none across the double-height studio
    for f in range(1, 10):
        if f == 8:
            continue
        z = f * F
        for o0, o1 in ((N + .3, N + 1.3), (S - 1.3, S - .3)):
            p.append(h.part(s.box(a0, a1, o0, o1), z + (.2 if f == 9 else 0), z + 1.3))
    # parapets
    for b in ((W, a0, N, N + .3), (a1, E, N, N + .3), (W, W + .3, N, S), (E - .3, E, N, 6.8), (W, a0, S - .3, S), (a0, a1, N, N + .3)):
        p.append(h.part(s.box(*b), top if b[0] != a0 else top - .3, top + 1.1))
    p.append(h.part(s.box(a1, E, S - .3, S), top - F, top - F + 1.1))
    p.append(h.part(s.box(E - .3, E, 6.8, S), top - F, top - F + 1.1))
    # on the roof: the stairs and tanks, the lean-to in front of them, the solar canopy
    p.append(h.part(s.box(W + .8, a0 - .2, N + 3.4, N + 9), top, top + 5.4))
    p.append(h.part(s.box(W + .8, a0 - .2, N + .5, N + 3.4), top + 3, top + 3.2))
    p.append(h.part(s.box(1.6, 11.6, N + 1.5, N + 5.5), top + 2.7, top + 2.9))
    for a in (1.8, 6.6, 11.4):
        for c in (N + 1.7, N + 5.3):
            p.append(h.part(s.box(a - .1, a + .1, c - .1, c + .1), top, top + 2.7))
    return {'o': [foot], 'p': p, 'v': 181, 'g': [
        '......###..',
        '.########..',
        '.##...###..',
        '.##...###..',
        '.##.#.###..',
        '.########..',
        '.##...###..',
        '.########..',
        '.##...###..',
        '.########..',
        '.##...###..']}
