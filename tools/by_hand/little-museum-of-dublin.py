"""The Little Museum of Dublin, 15 St Stephen's Green: one brick Georgian house, three bays wide and four storeys over a basement.

Built 1776-79 as one of a pair with no. 14 (left out here, like the shared mews behind); the top two floors were rebuilt about 1983
(Buildings of Ireland, reg. no. 50100185). That survey gives the form: two pitched roofs parallel to the front, hidden behind the
parapet, with a flat roof between them; behind, a four-storey return one bay wide and a long two-storey return at the east end; a
stepped granite approach to the door in the right-hand bay. Plan: OpenStreetMap's outline, 9.2 m wide. Estimated: parapet 18 m, from the
spacing of the windows in photographs; the depths of the roofs, off the aerial; the returns' plans and heights (no photograph of
the back was found). Left out: chimneys, railings, the door surround.
`along` runs with the front (bearing 115.7), `out` to the Green, from 53.33962 N, 6.25834 W.
"""


def draw(h):
    s = h.site(115.7, 53.33962, -6.25834)
    a, b = -2.6, 6.6
    p = [
        h.part(s.box(a, b, -5, 10.7), 0, 16.6),
        h.part(s.box(a, b, 10.3, 10.7), 16.6, 18),                      # the parapet
        h.part(s.box(a, b, 5.3, 10.3), 16.6, 18.6, 2, 'gabled'),
        h.part(s.box(a, b, -5, 1.8), 16.6, 18.6, 2, 'gabled'),
        h.part(s.box(a, 1.6, -11, -5), 0, 14),
        h.part(s.box(2, b, -19.5, -5), 0, 7.5, 1.6, 'gabled'),
        # The steps up to the door
        h.part(s.box(3.4, 5.8, 10.7, 12.6), 0, 1.9),
        h.part(s.box(3.4, 5.8, 12.6, 14.2), 0, 1.3),
        h.part(s.box(3.4, 5.8, 14.2, 15.8), 0, 0.6),
    ]
    o = [(a, 10.7), (a, -11), (1.6, -11), (1.6, -5), (2, -5), (2, -19.5), (b, -19.5), (b, 10.7)]
    # The front: three bays, four floors, the door on the right.
    mark = ['#########',
            '#.##.##.#',
            '#########',
            '#.##.##.#',
            '#.##.##.#',
            '#########',
            '#.##.##.#',
            '#.##.##.#',
            '#######.#',
            '########.',
            '#########']
    return {'o': [s.ring(o)], 'p': p, 'v': 25, 'g': mark}
