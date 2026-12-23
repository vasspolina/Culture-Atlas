"""Pier Arts Centre, Stromness, Orkney.

Three buildings on Victoria Street and the pier behind it: the 18th-century street house (Edward Clouston's), the
long stone store on the pier (Hudson's Bay Company stores, later a cooperage; the gallery Margaret Gardiner opened in
1979), and Reiach and Hall's extension of 2005-07, a gabled shed clad in black patinated zinc with ribbed glass on its
north side, running from the back of the street house to the harbour's edge beside the store. ArchDaily gives
1023 m2 for the whole.

Sources: OpenStreetMap (ways 352691941 and 352691940, the street house and extension; 1033983565, the store),
Reiach and Hall's first-floor plan, long elevation, section and model as published on ArchDaily, and the Commons
photograph "Strom_Pier_Arts_Center_cropped.jpg" taken from the opposite pier (both harbour gables, the zinc one tall
with an off-centre apex, the stone one with its outside stair). The footprints are OpenStreetMap's, squared to the
plan, which agrees with them (store and extension each about 28 m long, extension 7 m wide, store about 5 m, with a
glazed strip between). No heights are published: all are estimated from the photograph, the elevation and the
section, scaled by the store's door and storeys. Store eaves about 4.5 m, ridge about 7 m; extension eaves about 6 m,
ridge about 10.5 m; street house eaves about 6 m, ridge about 9 m. The zinc gable's asymmetry is drawn as a plain gable.

Frame: `along` runs with the pier and the extension, bearing 117.8 (from the street towards the harbour, ESE);
`out` runs square to it, positive to the SSW. The store lies at negative out (north of the extension).
"""


def draw(h):
    s = h.site(117.8)
    P = h.part
    parts = [
        # 2007 extension: black zinc gabled shed, street house to harbour edge
        P(s.box(-9.6, 16.7, -3.5, 3.5), 0, 10.5, 4.5, 'gabled'),
        # glazed strip between extension and store
        P(s.box(-2.0, 13.1, -5.4, -3.5), 0, 3.6),
        # old pier store: harbour end, then the lower range behind
        P(s.box(13.1, 26.3, -10.6, -5.4), 0, 7.2, 2.5, 'gabled'),
        P(s.box(-2.0, 13.1, -10.7, -5.4), 0, 6.6, 2.4, 'gabled'),
        # 18th-century street house along Victoria Street
        P(s.ring([(-18.1, 6.0), (-12.6, -19.0), (-6.0, -17.4), (-10.4, 6.9)]), 0, 9.0, 3.0, 'gabled'),
        # its gable chimney stacks
        P(s.box(-9.9, -8.7, -18.4, -17.2), 8.0, 10.2),
        P(s.box(-14.8, -13.6, 5.2, 6.4), 8.0, 10.2),
    ]
    o = [
        s.ring([(-18.1, 6.0), (-12.6, -19.0), (-6.0, -17.4), (-10.4, 6.9)]),
        s.box(-9.6, 16.7, -3.5, 3.5),
        s.ring([(-2.0, -10.7), (13.1, -10.6), (26.3, -10.6), (26.3, -5.4), (13.1, -5.4), (13.1, -3.5), (-2.0, -3.5)]),
    ]
    g = [
        '..#........',
        '.###.......',
        '#####......',
        '#####...#..',
        '#####..###.',
        '#####.#####',
        '#####.#####',
        '#####.#####',
        '#...#.#####',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 298, 'g': g}
