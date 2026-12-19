"""Museo Nacional de Bellas Artes, Avenida del Libertador 1473, Buenos Aires (the Recoleta waterworks' pump house,
rebuilt as the museum by Alejandro Bustillo, 1931-33; temporary-exhibition pavilion behind it, Jorge Gomez Alais and
Ruben Fraile with Cesar Jannello, 1960).

From the facade photograph on Wikimedia Commons ("MNBA fachada.jpg": a flat-topped portico of four giant columns
between two-storey wings, with slightly raised end bays and a low block at the east end), Esri World Imagery of the
roof (bays of dark skylights, the pavilion's long dark roof behind), the Spanish Wikipedia article (Bustillo stripped
the pump house to an austere facade and redrew the portico) and OpenStreetMap (way 54041468, the museum; way 205326269,
the pavilion, tagged with the Friends' association that has it). OpenStreetMap's museum outline is too small and
skewed against the roof seen from above, so the main block is a ring of its own measured on the aerial: about 84 by
37 m. The pavilion keeps its mapped outline, which fits the roof. No height is published: the portico (16.5 m, its
attic to 17.8 m), the wings (15 m) and the end bays (15.5 m) are scaled from the photograph on the portico's width
(18 m on the aerial); the east low block (9 m) and the pavilion (7 m) are estimates.

`along` runs east-south-east with Avenida del Libertador (bearing 110); `out` runs from the building toward the avenue,
the front of the wings at out = 19, the back at out = -16. The pin stands on the middle of the roof.
"""


def draw(h):
    s = h.site(110, -34.583915, -58.392915)
    part = h.part
    p = []
    # The main block: the gallery wings, two tall storeys under a flat roof of skylights.
    p.append(part(s.box(-31, 33, -16, 19), 0, 15.0))
    # The end bays, a little higher and standing a little forward.
    p.append(part(s.box(-41, -31, -16, 20), 0, 15.5))
    p.append(part(s.box(33, 43, -16, 20), 0, 15.5))
    # The portico: four columns under a deep entablature, with a plain attic set on it.
    p.append(part(s.box(-9, 9.5, 14, 21.5), 0, 16.5))
    p.append(part(s.box(-8, 8.5, 15, 20.5), 16.5, 17.8))
    # The flight of steps up to the portico, from the avenue's pavement.
    p.append(part(s.box(-8, 8.5, 21.5, 25), 0, 1.2))
    # The low block at the east end, beside the ramp.
    p.append(part(s.box(43, 47, -12, 17), 0, 9.0))
    # Behind: the 1960 pavilion for temporary exhibitions, one storey, as mapped.
    pav = [[-58.392094, -34.583783], [-58.392185, -34.583916], [-58.393149, -34.583466],
           [-58.393058, -34.583333], [-58.392094, -34.583783]]
    p.append(part(pav, 0, 7.0))
    main = s.ring([(-41, -16), (43, -16), (43, -12), (47, -12), (47, 17), (43, 17), (43, 20), (33, 20), (33, 19),
                   (9.5, 19), (9.5, 25), (-9, 25), (-9, 19), (-31, 19), (-31, 20), (-41, 20)])
    mark = [
        '...#####...',
        '###########',
        '###.#.#.###',
        '###.#.#.###',
        '###.#.#.###',
        '###.#.#.###',
        '###########',
        '..#######..',
    ]
    return {'o': [main, pav], 'p': p, 'v': 20, 'g': mark}
