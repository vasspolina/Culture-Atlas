"""Oficina del Historiador de la Ciudad de La Habana: the record is the Office itself, an organisation; the building drawn
is its seat, the Palacio del Conde de Lombillo, Empedrado 151, on the north-east corner of the Plaza de la Catedral,
Old Havana. A colonial stone house of the seventeenth and eighteenth centuries (remodelled 1872) with three fronts: an
arcaded front on the plaza, the main front on Empedrado and a third on Mercaderes, ranged round a galleried patio.
The Office was first housed in the Palacio de los Capitanes Generales (1938, now the Museo de la Ciudad, drawn by its
own record), moved here in 1947 under Emilio Roig de Leuchsenring, went back to the Capitanes Generales palace, and
after restoration made this palace its seat again (EcuRed, "Palacio de Lombillo"); it also holds the Master Plan
offices and the Opus Habana editorial room. Nothing else in tools/by_hand draws this house.

Sources: EcuRed (Palacio de Lombillo; Oficina del Historiador); cubadecentel.com (Empedrado 151, three fronts, patio,
roof terrace) and its photographs: the plaza front, a stone arcade of five round arches on columns under one storey of
tall balconied windows and a tiled eave, lower than the Palacio del Marques de Arcos to its south, with a small white
roof pavilion behind; the yellow Empedrado front of two storeys with a long balcony under a blue wooden eave; the
patio with two galleried storeys and a terrace balustrade above. OpenStreetMap does not map the house (its "Casa de
Lombillo" node sits in the gap between the cathedral block and way 39328028, the Arcos palace); the footprint is
traced from Esri aerial imagery, which shows tiled ranges on all four sides, a small patio south of centre and a white
flat structure beside it to the east, and is bounded by the plaza, Empedrado, Mercaderes and the Arcos palace.
Published: the address, the three fronts, the patio, the roof terrace. Measured from the imagery: the four corners
(plaza front about 22 m, Empedrado front about 29 m, Mercaderes front about 23 m, the party wall with Arcos about 37
m), the patio and the roof structure. Estimated from the photographs: the eaves at 11 m, the arcade 5.8 m high and
4 m deep, roofs 2.2 m high, the roof pavilion 3.5 m above the terrace.
`along` runs north up the plaza front (bearing 2.6) from its south-west corner at the Arcos palace, `out` east into the
house. The quadrilateral is handled in (u, v): u from the plaza (0) to Mercaderes (1), v from the Arcos wall (0) to
Empedrado (1). The record's pin (23.137, -82.353) is a rounded point about 460 m south-west, in the old city; the house
is at about 23.14104, -82.35133.
"""

SW, NW, NE, SE = (0.0, 0.0), (22.2, 0.2), (30.3, 28.5), (8.4, 35.8)


def at(u, v):
    a = (1 - u) * (1 - v) * SW[0] + (1 - u) * v * NW[0] + u * v * NE[0] + u * (1 - v) * SE[0]
    o = (1 - u) * (1 - v) * SW[1] + (1 - u) * v * NW[1] + u * v * NE[1] + u * (1 - v) * SE[1]
    return (a, o)


def draw(h):
    s = h.site(2.6, 23.1409112, -82.3514938)
    part = h.part

    def q(u0, u1, v0, v1):
        return s.ring([at(u0, v0), at(u0, v1), at(u1, v1), at(u1, v0)])

    p = []
    # The plaza range: the upper storey carried over the arcade, hipped tile roof; the rooms behind the arcade.
    p.append(part(q(0.0, 0.33, 0.0, 1.0), 5.8, 11.0, 2.2, 'hipped'))
    p.append(part(q(0.11, 0.33, 0.0, 1.0), 0, 5.8))
    # The arcade: six piers make five arches along the plaza.
    for i in range(6):
        v = 0.005 + i * 0.198
        p.append(part(q(0.0, 0.03, v, v + 0.035), 0, 5.8))
    # The Empedrado range (the main front), the Mercaderes range and the range against the Arcos palace.
    p.append(part(q(0.33, 1.0, 0.62, 1.0), 0, 11.0, 2.2, 'hipped'))
    p.append(part(q(0.8, 1.0, 0.0, 0.62), 0, 11.0, 2.2, 'hipped'))
    p.append(part(q(0.33, 0.8, 0.0, 0.26), 0, 10.5, 2.0, 'hipped'))
    # Round the patio (u 0.33 to 0.6, v 0.26 to 0.5): a low gallery range to the north, the flat roof terrace to the
    # east with the white pavilion on it.
    p.append(part(q(0.33, 0.6, 0.5, 0.62), 0, 9.0))
    p.append(part(q(0.6, 0.8, 0.26, 0.62), 0, 10.5))
    p.append(part(q(0.6, 0.74, 0.3, 0.46), 10.5, 14.0))
    # The ground it covers.
    o = s.ring([SW, NW, NE, SE])
    # Its mark: the plaza front, tiled eave over balconied windows, five arches on columns below.
    mark = ['...........',
            '.......##..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the plaza, looking east-north-east at the arcade.
    return {'o': [o], 'p': p, 'v': 70, 'g': mark}
