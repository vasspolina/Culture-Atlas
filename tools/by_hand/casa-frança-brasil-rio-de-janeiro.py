"""Casa França-Brasil, Rio de Janeiro (Grandjean de Montigny, 1819 to 1820; built as the Praça do Comércio, customs
house from 1824, cultural centre since 1990).

OpenStreetMap outlines the building well (way 1052066211, "Casa Brasil", alt_name Casa França-Brasil, Wikidata
Q9698083, from the city's IPP cadastre), a rectangle of about 43 by 31.5 m with a small recess in the middle of the
back, but stands it as one flat block of 7.89 m. The outline is kept and the massing drawn from two Wikimedia Commons
photographs (the entrance front from the street, and an aerial view from the south-west corner over the roofs) and the
Portuguese Wikipedia description (a hall in the form of a cross, barrel-vaulted arms, a central cupola with lantern).
No heights are published apart from the mapped 7.89 m; all others are estimates scaled from the entrance photograph
against door heights: eaves at 7.3 m, the raised entrance bay to 9.5 m with its pediment to 11.2 m (bay about 9.6 m
wide), a low hipped tile roof over the whole block, a cross of gabled arms over it (the nave from the entrance front to
the back recess, the transept arms set back about 4 m from the long sides), the crossing roofed to about 13 m and a
small glazed lantern to about 15 m. The entrance front, with three arched doors under the pediment and round windows
either side, faces west-north-west onto the Rua Visconde de Itaboraí. `along` runs with the long sides (bearing 71.6),
from the entrance front (along -19.4) to the back (23.8); `out` runs south-south-east, the north side at -14.5 and the
south side, towards the Centro Cultural Correios, at 17.
"""

OUTLINE = [[-43.1757322, -22.9004545], [-43.1757689, -22.9004657], [-43.1757341, -22.9005634],
           [-43.1756941, -22.9005512], [-43.1756644, -22.9006348], [-43.1760626, -22.9007564],
           [-43.1761394, -22.9005506], [-43.1761611, -22.9004885], [-43.1757634, -22.900367],
           [-43.1757322, -22.9004545]]


def draw(h):
    s = h.site(71.6)
    part = h.part
    a0, a1, o0, o1 = -19.4, 23.7, -14.5, 17.0
    ac, oc = 2.2, 1.25            # the crossing
    w = 4.8                        # half the width of the arms
    p = [
        # the block: walls to the eaves, then a low hipped roof (the back recess kept from the mapped outline)
        part(OUTLINE, 0, 7.3),
        part(s.box(a0, 19.5, o0, o1), 7.3, 10.6, 3.3, 'hipped'),
        # the entrance bay: raised walls to 9.5 m and the pediment, running in as the nave to the crossing
        part(s.box(a0, ac - w, oc - w, oc + w), 0, 11.2, 1.7, 'gabled'),
        # the nave behind the crossing, to the back recess, standing on the roof
        part(s.box(ac + w, 19.5, oc - w, oc + w), 6.5, 11.2, 1.7, 'gabled'),
        # the transept arms, their pediments set back from the long sides
        part(s.box(ac - w, ac + w, o0 + 4, oc - w), 6.5, 11.2, 1.7, 'gabled'),
        part(s.box(ac - w, ac + w, oc + w, o1 - 4), 6.5, 11.2, 1.7, 'gabled'),
        # the crossing and its lantern
        part(s.box(ac - w, ac + w, oc - w, oc + w), 6.5, 13.0, 2.6, 'pyramidal'),
        part(s.circle(ac, oc, 1.8, 24), 12.4, 13.8),
        part(s.circle(ac, oc, 1.8, 24), 13.8, 15.0, 1.2, 'dome'),
    ]
    g = ['...........',
         '.....#.....',
         '....###....',
         '...#####...',
         '...#...#...',
         '...#.#.#...',
         '###########',
         '#.#.....#.#',
         '#..#.#.#..#',
         '#..#.#.#..#',
         '###########']
    return {'o': [OUTLINE], 'p': p, 'v': 72, 'g': g}
