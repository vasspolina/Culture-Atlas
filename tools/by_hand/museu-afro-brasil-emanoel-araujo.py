"""Museu Afro Brasil Emanoel Araujo, Parque Ibirapuera, Sao Paulo: the Pavilhao Padre Manoel da Nobrega, built as the
Palacio das Nacoes (Oscar Niemeyer and team, for the city's IV Centenary, opened 1954; city hall until 1992; the
museum since 2004).

A long two-storey box, twin of the Palacio dos Estados (now Pavilhao das Culturas Brasileiras) across the lawn: an
upper floor of glass curtain wall and white end walls, cantilevered on raking struts over a glazed ground floor set
back under it, and a flat roof. The marquise, the free-form canopy that links the park's pavilions, joins its
south-east long side near the south-west end, where the main entrance is.
Sources: OpenStreetMap way 27030316 (outline 152.4 by 42.2 m, height 11.68 m, source pmsp) and the marquise,
relation 2738162 (height 5.28 m); photographs on Wikimedia Commons: Werner Haberkorn's "Vista parcial do Palacio das
Nacoes" (the long side, 1950s) and "Vista aerea do Parque do Ibirapuera 1" (both twins and the marquise from the
air: the canopy meets this building's near long side close to its end), "Facade of Museu Afro Brasil.jpg" (the
south-west end today, with the canopy beyond the corner) and "Museu Afro-Brasil - Fachada Principal.jpg". The
11,000 m2 floor area (EcuRed) fits two floors on this footprint.
Published: footprint and overall height (OpenStreetMap). Estimated from the photographs: the ground floor 4.4 m, set
back about 4 m under the long sides and 1.5 m under the ends; the upper floor slab edge from 4.4 to 5.2 m; the
curtain wall set 0.4 m inside the slab edge; the roof slab from 11.0 m to 11.68 m; the canopy 1 m thick with its top
at 5.28 m. The canopy is drawn only where it meets the building, as its first 12 m.
`along` runs north-east (bearing 50.8) down the length of the building from its south corner; `out` runs
south-east, away from the building: the south-east facade is at out = 0 and the north-west one at out = -42.15.
The canopy leaves the south-east facade between along = 32.3 and 42.2 (OpenStreetMap).
"""


def draw(h):
    s = h.site(50.76, -23.584475, -46.659642)
    part = h.part
    L, W = 152.45, 42.15
    p = []
    # The glazed ground floor, set back under the upper floor.
    p.append(part(s.box(1.5, L - 1.5, -W + 4.0, -4.0), 0, 4.4))
    # The raking struts under the long sides, each in two steps from the glass out to the slab edge (estimated: one
    # every 19 m), and the round columns under the ends (three each, as in the photograph of the south-west end).
    for a in [9.5 + 19.0 * i for i in range(8)]:
        for face, sign in ((0.0, 1), (-W, -1)):
            p.append(part(s.box(a - 0.3, a + 0.3, *sorted((face - sign * 4.0, face - sign * 2.4))), 0, 2.6))
            p.append(part(s.box(a - 0.3, a + 0.3, *sorted((face - sign * 2.6, face - sign * 0.9))), 2.4, 4.4))
    for a in (0.9, L - 0.9):
        for o_ in (-W * 0.25, -W * 0.5, -W * 0.75):
            p.append(part(s.circle(a, o_, 0.45, 12), 0, 4.4))
    # The upper floor: the slab edge, the curtain wall just inside it, and the roof slab over it.
    p.append(part(s.box(0, L, -W, 0), 4.4, 5.2))
    p.append(part(s.box(0.4, L - 0.4, -W + 0.4, -0.4), 5.2, 11.0))
    p.append(part(s.box(0, L, -W, 0), 11.0, 11.68))
    # The marquise where it meets the south-east side, widening as it leaves (OpenStreetMap's edges).
    p.append(part(s.ring([(32.3, 0), (42.2, 0), (42.5, 12.0), (31.0, 12.0)]), 4.28, 5.28))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = s.box(0, L, -W, 0)
    # Its mark: the long glass upper floor over the set-back ground floor and its struts.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#.......#.',
            '.#.#.#.#.#.',
            '###########']
    # From the south across the entrance forecourt: the south-east side with the canopy, and the south-west end.
    return {'o': [o], 'p': p, 'v': 350, 'g': mark}
