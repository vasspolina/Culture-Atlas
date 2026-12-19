"""Wiener Staatsoper, Vienna (August Sicard von Sicardsburg and Eduard van der Nüll, 1861 to 1869; burnt out in
March 1945, the front with the loggia, the grand staircase and the Schwind foyer surviving; rebuilt by Erich Boltenstern
and others, reopened 1955).

OpenStreetMap outlines the house well (way 8097595, tagged with its name) and splits it into fourteen parts with
heights (ways 1022714396 to 1022714405 and 1117933890 to 1117933893). Here the outline and the rear and middle of
that mapping are kept, in the house's own two-part plan as the Staatsoper's architecture page describes it: a narrower
front for the foyers and auditorium, a wider rear for the stage; a core over auditorium and stage under a roof vaulted
on all sides; two transverse wings across it with hipped roofs (OpenStreetMap: mansard), and two-storey connecting
buildings between the wings with gabled roofs. The front is redrawn from photographs (Wikimedia Commons:
Wiener_Staatsoper_Front.jpg, square on from the Ring, slightly raised; Staatsoper_Wien_DSC_5273w.jpg, square on from
the pavement; Wien_-_Staatsoper_(1).JPG, from the Ring at the west corner; StateOperaViennaNightBackside.jpg, the
east side), measured against the mapped width of the front, 58 m over the corner bays and 37.5 m over the loggia block.
No height is published. Kept from OpenStreetMap: the core 41 m with a 13 m vault, the transverse wings 26 m, the
connecting buildings 20.5 m, the fills beside the core 22.5 m. Estimated from the photographs: the loggia block to its
balustrade 24 m (mapped 19 to 20 m), the corner bays and the side walls of the front 19.5 m (mapped 17 m), the
set-back attic storey behind the loggia 28.5 m with its central frontispiece 31.5 m, and the pedestals of Hähnel's two
equestrian groups at the loggia's corners with the groups on them, 30.5 m.

`along` runs south-south-west (bearing 198.6) from the rear of the stage to the loggia on the Opernring; `out` runs to
its right, west-north-west, toward Operngasse (out < 0 toward Kärntner Straße). The pin sits on the middle
transverse wing.
"""

OUTLINE = [(-48.4, 53.0), (-48.5, 23.1), (-53.3, 23.0), (-53.4, -14.6), (-48.5, -14.6), (-48.6, -44.5), (-31.8, -44.5),
           (-31.8, -38.5), (-3.4, -38.6), (-3.6, -44.4), (13.1, -44.4), (13.1, -24.5), (58.6, -24.8), (58.6, -14.6),
           (61.3, -14.6), (61.4, -11.7), (66.3, -11.7), (66.4, 16.3), (66.3, 19.8), (61.4, 19.7), (61.4, 22.9),
           (58.6, 22.9), (58.7, 33.3), (45.4, 32.9), (13.2, 32.8), (13.2, 53.1), (-3.6, 53.1), (-3.5, 47.5),
           (-31.7, 47.5), (-31.7, 53.0)]


def draw(h):
    s = h.site(198.6, 48.20329, 16.36919)
    part = h.part
    p = []
    # The core over the auditorium and the stage, under its vault.
    p.append(part(s.box(-53.4, 48.9, -14.6, 23.0), 0, 41.0, 13.0, 'dome'))
    # The two transverse wings: the middle one (on the pin) and the wider one at the rear.
    p.append(part(s.box(-3.6, 13.2, -44.4, 53.1), 0, 26.0, 4.0, 'hipped'))
    p.append(part(s.box(-48.6, -31.7, -44.5, 53.0), 0, 26.0, 4.0, 'hipped'))
    # Between the wings: the gabled connecting buildings on the outer faces and the fills beside the core.
    p.append(part(s.box(-31.7, -3.5, 38.7, 47.5), 0, 20.5, 4.0, 'gabled'))
    p.append(part(s.box(-31.7, -3.5, -38.6, -30.7), 0, 20.5, 4.0, 'gabled'))
    p.append(part(s.box(-31.7, -3.5, 23.0, 29.8), 0, 22.5))
    p.append(part(s.box(-31.7, -3.5, -20.3, -14.6), 0, 22.5))
    # The front: the side walls with the corner bays on the Ring, the loggia block and its arcade.
    p.append(part(s.box(13.1, 58.6, -24.8, -14.6), 0, 19.5))
    p.append(part(s.box(13.2, 58.7, 23.0, 33.3), 0, 19.5))
    p.append(part(s.box(48.7, 61.4, -14.6, 23.0), 0, 24.0))
    p.append(part(s.box(61.4, 66.3, -11.7, 19.8), 0, 24.0))
    # The attic storey set back behind the loggia's balustrade, and its frontispiece.
    p.append(part(s.box(49.0, 57.5, -9.3, 17.7), 24.0, 28.5))
    p.append(part(s.box(55.0, 57.8, 0.7, 7.7), 28.5, 31.5))
    # The pedestals at the loggia block's front corners and the two equestrian groups on them.
    for o in (-13.0, 21.4):
        p.append(part(s.box(58.0, 61.2, o - 1.6, o + 1.6), 24.0, 26.5))
        p.append(part(s.box(58.8, 60.4, o - 1.2, o + 1.2), 26.5, 30.5))
    # Its mark: the front on the Ring, the vault over the attic, the two horsemen, the loggia's two arcades.
    mark = ['....###....',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Ring at the west corner: the loggia and the long Operngasse side.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 35, 'g': mark}
