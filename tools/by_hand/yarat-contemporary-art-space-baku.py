"""YARAT Contemporary Art Space, Bayil, on the Baku Bulvar (Neftchilar Avenue), Baku.

YARAT is an organisation (founded 2011 by Aida Mahmudova); by the organisation rule it is drawn as the building it has
to itself and opened in March 2015: a Soviet-era naval building on the seafront (a maintenance base for navy ships in
the 1960s), converted to about 2,000 m2 of galleries on two floors. It is the westernmost of three like halls in a row
on the Bulvar; the easternmost is the Museum of Art (Rengkarliq Muzeyi), the middle one a restaurant. Not drawn here.
The hall is a plain rendered box with a gabled roof whose ridge runs from the avenue to the sea; its gable end towards
the sea is masked by a classical front of six window bays in three tiers, a cornice band and a stepped parapet.

Sources: OpenStreetMap node 4370535798 'YARAT Contemporary Art Center' (wikidata Q107648928), lying on way 358729465
(2 levels), whose outline is taken as right; Esri World Imagery (the long gabled roof, a dark glazed strip along the
east side, and a full-width shadow north of the avenue end); the Commons photograph 'YARAT Contemporary Art Space.jpg'
(the sea front, seen from the promenade). Wikipedia: about 2,000 m2 on two floors, opened 24 March 2015.
Published: the outline (OSM, 21.5 by 48.4 m) and the two floors. Estimated from the photograph (door height as scale):
the cornice at about 14.2 m, the parapet steps at 15.3, 16.4, 17.4 and 18.4 m; the roof ridge at 17 m; the glazed strip
(5 m wide, 4.5 m high). The avenue end is given the same stepped parapet, from the shape of its shadow; no
photograph of that end was seen.

`along` runs ENE (bearing 68) across the sea front, from its west corner (0) to its east corner (21.5); `out` runs
SSE, towards the sea, so the hall lies from out -48.4 (avenue end) to 0 (sea front). The front faces SSE, so the
camera looks along 338.
"""


def draw(h):
    s = h.site(68.19, 40.3391045, 49.8374923)
    W, L = 21.51, 48.43
    t = 0.6                     # parapet wall thickness
    eave, ridge = 14.2, 17.0
    p = [
        h.part(s.box(0, W, -L, 0), 0, eave),                            # the hall
        h.part(s.box(t, W - t, -L + t, -t), eave, ridge, ridge - eave, 'gabled'),   # its roof, ridge along out
        h.part(s.box(-0.2, W + 0.2, -0.25, 0.25), 13.4, 14.4),          # cornice band on the sea front
        h.part(s.box(W, W + 5.0, -L + 2.0, -2.0), 0, 4.5),               # low glazed strip along the east side
    ]
    # stepped parapets masking both gable ends: (from, to across the front, top)
    steps = [(0, W, 15.3), (2.25, W - 2.25, 16.4), (4.25, W - 4.25, 17.4), (6.0, W - 6.0, 18.4)]
    lo = eave
    for a0, a1, top in steps:
        p.append(h.part(s.box(a0, a1, -t, 0), lo, top))                 # sea front
        p.append(h.part(s.box(a0, a1, -L, -L + t), lo, top))            # avenue end
        lo = top
    o = [s.box(0, W, -L, 0), s.box(W, W + 5.0, -L + 2.0, -2.0)]
    g = [
        '....###....',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
    ]
    return {'o': o, 'p': p, 'v': 338, 'g': g}
