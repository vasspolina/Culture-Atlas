"""Zoma Museum, Mekanisa, Addis Ababa (Elias Sime and Meskerem Assegued; built over several years, opened March 2019).

An ensemble of earthen (chika: wattle and daub, mud and straw) buildings on a two-acre plot that slopes down towards
the Akaki stream, among a garden of indigenous trees. OpenStreetMap maps no building here, only two museum points in
the trees at the record's pin. The main gallery is drawn from aerial imagery (Google and Esri, both showing the same
roofs): the only large roof inside the wooded compound, about 37 m south-southeast of the pin, an irregular block about
27 by 24 m whose long side runs northwest to southeast, with a curved southwest side and low roof planes that step up in
strips along its length. The heights come from a photograph from the garden below (The Reporter, 2021: a long single
storey of high carved mud walls under low overhanging metal roofs at three levels, on a dry-stone terrace) and from
close views of the walls and broad eaves (Hasta, 2021, photos by Michel Temteme and James Cohan). No height is
published: the eaves at about 5 m, the raised roof strips at 6.5 and 7.5 m, are estimates from those photographs.
The smaller freestanding buildings the sources mention (Metropolis) are not drawn: under the trees the aerial view
does not show which roofs belong to the museum.

`along` runs southeast along the gallery's long side (bearing 145) from its middle; `out` runs southwest, towards the
garden and the stream.
"""


def draw(h):
    c = (8.978689, 38.731078)               # the middle of the main gallery's roof, from the aerial view
    s = h.site(145, *c)
    part = h.part
    # The gallery's ground: the straight northeast side, the southeast end, the curved southwest side to the garden.
    ring = s.ring([(-13, -9), (12, -6), (15, 6), (9, 11), (5, 13.5), (-0.5, 15), (-6, 14), (-10, 12.5), (-12, 10.6),
                   (-12.6, 2)])
    p = []
    # The low wide plane over the southwest half and the curved side: high mud walls under a low mono-pitch roof.
    p.append(part(ring, 0, 5.4, 0.9, 'skillion'))
    # The roof planes that step up towards the long northeast side: a grey plane, the northeast strip, then the middle
    # strip, the highest.
    p.append(part(s.box(-6, 10, 0, 7), 0, 6.0, 0.7, 'skillion'))
    p.append(part(s.box(-13, 12, -9, -4), 0, 6.5, 0.8, 'skillion'))
    p.append(part(s.box(-9.5, 8.5, -4, 0), 0, 7.5, 0.8, 'skillion'))
    # A lower block at the northwest end and small rooms off the southeast end, seen as separate roofs.
    p.append(part(s.box(-12.6, -6.5, -4, 3.6), 0, 6.0, 0.6, 'skillion'))
    p.append(part(s.box(9, 15, -6, 1), 0, 4.2, 0.5, 'skillion'))
    # Its mark: the long low gallery seen from the garden, roofs stepping up, on its stone terrace.
    mark = ['...........',
            '...........',
            '...######..',
            '.#########.',
            '###########',
            '.#.###.##.#',
            '.#.###.##.#',
            '.#########.',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the garden below, to the southwest: the camera looks northeast at the long curved side.
    return {'o': [ring], 'p': p, 'v': 55, 'g': mark}
