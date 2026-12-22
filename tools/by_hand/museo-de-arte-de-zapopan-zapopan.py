"""Museo de Arte de Zapopan (MAZ), Andador 20 de Noviembre 166, Zapopan, Jalisco (María Emilia Orendáin and Enrique
Toussaint; opened 2 August 2002).

The museum stands mid-block south of the Andador 20 de Noviembre, the pedestrian street that runs east from the
Basilica's plaza. From the street it shows one narrow front: four bays of perforated steel panels between grey stone
piers, a concrete band with the museum's name, and above it a glazed barrel vault whose curved end faces the street.
The vault roofs the entrance hall and runs back into the block. Behind it the galleries are white flat-roofed boxes,
two storeys high, set round a paved courtyard that opens on its west side against the neighbouring lot.

Sources: OpenStreetMap way 932258477 "Museo de Arte de Zapopan" (wikidata Q25409659; one outline, no heights), whose
L-shaped plan matches the Esri World Imagery aerial to about 3 m: the vaulted north wing, the grey paved courtyard in
the outline's western notch, and the red-roofed south-east block. The outline is kept as it is. Photographs seen:
Wikimedia Commons "MuseoArteZapopanJAL" (the street front with the vault, 2009), "Entrada del Museo de Arte de Zapopan
2024" and "... 2024 2" (the entrance with the blue panels of 2024), "Museo de Arte de Zapopan 05" (the courtyard: white
walls, a clerestory strip, a two-storey glass wall), "Museo de Arte de Zapopan 04" (inside the vault). Published: the
architects and the opening date (the museum's site, Wikidata). Estimated: every height, from the people and doors in
the photographs: the front's piers and band about 7.5 m, the vault's crown about 11 m, the gallery blocks 8 to 10 m.

Frame: h.site(9) at the pin: `along` runs 9 degrees east of north, square to the street front, `out` runs 99 degrees
(roughly east), in metres. The street front is at along 31.4.
"""

# The OpenStreetMap outline, way 932258477, [lon, lat].
OUTLINE = [
    [-103.3900058, 20.7201915], [-103.3899925, 20.7202728], [-103.3898723, 20.7202563], [-103.389846, 20.720417],
    [-103.389966, 20.7204344], [-103.3899227, 20.7206993], [-103.3898188, 20.7206844], [-103.3898513, 20.720486],
    [-103.3897602, 20.7204729], [-103.3897758, 20.7203776], [-103.3896174, 20.7203549], [-103.3896628, 20.7200777],
    [-103.3898952, 20.7201111], [-103.3898849, 20.7201742], [-103.3900058, 20.7201915],
]


def draw(h):
    s = h.site(9)
    part = h.part
    p = []
    # The entrance wing: the glazed barrel vault on stone walls, its curved end on the street.
    p.append(part(s.box(10.5, 31.4, -16.75, -5.75), 0, 11.0, 3.6, 'round'))
    # The back of the wing, behind the vault, and the glass gallery on the courtyard's east side.
    p.append(part(s.box(1.6, 10.5, -16.7, -5.7), 0, 9.0))
    p.append(part(s.box(-1.6, 9.2, -5.7, 3.9), 0, 9.0))
    # The courtyard's south range, lower, with its clerestory strip.
    p.append(part(s.box(-25.8, -16.5, -16.5, -3.7), 0, 8.0))
    # The south-east block: its northern half lower, its southern half the tallest gallery block.
    p.append(part(s.box(-16.6, -1.5, -3.9, 20.6), 0, 8.5))
    p.append(part(s.box(-32.7, -16.6, -3.7, 20.7), 0, 10.0))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 189,
        'g': [
            '...#####...',
            '.##.#.#.##.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.......#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
        ],
    }
