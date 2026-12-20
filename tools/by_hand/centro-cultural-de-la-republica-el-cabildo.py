"""Centro Cultural de la Republica "El Cabildo", Avenida Republica, Asuncion: the former Cabildo (town council house),
built from about 1844 under Carlos Antonio Lopez and opened on 14 March 1857, credited to Pascual Urdapilleta (with
Rafael Rios, Manuel Antonio Baez and others, per Spanish Wikipedia); the cultural centre of the National Congress since
2004.

A two-storey Italianate block: on its long front to Avenida Republica and the Plaza de Armas, an open arcade of round
arches on both floors (balustrades upstairs), a cornice with a low triangular pediment carrying the arms over the
middle bays, and behind the parapet a low hipped roof of clay tiles. The newer congressional block hit by the 2020
fire is a separate building and is not drawn.

Sources: the OpenStreetMap outline (way 164810570, named for the centre, Wikidata Q532157), 42.0 by 20.4 m, which
fits the photographs and is used as it is; photographs on Wikimedia Commons ("Antiguo Cabildo Asuncion.jpg", an
oblique night view of the arcades; "El Cabildo (8039902898).jpg", the front across the street; "Asuncion Cabildo.JPG",
the middle bays with the pediment and the tiled roof behind it). No published heights: estimated from the photographs
against the 42 m front, the cornice at 13 m (two storeys of about 6.5 m), the hipped roof rising 3 m above it, the
pediment about 12 m wide and 3.8 m high; nine bays counted on the frontal view, the arcades about 3.5 m deep.

`along` runs south-east (bearing 139) along the arcaded front, from its west corner (along 0) to its south corner
(along 42); `out` runs south-west, towards Avenida Republica, so the front is at out = 0 and the back at out = -20.4.
The camera looks north-east (v = 49) at the arcades. The pin stands on the building.
"""

CORNICE = 13.0
ROOF = 3.0
LOGGIA = 3.5         # depth of the arcades
BAYS = 9


def draw(h):
    s = h.site(139, -25.2796819, -57.6337925)     # the west corner of the front
    part = h.part
    L, D = 42.0, -20.4
    outline = s.box(0, L, D, 0)
    p = []
    # The rooms, behind the arcades, to the cornice.
    p.append(part(s.box(0, L, D, -LOGGIA), 0, CORNICE))
    # The arcades: nine bays of piers running through both floors, the upper floor and its balustrade between them,
    # and the band under the cornice.
    bay = L / BAYS
    for i in range(BAYS + 1):
        a = min(max(i * bay - 0.6, 0), L - 1.2)
        p.append(part(s.box(a, a + 1.2, -LOGGIA, 0), 0, CORNICE - 0.6))
    p.append(part(s.box(0, L, -LOGGIA, 0.3), 6.2, 7.0))
    p.append(part(s.box(0, L, -0.3, 0), 7.0, 8.0))
    p.append(part(s.box(0, L, -LOGGIA, 0.2), CORNICE - 1.6, CORNICE - 0.6))
    # The cornice, projecting a little all round, and the tiled hipped roof set back behind the parapet.
    p.append(part(s.box(-0.3, L + 0.3, D - 0.3, 0.3), CORNICE - 0.6, CORNICE + 0.4))
    p.append(part(s.box(0.6, L - 0.6, D + 0.6, -0.6), CORNICE, CORNICE + ROOF, ROOF, 'hipped'))
    # The pediment over the middle bays, its ridge running back into the roof.
    p.append(part(s.box(L / 2 - 6, L / 2 + 6, -13, 0.3), CORNICE, CORNICE + 3.8, 3.8, 'gabled'))
    return {
        'o': [outline],
        'p': p,
        'v': 49,
        'g': [
            '.....#.....',
            '...#####...',
            '.#########.',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
