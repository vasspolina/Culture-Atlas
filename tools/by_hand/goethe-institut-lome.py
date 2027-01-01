"""Goethe-Institut Togo, corner of Rue du 24 Janvier, Lomé.

From photographs of the building with the institute's green signs on both street fronts (goethe.de, photo
credited to the institute; goafricaonline.com): a plain white two-storey block on a street corner, seven to
eight window bays to each street, under a low hipped roof with almost no eave. The plan is the outline
OpenStreetMap names "Goethe-Institut", 17 by 16.5 m, which the Esri aerial view (zoom 19) shows as one hipped
roof at the corner of two streets (it lies about 3 m further west there); a lower flat annexe behind it to the
west is not drawn. Heights are read from the photographs against the doors, the parked motorcycles and the two
storeys: eaves about 7.6 m, ridge about 9.4 m; none is published.
`along` runs east-north-east with the south street front, `out` runs south-south-east towards that street.
"""


def draw(h):
    s = h.site(77.5, 6.12813, 1.22552)
    part = h.part
    ring = [(-8.6, -8.5), (8.5, -8.5), (8.5, 8.0), (-8.6, 8.0)]
    p = [part(s.ring(ring), 0, 9.4, 1.8, 'hipped')]
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the street corner at the south-east: the camera looks north-west.
    return {'o': [s.ring(ring)], 'p': p, 'v': 303, 'g': mark}
