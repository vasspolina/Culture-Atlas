"""Herzog Anton Ulrich-Museum, Museumstr. 1, Braunschweig (Oskar Sommer, opened 1887): the long Renaissance-style museum
between two corner pavilions with copper domes, and behind it in the park the flat extension of 2010, joined to it by two
glazed bridges.

Sources: the state survey's LoD2 building model as published in basemap.de 3D (BKG, 3D Tiles; buildings
DENIAL0100005ye7, ...ijc8, ...ijcb and ...ijca), from which the plan, the cornice and the extension's height come;
OpenStreetMap relation 3643504 and its parts 674741182 to 674741191 for the domes, the three glass roofs and the
bridges; the Lower Saxony aerial photograph (dop_wms, from above: low grey roof, three glass roofs in a row, a copper
pyramid with a glazed middle at each end, a planted flat roof with an open terrace on the extension). Photographs: Flickr,
"Herzog Anton Ulrich Museum - Braunschweig" (from the south-west: the pavilions, their domes behind the parapet) and
"Braunschweig (Innenstadt)" (along the south front), and an old postcard on 3landesmuseen-braunschweig.de (domes
with an attic below them and a flat top). en.wikipedia.org for architect and dates. No photograph of the extension's
walls was seen.

Measured: the plan, the cornice 21.1 m, the low roof to 22.6 m, the extension 10.2 m, the bridges 7.0 m. From
OpenStreetMap, not measured: dome tops 28 m, glass roofs about 23.5 m, bridges' underside 2 m. Estimates: the attic
under the domes and their curve; the parapets over the corner bays; the depth of the extension's terrace.

`along` runs east-south-east (bearing 104.2) with the front, from the record's pin (52.26352, 10.533116), which is
inside the museum; `out` runs square to it, to the south-south-west, towards the Museumstrasse.
"""

BODY = [(-39.3, -15.7), (-26.2, -15.7), (-26.2, -14.2), (25.8, -13.9), (25.8, -15.3), (39.2, -15.2), (39.2, -13.6),
        (45.3, -13.6), (45.3, -8.2), (48.8, -8.2), (48.8, 4.9), (45.4, 4.9), (45.4, 10.2), (39.2, 10.2), (39.2, 11.8),
        (25.8, 11.8), (25.8, 10.2), (-26.1, 9.9), (-26.1, 11.6), (-39.6, 11.6), (-39.6, 9.9), (-45.6, 9.9), (-45.6, 4.4),
        (-49.3, 4.4), (-49.3, -8.9), (-45.6, -8.9), (-45.6, -14.2), (-39.3, -14.2)]


def draw(h):
    s = h.site(104.2, 52.26352, 10.533116)
    part = h.part
    p = [part(s.ring(BODY), 0, 21.1)]
    # The low roof behind the cornice and the three glass roofs over the picture galleries.
    p.append(part(s.box(-45.0, 45.0, -13.0, 9.3), 21.1, 22.6, 1.5, 'hipped'))
    for a0, a1 in ((-27.3, -12.0), (-7.1, 2.4), (7.2, 22.5)):
        p.append(part(s.box(a0, a1, -7.5, 4.5), 21.5, 23.6, 1.0, 'gabled'))
    # The corner pavilions: a parapet over each projecting bay, an attic, the copper dome with its flat top.
    for a0, a1 in ((-39.3, -26.4), (26.0, 39.0)):
        p.append(part(s.box(a0, a1, 9.8, 11.4), 21.1, 22.3))
        p.append(part(s.box(a0, a1, -15.3, -13.7), 21.1, 22.3))
    p.append(part(s.box(-49.0, -47.4, -8.6, 4.1), 21.1, 22.3))
    p.append(part(s.box(47.0, 48.5, -7.9, 4.6), 21.1, 22.3))
    for a in (-34.6, 30.4):
        p.append(part(s.box(a - 6.0, a + 6.0, -7.7, 4.3), 21.1, 24.0))
        for lo, hi, inset in ((24.0, 25.4, 0.5), (25.4, 26.5, 1.1), (26.5, 27.3, 2.0), (27.3, 28.0, 3.2)):
            p.append(part(s.box(a - 6.0 + inset, a + 6.0 - inset, -7.7 + inset, 4.3 - inset), lo, hi))
    # The extension in the park: one long flat block with a terrace let into its roof, and the two bridges.
    p.append(part(s.box(-47.8, -29.3, -44.8, -25.5), 0, 10.2))
    p.append(part(s.box(-29.3, -7.8, -44.8, -25.5), 0, 8.2))
    p.append(part(s.box(-7.8, 47.6, -44.6, -25.2), 0, 10.2))
    p.append(part(s.box(-33.9, -31.3, -25.6, -15.7), 2.0, 7.0))
    p.append(part(s.box(31.3, 33.9, -25.3, -15.3), 2.0, 7.0))
    return {
        'o': [s.ring(BODY), s.box(-47.8, 47.6, -44.7, -25.4)],
        'p': p,
        'v': 38,   # looking north-east from the Museumstrasse: the south front and the western pavilion
        'g': [
            '...........',
            '...........',
            '.##.....##.',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...........',
        ],
    }
