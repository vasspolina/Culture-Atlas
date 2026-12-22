"""Fundacao Bienal de Sao Paulo: the Pavilhao Ciccillo Matarazzo (Pavilhao da Bienal) in Parque Ibirapuera, Sao Paulo,
where the foundation has its seat and holds the Bienal. Oscar Niemeyer and team, built as the Palacio das Industrias
for the city's IV Centenary (opened 1954); the Bienal's home since its 4th edition, 1957.

A long box of three floors: a glazed ground floor set back under the upper floors, a solid slab edge, two upper floors
faced all round in panels of vertical louvres, and a thin white cornice under the flat roof. On the south-east side,
where cars arrive, the ground floor is set deep under the overhang behind a row of round columns, and a canopy on
V-shaped struts runs out square to the facade across the drive. The park's marquise meets the north-west side
directly opposite it.
Sources: OpenStreetMap way 27030314 (outline 252.6 by 50.1 m with the canopy, height 22.41 m, source pmsp) and the
marquise, relation 2738162 (height 5.28 m); photographs on Wikimedia Commons: Werner Haberkorn's "Vista pontual do
Palacio das Industrias" (the south-east side, overhang, columns and the V-strut canopy, 1950s) and "Vista aerea do
Parque do Ibirapuera 2", "Pavilhao Ciccillo Matarazzo, Marquise 1.JPG" (the canopy and its V struts),
"Entrada do Predio da Bienal Sao Paulo.jpg" (the deep overhang over the drive), "Pavilhao Ciccillo Matarazzo.JPG"
(the louvre panels and cornice), "Pavilhao da Bienal de Sao Paulo visto do MAC-USP.jpg" (the whole length, flat roof),
"Hall do Pavilhao" interiors (the glazed north-west wall of the ground floor).
Published: footprint, canopy plan and overall height (OpenStreetMap); 250 by 50 m and three floors (Fundacao Bienal).
Estimated from the photographs: the ground floor 6.6 m; the slab edge 6.6 to 7.6 m; the louvred floors to 21.2 m; the
cornice and roof slab to 22.41 m; the ground floor set back 7 m on the south-east side, 3 m on the north-west and 2 m
at the ends; columns every 10 m; the canopy slab 4.6 to 5.5 m on two V struts. The marquise is drawn only where it
meets the building, as its first 12 m.
`along` runs north-east (bearing 52.2) down the length of the building from its west corner; `out` runs south-east:
the north-west facade is at out = 0 and the south-east one at out = 50.1. The canopy covers along 79.8 to 91.2 out to
out = 79.5; the marquise leaves the north-west facade between along = 81.2 and 91.7 (OpenStreetMap).
"""


def draw(h):
    s = h.site(52.2, -23.5889806, -46.6557185)
    part = h.part
    L, W = 252.6, 50.1
    p = []
    # The glazed ground floor, set back under the upper floors (deepest on the south-east, entrance side).
    p.append(part(s.box(2.0, L - 2.0, 3.0, W - 7.0), 0, 6.6))
    # The round columns in front of the south-east glass, every 10 m.
    for a in [6.3 + 10.0 * i for i in range(25)]:
        p.append(part(s.circle(a, W - 6.2, 0.5, 12), 0, 6.6))
    # The slab edge, the louvred upper floors and the cornice with the roof slab.
    p.append(part(s.box(0, L, 0, W), 6.6, 7.6))
    p.append(part(s.box(0.3, L - 0.3, 0.3, W - 0.3), 7.6, 21.2))
    p.append(part(s.box(0, L, 0, W), 21.2, 22.41, 0, 'flat'))
    # The canopy on V struts, from under the overhang out across the drive (OpenStreetMap's plan).
    a0, a1, ac = 79.8, 91.2, 85.5
    p.append(part(s.box(a0, a1, W - 7.0, 79.5), 4.6, 5.5))
    for vo in (W + 7.0, W + 21.0):
        # Each V: two legs leaning apart along the canopy, drawn in two steps each.
        for sign in (-1, 1):
            p.append(part(s.box(ac - 0.4, ac + 0.4, vo + sign * 0.6 - 0.4, vo + sign * 0.6 + 0.4), 0, 2.3))
            p.append(part(s.box(ac - 0.4, ac + 0.4, vo + sign * 2.4 - 0.4, vo + sign * 2.4 + 0.4), 2.3, 4.6))
    # The marquise where it meets the north-west side, widening as it leaves.
    p.append(part(s.ring([(81.2, 0), (91.7, 0), (93.2, -12.0), (78.9, -12.0)]), 4.28, 5.28))
    # The ground the building covers, as OpenStreetMap outlines it (with the canopy).
    o = s.ring([(0, 0), (L, 0), (L, W), (91.2, W), (91.2, 79.5), (79.8, 79.5), (79.8, W), (0, W)])
    # Its mark: the long louvred box in its checkered panels over the set-back ground floor and its columns.
    mark = ['###########',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    # From the south-east, across the drive: the entrance side with its overhang, columns and the V-strut canopy.
    return {'o': [o], 'p': p, 'v': 322, 'g': mark}
