"""Musée Zadkine, Paris: the house and studios where the sculptor Ossip Zadkine worked from 1928 to 1967, round a small
garden behind the flats of the rue d'Assas.

A long low house of two storeys with a tiled roof closes the garden on the south-west, a six-sided porch in the middle of
its white front. A gabled house stands across its north-western end, with a full-height wing and a lean-to in the corner
of the garden. A flat-roofed studio runs along the south-east side; another, with tall windows, stands on the north-west.

Sources: the French cadastre for the outlines; the IGN aerial of 2021 for the roofs; heights measured in the national laser
survey (IGN LiDAR HD, surface level less the garden, 49.4 m); photographs of the front, the porch, both studios and the
entrance (sortiraparis.com, parisjetaime.com, cometoparis.com, mimystique.fr, pariscrea.com, unpetitpoissurdix.fr).
Measured: the house 9.3 m at the back, the gabled house 7.9 m at the eaves and 10.9 m at the ridge, the south-east studio
4.0 m, the north-west studio 4.8 m rising to 5.7 m, the lean-to 3.7 m. The survey reads 8.5 m at the front edge of the
house's roof, the photographs nearer 7 m: drawn at 7.6 m. Estimated: the porch (3.4 m, placed from the window bays) and
the low entrance building beside the passage (3.2 m). That the north-west studio and the entrance building belong to the
museum is read from the photographs, which show the museum's name on the wall there; the cadastre does not say.

`along` runs with the house front, north-west to south-east (bearing 143); `out` runs from the garden to the house.
"""


def draw(h):
    s = h.site(143, 48.84280, 2.33377)

    def slope(box, base, low, top, bearing):
        q = h.part(s.box(*box), base, top, top - low, 'skillion')
        q[5] = bearing     # the way the roof falls
        return q

    gable = h.part(s.box(-16.9, -9.1, 17.8, 24.0), 0, 10.9, 3.0, 'gabled')
    gable[6] = 1 if (24.0 - 17.8) < 7.8 else 0
    house = [(-9.1, 20.0), (10.0, 19.4), (10.2, 23.6), (-9.1, 24.1)]
    q = h.part(s.ring(house), 0, 9.3, 1.7, 'skillion')
    q[5] = 53
    a, o, r = 3.0, 18.7, 1.35
    porch = [(a - r, 19.9), (a - r, o), (a - r / 2, o - 1.1), (a + r / 2, o - 1.1), (a + r, o), (a + r, 19.9)]
    p = [gable, q,
         h.part(s.box(-9.1, -4.0, 17.4, 20.0), 0, 8.5),
         slope((-9.4, -4.0, 15.0, 17.4), 0, 3.0, 3.7, 53),
         h.part(s.ring([(4.5, 9.4), (9.4, 9.2), (9.9, 17.2), (5.0, 17.5)]), 0, 4.0),
         h.part(s.box(5.1, 9.9, 17.3, 19.6), 0, 3.5),
         slope((-20.9, -14.5, 9.6, 16.7), 0, 4.8, 5.7, 323),
         h.part(s.box(-18.2, -14.7, 4.8, 9.6), 0, 3.2),
         h.part(s.ring(porch), 0, 3.4, 0.9, 'pyramidal')]
    o = [s.ring([(-16.9, 24.0), (-16.9, 17.8), (-9.4, 17.8), (-9.4, 15.0), (-4.0, 15.0), (-4.0, 19.9), (5.1, 19.6),
                 (4.5, 9.4), (9.4, 9.2), (10.0, 19.4), (10.2, 23.6)]),
         s.ring([(-20.9, 9.6), (-18.2, 9.6), (-18.2, 4.8), (-14.7, 4.8), (-14.5, 16.7), (-20.9, 16.7)])]
    return {'o': o, 'p': p, 'v': 220, 'g': [
        '........#..',
        '.......###.',
        '##########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#...###...#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########']}
