"""Amber Gallery-Museum, Pamario g. 20, Nida: one long low fisherman's house along the street, white walls under a steep
tiled roof with a plain gable at each end.

Sources: OpenStreetMap (way 219076939, the state's survey outline, 21.3 x 9 m, kept as it is; Esri's aerial agrees within
a metre); photographs of the street side from the south (alamy.com BEXGD5) and from the north (turizmogidas.lt).
Heights: no open survey of Lithuania gives them, so they were solved from those two photographs together, on the plan's
corners, above the terrace in front: eaves 2.8, ridge 7.3, the same within 0.1 m for three starting lenses. The roof's
overhang, 0.4 m, is an estimate.
Not seen: the garden side, taken to be plain like the street side. Left out: chimneys, the terrace, the carved figures,
the amber park and the half-timbered house behind.

`along` runs south-south-west (bearing 213.1) with the street from the record's pin; `out` runs towards the street.
"""


def draw(h):
    s = h.site(213.1, 55.308562, 21.007883)
    p = [h.part(s.box(-8.8, 12.5, -3.9, 5.1), 0, 2.8),
         h.part(s.box(-9.1, 12.8, -4.3, 5.5), 2.6, 7.3, 4.5, 'gabled')]
    return {'o': [s.box(-8.8, 12.5, -3.9, 5.1)], 'p': p, 'v': 100, 'g': [
        '..########.',
        '.#########.',
        '##########.',
        '###########',
        '.#.##.##.#.',
        '.#.##.##.#.',
        '.#########.']}
