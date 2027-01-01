"""Turkmen Carpet Museum, 158 Atamyrat Nyýazow Avenue, Ashgabat (Derbesse Deplanque Dupas, built by Bouygues,
this building opened in 2009).

From photographs with the museum's name over the door (centralasianlight.org, tourbyspot.com,
tourtravelworld.com): one white marble block on a stepped base, three storeys of tall windows between square
piers on every side, under a flat roof slab that stands out beyond the walls, with a broad flight of steps
to the middle of the north front. The plan is the outline OpenStreetMap names for the museum, 65 by 37 m,
with its raised middle roof, which the Esri aerial view (zoom 18) confirms. No height is published
(OpenStreetMap gives three levels): read from the photographs against the people in the doorway, the base
is about 2.5 m, the piers about 10.5 m and the roof slab's top about 16.5 m; the raised middle of the roof
is seen only from above and is put 1 m higher.
`along` runs east-south-east with the avenue front, `out` runs south-south-west, away from the avenue.
"""


def draw(h):
    s = h.site(106, 37.9239972, 58.3779064)
    part = h.part
    p = []
    # The base and the steps up to the north front.
    p.append(part(s.box(-32.7, 32.7, -18.4, 18.4), 0, 2.5))
    p.append(part(s.box(-11.0, 11.0, -21.4, -18.4), 0, 1.7))
    p.append(part(s.box(-11.0, 11.0, -24.4, -21.4), 0, 0.8))
    # The block between its piers, and the roof slab standing out over it.
    p.append(part(s.box(-31.2, 31.2, -16.9, 16.9), 2.5, 13.5))
    p.append(part(s.box(-32.7, 32.7, -18.4, 18.4), 13.5, 16.5))
    # The raised middle of the roof.
    p.append(part(s.box(-10.5, 10.5, -5.0, 18.4), 16.5, 17.5))
    mark = ['###########',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########']
    o = s.ring([(-32.7, -18.4), (-11.0, -18.4), (-11.0, -24.4), (11.0, -24.4), (11.0, -18.4), (32.7, -18.4),
                (32.7, 18.4), (-32.7, 18.4)])
    # Seen from the avenue: the camera looks south-south-west.
    return {'o': [o], 'p': p, 'v': 196, 'g': mark}
