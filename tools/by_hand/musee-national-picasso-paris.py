"""Musee national Picasso-Paris, the Hotel Sale, 5 rue de Thorigny (Jean Boullier de Bourges, 1656 to 1659, for Pierre
Aubert de Fontenay; museum fitted by Roland Simounet, 1985).

From OpenStreetMap's cadastre outline of the hotel (way 57745739, tagged with the architect and the monument number),
the IGN aerial photograph (Geoplateforme orthophoto), and photographs on Wikimedia Commons: the court facade
("Musee Picasso Paris cote cour.jpg", "5 Rue de Thorigny, Paris (01).jpg", "HotelSale CorpsLogis.JPG") and the garden
facade seen square on from the Jardin Leonor-Fini ("Paris. La facade arriere de l'Hotel Sale. 2010-07-25.jpg",
"Musee Picasso Paris cote jardin.jpg"). French Wikipedia describes the court as a slightly oval half-round with low
wings under stone balustrades, the left one a sham.
The corps de logis is double in depth, 40.5 m long and about 20 m deep, as the cadastre outline gives it; on the garden
side two end pavilions two bays wide (7.7 m, published by the outline) stand forward about 3 m under tall hipped roofs
with finials; between them eight bays under a mansard roof with a small pediment. On the court side seven bays, with a
three-bay frontispiece and, at the eaves, the large segmental pediment with the Aubert arms. Estimated from the square-on
garden photograph scaled by the facade's mapped length: cornice 15.5 m (ground, first floor and attic storey), mansard
to about 21.5 m, pavilion roofs to about 23.5 m, chimneys about 24 m. The court wings about 7 m with their balustrades
(estimated against the main facade's storeys). The court's place and size, its rounded street end, the right wing and
the glazed yard and corner house behind it on the rue des Coutures-Saint-Gervais are read off the aerial photograph;
their heights are estimates.
`along` runs north-east along the garden facade from its west corner (the end on the rue de la Perle side) towards the
rue des Coutures-Saint-Gervais; `out` runs south-east from the garden facade through the court to the rue de Thorigny.
The garden facade is at out = 1 (pavilions at -2.2), the court facade at out = 18.7, the court between along 0 and 23.4.
"""
import math


def draw(h):
    s = h.site(42.0, 48.8597978, 2.3619454)
    part = h.part
    p = []
    cornice = 15.5
    # The corps de logis between the pavilions, under its mansard roof.
    p.append(part(s.box(0, 40.5, 1.0, 18.7), 0, 21.5, 6.0, 'mansard'))
    # The garden pavilions at either end, standing forward and rising higher.
    for a0, a1 in ((-0.2, 7.7), (33.0, 40.6)):
        p.append(part(s.box(a0, a1, -2.2, 9.5), 0, 23.5, 8.0, 'hipped'))
    # The pediment on the garden side, in the middle of the eight bays.
    p.append(part(s.box(16.5, 24.0, 0.6, 1.4), cornice, 17.8, 2.3, 'pyramidal'))
    # On the court: the three-bay frontispiece and the great segmental pediment over it, cutting into the roof.
    p.append(part(s.box(8.9, 15.1, 18.5, 19.2), 0, cornice))
    p.append(part(s.box(7.6, 16.4, 18.4, 19.2), cornice, 19.5, 4.0, 'pyramidal'))
    # Chimney stacks, three seen from both sides of the house.
    for a in (9.0, 16.0, 23.0):
        p.append(part(s.box(a - 0.6, a + 0.6, 8.6, 11.0), 20.0, 24.0))
    # The low wings of the court with their balustrades: the sham one on the left, the right one deeper.
    p.append(part(s.box(-1.5, 0, 18.7, 36.0), 0, 7.0))
    p.append(part(s.box(23.4, 29.5, 18.7, 45.0), 0, 7.0))
    # The court's rounded end on the rue de Thorigny, with the gateway: a curved range round a slightly oval half-round.
    ca, co, ra, ro = 11.7, 36.0, 11.7, 11.0
    inner = [(ca + ra * math.cos(math.radians(t)), co + ro * math.sin(math.radians(t))) for t in range(0, 181, 10)]
    outer = [(ca + (ra + 1.8) * math.cos(math.radians(t)), co + (ro + 1.8) * math.sin(math.radians(t))) for t in range(180, -1, -10)]
    p.append(part(s.ring(inner + outer), 0, 7.0))
    # Behind the right wing: the glazed yard (once the stables and kitchens) and the corner house on the two streets.
    p.append(part(s.box(29.5, 40.2, 18.7, 33.0), 0, 8.0))
    p.append(part(s.ring([(29.5, 33.0), (40.2, 33.0), (39.4, 44.3), (29.5, 45.7)]), 0, 13.0, 3.5, 'hipped'))
    # The ground it covers: the house, its wings and street range round the court, the court left open.
    rim = [(ca + (ra + 1.8) * math.cos(math.radians(t)), co + (ro + 1.8) * math.sin(math.radians(t))) for t in range(170, 39, -10)]
    o_out = s.ring([(-0.2, -2.2), (7.7, -2.2), (7.7, 1.0), (33.0, 1.0), (33.0, -2.2), (40.6, -2.2), (40.2, 33.0),
                    (39.4, 44.3), (29.5, 45.7), (23.4, 45.0)] + rim + [(-1.5, 35.0), (-1.5, 18.7), (-0.2, 18.7)])
    court = [(0, 18.7), (23.4, 18.7), (23.4, 36.0)] + [(ca + ra * math.cos(math.radians(t)), co + ro * math.sin(math.radians(t)))
                                                       for t in range(10, 171, 10)] + [(0, 36.0)]
    o_in = s.ring(court)
    # Its mark: the garden front, the two pavilions with their tall roofs and finials, the pediment between them.
    mark = ['.#.......#.',
            '.#.......#.',
            '###.....###',
            '###########',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the court, as the visitor comes in from the rue de Thorigny: the camera looks north-west at the frontispiece.
    return {'o': [o_out, o_in], 'p': p, 'v': 312, 'g': mark}
