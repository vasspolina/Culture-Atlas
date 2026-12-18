"""Opernhaus Hannover, Opernplatz 1, home of the Staatsoper (Georg Ludwig Friedrich Laves, 1845 to 1852; burnt out in
1943, rebuilt to Werner Kallmorgen's plans and reopened 1950; modernised by Dieter Oesterlen, 1985).

OpenStreetMap maps the house well, as a building relation with parts (way 4816458 and its parts), and its outline is
kept here. From the view across the Opernplatz (Wikimedia Commons, "Hannoveraner Opernhaus.jpg") and the view of about
1900 ("Karl F. Wunder Hannover 26 Ansichten ... 10.jpg"): a tall central block under a low copper gable, with a pediment
over the front; along both sides two-storey wings under low copper roofs; in front a two-storey portico with a balustrade
and urns, and before it a one-storey colonnade whose roof carries statues; a lower block at the back. The heights are
OpenStreetMap's (central block 26 m, wings 17 m with a 3 m roof, portico 14 m, colonnade 8 m, back block 14 m), corrected
where the photographs differ: the central block is drawn to 28 m with a 5 m gable and the portico to 15.5 m with its
balustrade, both estimated by scaling the first photograph. No published heights were found. `along` runs up the house's
axis, from the portico on the Opernplatz (west-south-west) to the back on Rathenaustrasse; `out` runs to its right,
south-south-east. The central block lies from along = -28 to 27.5 and out = -14.3 to 15.6.
"""


def draw(h):
    s = h.site(61.2, 52.37337, 9.7409)
    part = h.part
    p = []
    # The central block (auditorium and stage) under its gable, ridge along the axis.
    p.append(part(s.box(-27.9, 27.6, -14.3, 15.5), 0, 28.0, 5.0, 'gabled'))
    # The two side wings: to the cornice at 14 m, and the copper roofs drawn as a step to 17 m, set in from the outer faces.
    for o0, o1, i0, i1 in ((-40.4, -14.3, -36.4, -14.3), (15.5, 41.6, 15.5, 37.6)):
        p.append(part(s.box(-27.9, 27.6, o0, o1), 0, 14.0))
        p.append(part(s.box(-24.0, 23.7, i0, i1), 14.0, 17.0))
    # The portico: two storeys with the loggia and its balustrade, and the colonnade in front of it.
    p.append(part(s.box(-39.2, -27.9, -14.3, 15.6), 0, 15.5))
    p.append(part(s.box(-45.1, -39.2, -14.3, 15.6), 0, 8.0))
    # The back block on Rathenaustrasse and its small projection.
    p.append(part(s.box(27.6, 36.4, -14.3, 15.4), 0, 14.0))
    p.append(part(s.box(36.4, 38.6, -0.6, 3.5), 0, 14.0))
    # The ground the house covers, as OpenStreetMap outlines it.
    o = [s.ring([(-45.0, -14.3), (-45.1, 15.6), (-28.1, 15.6), (-28.2, 41.5), (27.6, 41.6), (27.7, 15.4), (36.4, 15.4),
                 (36.5, 3.5), (38.6, 3.5), (38.6, -0.6), (36.3, -0.6), (36.4, -14.3), (27.5, -14.3), (27.6, -40.3),
                 (-27.8, -40.4), (-27.8, -14.3)])]
    # Its mark: the pedimented central block over the long arcaded front.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Opernplatz: the camera looks up the axis, east-north-east, at the portico.
    return {'o': o, 'p': p, 'v': 61, 'g': mark}
