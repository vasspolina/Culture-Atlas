"""Bundanon Art Museum and the Bridge, Riversdale, Illaroo Road, Shoalhaven (Kerstin Thompson Architects, opened 2022).

From the Bundanon architecture page and its photographs by Rory Gardiner (the bridge's steel trestle and enclosed
suites, the concrete Arrival Hall on the forecourt beside the old weatherboard cottages, the bridge seen side-on across
the gully), the Esri World Imagery aerial and OpenStreetMap's two ways ("Bundanon Museum", "The Bridge").
Published: the Bridge is about 160 m long and 9 m wide (Bundanon, Metalocus, Detail; RIBA gives 165 m) and spans the
gully from ridge to ridge; the gallery (over 500 m2) and the collection store are underground, buried in the
reinstated hill, so they are not drawn. Estimated from the photographs: the suites about 4 m tall under a roof wider
than the deck, the deck raised about 3 m on the trestle (the gully falls much further below it, which a flat map cannot
show), the Arrival Hall about 6.5 m high, 24 m by 14 m. The bridge's line comes from the aerial (it runs 353 degrees,
as OpenStreetMap's way does, which is drawn some 20 m short at its south end); the aerial and OpenStreetMap differ by
about 3 m east-west and the line is set between them.
`along` runs up the bridge from its south end at the forecourt (0) to its north end on the far ridge (159); `out` runs
to the east, toward the forecourt and the cottages. The buried gallery lies west and south of along 0, under the pin.
"""


def draw(h):
    s = h.site(352.9, -34.866337, 150.493184)
    part = h.part
    p = []
    # The Arrival Hall: the concrete block on the forecourt at the bridge's south end.
    p.append(part(s.box(-1, 23, -7, 7), 0, 6.5))
    # The roof: one long slab, wider than the deck, from the hall to the far ridge.
    p.append(part(s.box(18, 159, -5.5, 5.5), 7.0, 7.6))
    # The deck under the open breezeways, and the enclosed runs of studios and suites, with open bays between them.
    p.append(part(s.box(23, 159, -4.5, 4.5), 2.6, 3.0))
    for a0, a1 in ((23, 58), (65, 99), (106, 140), (147, 159)):
        p.append(part(s.box(a0, a1, -4.5, 4.5), 3.0, 7.0))
    # The steel trestle: pairs of legs every 10 m along both edges.
    for a in range(28, 159, 10):
        for o in (-4.0, 4.0):
            p.append(part(s.box(a - 0.35, a + 0.35, o - 0.35, o + 0.35), 0, 2.6))
    o = [s.ring([(-1, -7), (23, -7), (23, -4.5), (159, -4.5), (159, 4.5), (23, 4.5), (23, 7), (-1, 7)])]
    g = ['...........',
         '...........',
         '...........',
         '###########',
         '#.##.##.###',
         '###########',
         '.#.#.#.#.#.',
         '#.#.#.#.#.#',
         '.#.#.#.#.#.',
         '...........',
         '...........']
    return {'o': o, 'p': p, 'v': 262.9, 'g': g}
