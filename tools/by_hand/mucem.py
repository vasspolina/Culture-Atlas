"""Mucem, the J4 building, Promenade Robert Laffont, Marseille (Rudy Ricciotti with Roland Carta, 2013).

Sources: the photographs on Wikimedia Commons "Mucem et Cathédrale Sainte-Marie-Majeure de Marseille.jpg" (from across
the harbour mouth to the south: the south-west and south-east faces, both latticed, and the footbridge to Fort
Saint-Jean at roof level), "Cathédrale La Major sur le toit du MUCEM, Marseille.jpg" (the south-east face from the fort,
the lattice running on over the roof) and "Bassin du J4, Marseille.JPG" (the footbridge over the basin); Mucem's own
photographs of the roof terrace under its lattice canopy; the dimensions in the French Wikipedia article (72 m square,
18 m high), e-architect (inner box 52 m square, roof terrace 24 m wide, the canopy on 15 m cantilevers) and bybeton
(lattice on the south and west faces, glass to the north and east). OpenStreetMap's cadastre outline (way 168685674,
height 19) is a square of about 70 by 68 m with one corner rounded; its corners give the place and the bearing, and the
pin stands in its middle. Published: the 72 m square (drawn at the cadastre's 70 by 68), 18 m, the 52 m box, the 15 m
cantilevers. Estimated: the terrace at 15 m, the canopy's depth, its piers' spacing, the footbridge's deck at 15.2 to 17.6 m and how far of
its 115 m is drawn (to the far side of the basin, where it crosses the fort's wall).
`along` runs north-east along the north-west face (bearing 59.6), `out` runs south-east from it, towards the fort; the
building runs from along -35 to 34.6 and from out -34 to 34; along < 0 is the south-west (sea) side.
"""


def draw(h):
    s = h.site(59.6, 43.29673, 5.36103)
    part = h.part
    a0, a1, o0, o1 = -35.0, 34.6, -34.0, 34.0
    ca, co = (a0 + a1) / 2, (o0 + o1) / 2
    p = []
    # The inner box of galleries, 52 m square, its roof the terrace.
    p.append(part(s.box(ca - 26, ca + 26, co - 26, co + 26), 0, 15.0))
    # The skin, to 18 m: the concrete lattice on the south-west and south-east faces, glass on the other two; the ramps
    # climb in the band between it and the box.
    t = 0.6
    p.append(part(s.box(a0, a0 + t, o0, o1), 0, 18.0))            # south-west, lattice
    p.append(part(s.box(a0, a1, o1 - t, o1), 0, 18.0))            # south-east, lattice, towards the fort
    p.append(part(s.box(a1 - t, a1, o0, o1), 0, 18.0))            # north-east, glass
    p.append(part(s.box(a0, a1, o0, o0 + t), 0, 18.0))            # north-west, glass
    # The lattice canopy over the terrace, an L along the two latticed sides on its 15 m cantilevers.
    p.append(part(s.box(a0, a1, o1 - 15, o1), 17.2, 18.0))
    p.append(part(s.box(a0, a0 + 15, o0, o1 - 15), 17.2, 18.0))
    # The canopy's piers on the terrace, along its inner edge (the arched bays in Mucem's photograph of the roof).
    for a in (-12.0, -1.0, 10.0, 21.0, 31.0):
        p.append(part(s.box(a - 0.6, a + 0.6, o1 - 15.6, o1 - 14.4), 15.0, 17.2))
    for o in (-26.0, -15.0, -4.0, 7.0, 18.0):
        p.append(part(s.box(a0 + 14.4, a0 + 15.6, o - 0.6, o + 0.6), 15.0, 17.2))
    # The footbridge from the roof terrace across the basin to Fort Saint-Jean, square to the south-east face.
    p.append(part(s.box(-3.6, -0.6, o1, 97.0), 15.2, 17.6))
    o = s.box(a0, a1, o0, o1)
    # Its mark: the latticed cube with the footbridge leaving its roof.
    mark = ['...........',
            '###########',
            '#.#.#.##...',
            '##.#.#.#...',
            '#.##.#.#...',
            '##.#.#.#...',
            '#.#.##.#...',
            '##.#.#.#...',
            '########...']
    # Seen as from across the harbour mouth: the camera looks north-north-east at the two latticed faces, the bridge right.
    return {'o': [o], 'p': p, 'v': 15, 'g': mark}
