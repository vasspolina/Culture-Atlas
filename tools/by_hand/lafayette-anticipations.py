"""Lafayette Anticipations (Fondation d'entreprise Galeries Lafayette), 9 rue du Plâtre, Paris 4e: an industrial
building of 1891 by Samuel Mejot de Dammartin, converted by OMA (Rem Koolhaas), opened March 2018.

The old building is U-shaped round a courtyard. OMA filled the courtyard with a steel-and-glass exhibition tower whose
four platforms move up and down. The courtyard now has a glass roof, and the ground floor is a covered public passage
through to rue Sainte-Croix-de-la-Bretonnerie. The building is known from rue du Plâtre: a stone facade of five bays
with a ground floor of arches, three floors of large iron-framed windows, a deep cornice, and a slate mansard behind it
with an oeil-de-boeuf dormer at each end.

Sources: OpenStreetMap way 1117442401 (the main block, about 20 m on rue du Plâtre, 21.7 m deep on the west and
31.9 m on the east) and the gallery area, way 55865819, which adds the passage strip behind. Photographs seen: Wikimedia
Commons "Lafayette Anticipations Façade de nuit" (Delfino Sisto Legnani and Marco Cappelletti, head-on) and "Façade du
9 rue du Plâtre, bâtiment rénové par Rem Koolhaas et OMA". Also seen: OMA's longitudinal section in four configurations
(ArchDaily, with dimensions marked), OMA's 1:100 model of the old building with the tower (Metalocus), and the Esri
World Imagery aerial.
Published: the tower is 19 m high (the foundation; EOC Engineers say 18 m), its footprint about 100 m² (OMA),
and the section's marked levels are 5 + 6.5 + 6.5 m. The building is five storeys (OMA, EOC) and 2,200 to 2,500 m².
Measured from the scaled section: front range 8.4 m deep, cornice about 15.5 m, mansard ridge about 19.3 m; tower
11.3 m from front to back. Estimated: the tower's width (9 m, so that it covers about 100 m²), and the ranges'
positions and heights. The model and the aerial show a long range down the east side with a mansard like the front's,
a narrow strip on the west against the party wall, and a lower roof behind the courtyard. These are drawn at 16 m.
The passage strip behind, through the neighbours to rue Sainte-Croix-de-la-Bretonnerie, is not drawn.

Frame: h.site(116.4) at the main block's west corner on rue du Plâtre: `along` runs east-south-east along the street
front, `out` runs into the block, toward rue Sainte-Croix-de-la-Bretonnerie, in metres.
"""

LAT, LON = 48.859243, 2.3547342   # west corner of the street front (OpenStreetMap way 1117442401)
BEARING = 116.4

FRONT = 8.4          # front range depth, from the section
COURT = (3.2, 12.2, FRONT, FRONT + 11.3)   # the courtyard, filled by the tower: along 3.2..12.2, out 8.4..19.7
EAVE, RIDGE = 16.0, 19.5
TOWER = 19.0


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    a0, a1, o0, o1 = COURT
    # The main block as OpenStreetMap maps it (along, out); the east side is not quite square to the street.
    block = s.ring([(0, 0), (20.0, 0), (21.2, 31.9), (14.8, 32.2), (14.8, 25.4), (9.8, 25.5), (9.8, 21.8), (0, 21.7)])

    def east(o):   # along of the east wall at depth o
        return 20.0 + 1.2 * o / 31.9

    p = [
        # front range on rue du Plâtre: stone facade to the cornice, curved slate mansard above
        part(s.ring([(0, 0), (20.0, 0), (east(FRONT), FRONT), (0, FRONT)]), 0, RIDGE, RIDGE - EAVE, 'mansard'),
        # the two oeil-de-boeuf dormers that break the cornice at the ends of the facade
        part(s.box(1.2, 3.4, -0.3, 1.2), EAVE, EAVE + 2.6, 1.0, 'round'),
        part(s.box(16.6, 18.8, -0.3, 1.2), EAVE, EAVE + 2.6, 1.0, 'round'),
        # east range, the full depth of the block, with a mansard like the front's
        part(s.ring([(a1, FRONT), (east(FRONT), FRONT), (21.2, 31.9), (14.8, 32.2), (14.8, o1), (a1, o1)]),
             0, RIDGE - 0.5, RIDGE - 0.5 - EAVE, 'mansard'),
        # narrow strip on the west, against the party wall
        part(s.box(0, a0, FRONT, 21.7), 0, EAVE),
        # lower range behind the courtyard, toward the passage
        part(s.ring([(0, o1), (14.8, o1), (14.8, 25.4), (9.8, 25.5), (9.8, 21.8), (0, 21.7)]), 0, EAVE - 1.5),
        # OMA's exhibition tower filling the courtyard, under the glass roof
        part(s.box(a0, a1, o0, o1), 0, TOWER),
    ]
    mark = ['.#.......#.',
            '###########',
            '###########',
            '#.#.....#.#',
            '###########',
            '#.#.....#.#',
            '###########',
            '#.#.....#.#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # The facade faces north-north-east onto rue du Plâtre: the camera looks south-south-west at it.
    return {'o': [block], 'p': p, 'v': 206, 'g': mark}
