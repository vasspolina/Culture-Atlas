"""Faro Santander, Paseo de Pereda 9-12, Santander: Banco Santander's former headquarters, opened as its arts centre
(Fundacion Banco Santander) after David Chipperfield's renovation. Two twin neoclassical blocks on the waterfront,
joined by the monumental arch over Calle Martillo. The western block goes back to the late 18th century, was rebuilt
after the fire of 1880 and remodelled for the bank by Ricardo de Bastida (opened 1923); Javier Gonzalez de Riancho
built its twin on the former numbers 9 and 10 and the arch between them (1958 to 1963). Chipperfield glazed the arch
front and back, so a room bridges the street above the open passage, and added a glass room and terraces on the roof.

Sources: OpenStreetMap way 704768797 ("Faro Santander", wikidata Q5818025), kept as the outline (a rectangle of
73 m by 20.5 m), and its building:parts (wings of 5 to 7 levels, 8 levels at the arch, the arch part from level 3,
the street under it 10.9 m wide); the Spanish Wikipedia article "Edificio Banco de Santander" (history, five floors,
the sculpture on the bay front). Wikimedia Commons photographs in Category:Museo Faro Santander: "20261014 Faro
Santander, Santander, Espana 1/2/3" and "Edificio Banco Santander - Faro Santander 2026" (the south front from the
Paseo: the arch block rising a storey and a half above the wings' cornice, its parapet with statues, the glazed arch
over a passage about one storey high; on each wing a raised bay with a scrolled gable a little past a quarter of the
wing from the arch, and raised corners at the outer ends; low roofs behind the cornices), "20260829 Edificio del
Banco Santander" (from Calle Martillo to the north: the arch block with a glass band along its roof), "Faro Santander
Museum Viewing Terrace" (a stone-walled roof terrace with a grey-clad glazed box, position not identifiable, not drawn).

Published: the plan (mapped), five floors. Every height is an estimate, scaled by people and floor counts in the
photographs: wings 21.5 m to the cornice with a mansard to 25 m; the gable bays 25 m; the outer corners 23.5 m; the
arch block 28 m to its parapet, the arch about 9.5 m wide and the glazed bridge starting about 5.5 m up, the glass room
on its roof to 31 m, set back from the Paseo parapet. The arch block's width (20 m) is taken from the photographs, wider than the mapped 8-level
strips (13.5 m). The inner courts and the rear (north) front were not seen and are drawn solid.

`along` runs east-north-east (bearing 82.3) with the Paseo de Pereda front, from the pin; `out` runs square to it,
towards the bay (south-south-east). The building lies between along -36.5 and 36.5, out -11.5 (the rear) and 9.0
(the Paseo front); Calle Martillo passes under the arch between along -7.4 and 2.1.
"""

OUTLINE = [
    [-3.8038719, 43.4621324], [-3.8035803, 43.4621612], [-3.8035645, 43.4621628], [-3.8034899, 43.4621702],
    [-3.8034303, 43.4621761], [-3.803415, 43.4621776], [-3.8031192, 43.4622069], [-3.8030273, 43.462216],
    [-3.8030175, 43.462217], [-3.8029835, 43.462035], [-3.8029933, 43.462034], [-3.8030851, 43.4620249],
    [-3.8031739, 43.4620161], [-3.8033809, 43.4619956], [-3.8033964, 43.4619941], [-3.8035306, 43.4619808],
    [-3.8035464, 43.4619792], [-3.803838, 43.4619504], [-3.8038785, 43.4619464], [-3.8038802, 43.4619562],
    [-3.8039083, 43.4621061], [-3.8039124, 43.4621284], [-3.8038719, 43.4621324]]

REAR, FRONT = -11.5, 9.0
CORNICE, MANSARD = 21.5, 25.0


def draw(h):
    s = h.site(82.3, 43.4620706, -3.8034459)
    P = h.part
    parts = []
    # the two wings, each to its cornice with a mansard behind it
    for a0, a1 in ((-36.5, -12.5), (7.2, 36.5)):
        parts.append(P(s.box(a0, a1, REAR, FRONT), 0, MANSARD, MANSARD - CORNICE, 'mansard'))
    # the raised bays with scrolled gables on the Paseo front
    for a0, a1 in ((-24.5, -19.0), (15.1, 21.9)):
        parts.append(P(s.box(a0, a1, FRONT - 5, FRONT), 0, 25.0))
    # the raised outer corners
    for a0, a1 in ((-36.5, -31.0), (31.0, 36.5)):
        parts.append(P(s.box(a0, a1, FRONT - 5.5, FRONT), 0, 23.5))
    # the arch block: two piers, the glazed span over Calle Martillo, the glass room on the roof
    parts.append(P(s.box(-12.5, -7.4, REAR, FRONT), 0, 28.0))
    parts.append(P(s.box(2.1, 7.2, REAR, FRONT), 0, 28.0))
    parts.append(P(s.box(-7.4, 2.1, REAR, FRONT), 5.5, 28.0))
    parts.append(P(s.box(-11.0, 5.7, REAR + 1.0, FRONT - 4.0), 28.0, 31.0))
    return {
        'o': [OUTLINE],
        'p': parts,
        # the Paseo de Pereda front faces the bay, south-south-east: the camera looks north-north-west
        'v': 352,
        'g': [
            '...#####...',
            '...#####...',
            '##.#####.##',
            '###########',
            '###########',
            '####...####',
            '####...####',
            '####...####',
        ],
    }
