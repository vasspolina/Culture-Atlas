"""Museu Etnografico da Praia, Rua 5 de Julho 45, Plateau, Praia, Santiago, Cape Verde. A town house of the
nineteenth century on the pedestrian street of the Plateau, its front remade about 1890; restored in 1997 and opened
as the ethnographic museum that year (Instituto do Patrimonio Cultural).

One tall storey on a stone basement with oval lights, seven bays with the door in the middle, painted red with white
surrounds, under a hipped tiled roof. Sources: OpenStreetMap way 194252477 (tourism=museum, named for the museum;
17.9 m on the street by 15.8 m deep, used as the outline) and photographs of the street front with the museum's
banner by the door (arquipelagos.pt "Museu Etnografico da Praia, fachada", the Wikipedia article Rua 5 de Julho,
alamy.com, xinho-omeublogue.blogspot.com, caboverdeonline.cv).

Published: none of the dimensions. From the mapped outline: the plan. Read from the photographs against the mapped
width of the front and the door (about 2.8 m with its fanlight): the eaves 6 m, the ridge taken as 8.4 m. The back
of the house is not in any photograph; one hipped roof over the whole outline is drawn.

`along` runs east and `out` south from the record's pin, which is on the building; the street front is the
south-east side.
"""


def draw(h):
    s = h.site(90)
    ring = s.ring([(2.3, 11.4), (11.2, -4.1), (-2.4, -12.0), (-11.4, 3.5)])
    g = [
        '...........',
        '...........',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#####.#####',
        '#.###.###.#',
        '###########',
    ]
    return {'o': [ring], 'p': [h.part(ring, 0, 8.4, 2.4, 'hipped')], 'v': 298, 'g': g}
