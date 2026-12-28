"""Sevastopol Art Museum named after Mykhailo Kroshytsky, Nakhimov Avenue 9: a street house of three tall storeys and an
attic storey, between two corner bays, the south-western one standing out over the carriage arch.

After the restoration of 2018-2025 the whole building was given to the museum (a music school had part of it before);
it reopened in September 2026 (ruinformer.com, 16 October 2025 and 18 September 2026).

Sources: OpenStreetMap way 92718643 (outline), an Esri aerial (roof: ridge along the street, lower parts to the yard;
its roofs lean about 4 m, the map's position is kept) and four photographs of the street front.
Solved from the four photographs together, scaled by the outline (give or take 0.4 m): cornice 15.4 m, attic gables 19.0,
top of the arch bay's gable 19.9. From one of those cameras: floors at 5.4 and 10.9 m.
Estimated: roof ridge 20.5 m, not visible from the street; the yard side and the south-east wing (11 m), seen only from
above; how far the bay stands out. The seven dormers, the balconies, the small turret top and the ironwork are left out.
along = north-east with the street, out = south-east to the yard, from the pin of the drawing."""


def draw(h):
    s = h.site(36, 44.613617, 33.522409)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # the house up to its cornice, the attic storey set back behind it, the roof
    box(-12.8, 16.2, -11, 4.5, 0, 15.4)
    q = h.part(s.box(-12.8, 16.2, -10.5, -3.5), 15.4, 20.5, 2.1, 'skillion')
    q[5] = 306
    p.append(q)
    q = h.part(s.box(-12.8, 16.2, -3.5, 3), 15.4, 20.5, 2.1, 'skillion')
    q[5] = 126
    p.append(q)
    # south-west bay: carried out over the arch from the first floor up, with a gabled attic
    box(-12.8, -8.6, -12.1, -11, 4.9, 15.5)
    box(-12.8, -8.6, -11.3, -7.5, 15.5, 19)
    q = h.part(s.box(-12.8, -8.6, -11.3, -7.5), 19, 19.9, 0.9, 'gabled')
    q[5] = 36
    p.append(q)
    # north-east bay: attic block and cornice
    box(10.8, 16.2, -11.3, -7.5, 15.4, 19)
    box(10.8, 16.2, -12.1, -11, 14.7, 15.5)
    # wing in the yard
    box(7.2, 16, 4.5, 25, 0, 11)
    o = s.ring([(-12.8, -11), (16.2, -11), (16, 25), (7.2, 25), (7.2, 4.5), (-12.8, 4.5)])
    return {'o': [o], 'p': p, 'v': 126, 'g': [
        '.#.......#.',
        '##.#.#.#.##',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '#.#.#.#.#.#']}
