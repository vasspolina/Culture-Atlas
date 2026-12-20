"""Casa Broner, Carreró de sa Penya 15, sa Penya, Eivissa (Erwin Broner, house and studio, 1960; restored by Isabel
Feliu and Raimon Ollé, a museum since 2010).

A white rectangular block on the edge of the rock above the sea, at the south edge of sa Penya under the Santa Llúcia
bastion: a studio below, stepped down the slope, the living floor above with a ribbon window over the bay, and a roof
solarium closed by curved walls. The living floor is entered through a vestibule under a pergola of pine trunks, a walled
box at the south end. Known from the bastion slope to the south-west, looking north-east over the house to the harbour.

Sources: OpenStreetMap way 328797114 (Travessia de sa Penya 13, under the museum node "Museu Casa Broner"), which fits
the Esri World Imagery aerial to about 1 m; the aerial shows the pergola's dark slats at the south end and the curved
solarium walls in the north half of that outline. Photographs seen: the two 1960s photographs from above on
Arquitectura Viva's page (pergola box in front, curved solarium walls on the main roof, a railing round the terrace)
and the Iconic Houses photograph from the south-west (white block, roof railing, ribbon window). Published: the floors
(studio, living floor, solarium) and the curved solarium walls (Arquitectura Viva), two floors plus terrace (Ibiza
tourism). No dimensions are published: every height here is estimated from the photographs, about 3 m a floor. The
ground falls to the sea on the east; the model stands on one level.

Frame: h.site(20) at the outline's south-west corner: `along` runs north-north-east along the house, `out` runs
east-south-east toward the sea, in metres.
"""

LAT, LON = 38.9086255, 1.4395351

# The OpenStreetMap outline, as (along, out).
OUTLINE = [(16.3, 3.3), (16.3, 6.1), (16.2, 7.5), (14.4, 7.5), (14.6, 6.4), (10.8, 6.1), (10.9, 4.4), (1.6, 4.0),
           (0.0, 0.0), (3.3, -1.8), (8.3, -1.7), (8.5, -2.5), (16.5, -2.1)]


def draw(h):
    s = h.site(20, LAT, LON)
    part = h.part
    o = [s.ring(OUTLINE)]
    p = [
        # The pergola box at the south end: walls round the vestibule, the slats laid over it.
        part(s.ring([(0.0, 0.0), (3.3, -1.8), (5.5, -1.75), (5.5, 4.1), (1.6, 4.0)]), 0, 3.6),
        part(s.box(1.6, 5.2, -1.0, 3.6), 3.6, 3.75),
        # The main block: studio below, living floor above.
        part(s.ring([(5.5, -1.75), (8.3, -1.7), (8.5, -2.5), (16.5, -2.1), (16.3, 3.3), (16.3, 6.1), (10.8, 6.1),
                     (10.9, 4.4), (5.5, 4.1)]), 0, 6.2),
        # The lower piece on the east, toward the sea.
        part(s.ring([(14.6, 6.1), (16.3, 6.1), (16.2, 7.5), (14.4, 7.5)]), 0, 4.5),
        # The terrace parapet round the roof.
        part(s.box(5.5, 16.4, -2.2, -1.9), 6.2, 7.1),
        part(s.box(5.5, 5.8, -1.9, 4.1), 6.2, 7.1),
        part(s.box(16.1, 16.4, -1.9, 6.1), 6.2, 7.1),
        # The solarium's curved walls, open to the south-east, and the chimney beside them.
        part(s.arc(12.2, 0.8, 2.3, 2.6, 120, 360), 6.2, 8.4),
        part(s.box(8.6, 9.4, -1.9, -1.1), 6.2, 8.8),
        # The stair head on the party wall to the north.
        part(s.box(14.0, 16.1, 3.3, 6.1), 6.2, 8.4),
    ]
    # Its mark: the white block on the rock, the curved solarium wall and chimney on its roof.
    mark = ['...........',
            '...#.......',
            '..###......',
            '.#####.#...',
            '###########',
            '#.........#',
            '#.#######.#',
            '#.........#',
            '###########',
            '...........']
    # From the bastion slope to the south-west, looking north-east over the house to the harbour.
    return {'o': o, 'p': p, 'v': 35, 'g': mark}
