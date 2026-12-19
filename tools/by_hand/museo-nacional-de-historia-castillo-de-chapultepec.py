"""Museo Nacional de Historia, Castillo de Chapultepec, Mexico City (begun 1785 for Viceroy Bernardo de Galvez; Colegio
Militar from 1841, the Caballero Alto tower in the early 1840s; the Alcazar remodelled for Maximilian, 1864 to 1867,
and enlarged under Porfirio Diaz; museum since 1944).

The castle stands on the summit of Chapultepec hill; the hill is not drawn, and 0 here is the level of the esplanade
south of the palace. OpenStreetMap outlines it well (relation 17314437, "Museo Nacional de Historia Castillo de
Chapultepec", no heights) and Esri aerial imagery agrees with that outline to within a metre; the outline is kept as
`o`, and the plan positions below come from it, from the imagery and from the museum plan on Wikimedia Commons
("Planta alta - Castillo de Chapultepec.jpg"). Photographs seen: the drone view from the south over the Alcazar
("Chapultepec castle in Mexico city.jpg"), the central building from the esplanade ("DF castillo Chapultepec.JPG",
"Castillo de Chapultepec 001.jpg") and the Caballero Alto ("Castillo de Chapultepec Torre.jpg").

Two parts: to the west the long central building (the old Colegio Militar, now the history galleries), two storeys
round three patios under white roofs, with a semicircular salon on its north front and the arcaded portico under a
clock on its south front; to the east the Alcazar, two storeys round the raised upper garden, in the middle of which
stands the Caballero Alto, a square tower with a round windowed drum. No height is published: all are estimates from
the photographs (people and doors for scale): the cornice of both buildings about 13.5 m, the garden at the upper floor
(6.5 m), its light iron galleries about 11 m, the Caballero Alto's square base to 13.5 m and its drum to 20.5 m, the
round turret at the south-west corner of the Alcazar about 17.5 m.

`along` runs east-north-east (bearing 69.5) down the long axis, from the west end (along -57) to the Alcazar's east
front (116.7); `out` runs south-south-east, from the north front over the cliff (out -16.2) to the esplanade side.
The origin is the record's pin, which stands on the central building.
"""


def draw(h):
    s = h.site(69.5, 19.42046, -99.18209)
    part = h.part
    p = []

    # The outline, as OpenStreetMap maps it (outer ring of the relation), in along/out.
    outline = [(-57.0, 30.8), (-57.0, -16.2), (2.8, -16.2), (3.6, -18.1), (6.5, -21.1), (12.0, -22.3), (17.2, -21.3),
               (21.5, -18.2), (22.1, -16.2), (76.1, -16.2), (78.5, -19.1), (83.5, -19.2), (85.7, -16.2), (104.4, -16.2),
               (104.4, -11.9), (112.5, -11.9), (115.5, -10.4), (116.7, -7.9), (116.7, 26.8), (105.2, 26.8), (105.2, 37.2),
               (85.4, 37.1), (83.9, 39.7), (78.0, 39.7), (76.3, 37.1), (56.0, 37.1), (56.0, 15.8), (40.1, 15.8),
               (40.1, 22.6), (19.5, 22.6), (19.5, 29.6), (5.7, 29.6), (5.7, 23.6), (-20.5, 23.6), (-20.5, 20.3),
               (-44.2, 20.3), (-44.2, 30.8)]
    o = s.ring(outline)

    # The central building: two storeys to the cornice, with the semicircular salon on its north front.
    wing = [(-57.0, 30.8), (-57.0, -16.2), (2.8, -16.2), (3.6, -18.1), (6.5, -21.1), (12.0, -22.3), (17.2, -21.3),
            (21.5, -18.2), (22.1, -16.2), (56.0, -16.2), (56.0, 15.8), (40.1, 15.8), (40.1, 22.6), (5.7, 22.6),
            (5.7, 23.6), (-20.5, 23.6), (-20.5, 20.3), (-44.2, 20.3), (-44.2, 30.8)]
    p.append(part(s.ring(wing), 0, 13.5))
    # The three patios under their white vaulted roofs, standing a little above the cornice, and the small dome
    # behind the portico.
    for a0, a1, o0, o1 in ((-49.5, -17.5, -5.5, 9.0), (-14.0, 37.0, -5.5, 8.5), (38.5, 55.5, -6.0, 10.5)):
        p.append(part(s.box(a0, a1, o0, o1), 13.5, 16.0, 2.5, 'round'))
    p.append(part(s.box(5.0, 16.0, 11.0, 20.0), 13.5, 16.5, 3.0, 'dome'))
    # The portico on the esplanade: three arches carrying a terrace, and the clock above the cornice.
    p.append(part(s.box(5.7, 19.5, 22.6, 29.6), 0, 8.5))
    p.append(part(s.box(9.6, 15.6, 21.4, 22.6), 13.5, 17.5, 1.5, 'round'))

    # The Alcazar: the ground storey and the hilltop under the upper garden, to the garden's level.
    alc = [(56.0, -16.2), (76.1, -16.2), (78.5, -19.1), (83.5, -19.2), (85.7, -16.2), (104.4, -16.2), (104.4, -11.9),
           (112.5, -11.9), (115.5, -10.4), (116.7, -7.9), (116.7, 26.8), (105.2, 26.8), (105.2, 37.2), (85.4, 37.1),
           (83.9, 39.7), (78.0, 39.7), (76.3, 37.1), (56.0, 37.1)]
    p.append(part(s.ring(alc), 0, 6.5))
    # Its rooms on the upper floor: the east range (the imperial apartments), the north-east corner and the south front.
    p.append(part(s.box(101.4, 116.7, -11.9, 26.8), 6.5, 13.5))
    p.append(part(s.box(91.0, 104.4, -16.2, -10.4), 6.5, 13.5))
    p.append(part(s.box(56.0, 105.2, 31.7, 37.1), 6.5, 13.5))
    p.append(part(s.box(91.0, 101.4, 22.1, 31.7), 6.5, 13.5))
    p.append(part(s.box(78.0, 83.9, 37.1, 39.7), 6.5, 12.0))
    # The light iron galleries round the garden, on its north and west sides, and the stair landing on its south side.
    p.append(part(s.box(56.0, 91.0, -16.2, -10.5), 6.5, 11.0))
    p.append(part(s.box(76.1, 85.7, -19.1, -16.2), 6.5, 11.0))
    p.append(part(s.box(56.0, 61.0, -10.5, 31.7), 6.5, 11.0))
    p.append(part(s.box(76.5, 86.2, 27.0, 31.7), 6.5, 11.0))

    # The Caballero Alto in the garden: a square base with cut corners, its balustraded roof, and the round drum.
    ca, co = 81.1, 10.6
    base = [(ca - 5.2, co - 3.8), (ca - 3.8, co - 5.2), (ca + 3.8, co - 5.2), (ca + 5.2, co - 3.8), (ca + 5.2, co + 3.8),
            (ca + 3.8, co + 5.2), (ca - 3.8, co + 5.2), (ca - 5.2, co + 3.8)]
    p.append(part(s.ring(base), 6.5, 13.5))
    p.append(part(s.circle(ca, co, 3.3, 24), 13.5, 18.0))
    p.append(part(s.circle(ca, co, 3.7, 24), 18.0, 20.5))

    # The round turret at the south-west corner of the Alcazar, and the small one on its south-east corner.
    p.append(part(s.circle(58.3, 34.3, 2.4, 20), 0, 16.5))
    p.append(part(s.circle(58.3, 34.3, 2.8, 20), 16.5, 17.5))
    p.append(part(s.circle(103.0, 34.5, 1.8, 16), 13.5, 16.0))

    # Its mark: the drone view from the south, the long palace with the Caballero Alto rising behind.
    mark = ['.....###...',
            '.....###...',
            '....#####..',
            '#...#####.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from above the esplanade and the south terrace, looking north-north-west at the Alcazar's south front.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
