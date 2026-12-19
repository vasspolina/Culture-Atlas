"""PHI Foundation for Contemporary Art (formerly DHC/ART, opened 2007), 451 rue Saint-Jean, Old Montreal: the Robert
Hampson & Son building, on the corner of rue Saint-Jean and rue du Saint-Sacrement.

The record gives two addresses, 451 and 465 rue Saint-Jean. 451 is the foundation's own building, where OpenStreetMap
(node 2459903987, "PHI", Wikidata Q138333441) and Wikidata place it. 465 is the Lewis Building (Cunard House, Kenneth G.
Rea, 1912-13), a ten-storey office block on the corner of rue de l'Hôpital, where the foundation has a second gallery on
a floor among offices. It is left out so that the model shows the foundation's own building and not an office tower.
The PHI Contemporary project (Kuehn Malvezzi, Pelletier de Fontenay and Jodoin Lamarre Pratte) stands elsewhere, at rue
Bonsecours and rue Saint-Paul, and is still being built (opening 2029); it is not drawn.

Sources: OpenStreetMap's outline (way 339892578, untagged; the address node for 451 rue Saint-Jean lies on it), and the
photographs on Wikimedia Commons, "Immeuble Robert Hampson & Son 01.jpg" and "08.jpg" (the rue du Saint-Sacrement front),
"02.jpg" (the corner, from the south) and "06.jpg" (the door at number 451 on rue Saint-Jean). Published: four storeys
(guides to DHC/ART), the address. Seen in the photographs: buff brick with a stone ground floor, three arched windows
on rue du Saint-Sacrement and two on rue Saint-Jean, three tall window bays above, a flat roof behind a parapet raised a
little over the middle bays, lower neighbours (455 rue Saint-Jean, 239 rue du Saint-Sacrement) against its other two
sides. Estimated from the photographs: the height, about 18 m to the parapet (a tall ground floor over a half
basement, three storeys of about 3.8 m), the middle parapet about 0.8 m higher.

`along` runs north-east along the rue du Saint-Sacrement front from the corner with rue Saint-Jean (15.7 m); `out` runs
south-east, towards rue du Saint-Sacrement, so the building lies at out 0 to -12.6 (the rue Saint-Jean front).
"""


def draw(h):
    s = h.site(39, 45.5023898, -73.5569628)
    part = h.part
    # The outline as OpenStreetMap maps it (way 339892578), in this frame.
    ring = [(0.0, 0.0), (15.66, 0.02), (15.78, -12.63), (0.25, -12.56)]
    p = [part(s.ring(ring), 0, 18.0)]
    # The parapet raised over the three middle bays of the rue du Saint-Sacrement front.
    p.append(part(s.box(3.0, 12.6, -0.6, 0.0), 18.0, 18.8))
    # Its mark: the rue du Saint-Sacrement front, three window bays over three arched windows, the middle parapet raised.
    mark = ['...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across rue du Saint-Sacrement, south of the corner: the camera looks north-west at the arched front.
    return {'o': [s.ring(ring)], 'p': p, 'v': 320, 'g': mark}
