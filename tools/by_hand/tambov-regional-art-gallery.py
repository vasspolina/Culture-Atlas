"""Tambov Regional Art Gallery, Sovetskaya ulitsa 97, Tambov: the Naryshkin Reading Room (1892, A. S. Chetverikov).

A two-storey red-brick block along the street, with slightly projecting ends, tall arched windows above, a low metal roof,
and a wing running back at each end round a yard.

Measured: the plan, from OpenStreetMap (relation 8659999), corrected on satellite imagery: the piece mapped in the north
part of the yard has gone, and a low annex stands behind the north wing. Estimated: the heights (cornice 11.8 m), scaled
from the windows and the known plan in the one street photograph; the roof's rise, which is hardly seen from the street;
the annex, 4.5 m, from how far its walls lean in the satellite picture. Architect and date: fb.ru article on the gallery.
Seen: the west front with the south end, and from above; not the yard.

`along` runs north with Sovetskaya ulitsa (bearing 350), `out` runs east, away from it. The front is at out = -14.9.
"""


def draw(h):
    s = h.site(350, 52.7247, 41.4561)
    part, box = h.part, s.box

    def arched(a0, a1, o0, o1, base, top, rise):
        q = part(box(a0, a1, o0, o1), base, top, rise, 'round')
        q[6] = int(a1 - a0 > o1 - o0)     # the arch faces the street
        return q

    p = [
        # The street range with its cornice, and the two wings.
        part(box(-30.6, 18.8, -14.5, .8), 0, 11.2),
        part(box(-30.8, 19, -14.8, 1), 11.2, 11.8),
        part(box(-31, -22, .5, 11.8), 0, 11.8),
        part(box(-22.2, -18.5, 6.3, 11.8), 0, 11.8),
        part(box(7.8, 19.2, .5, 5), 0, 11.8),
        # The projecting ends of the front and the piece that marks the middle of the south end.
        part(box(-31, -23.5, -15.1, -7), 0, 12.1),
        part(box(11.7, 19.2, -15.1, -7), 0, 12.1),
        part(box(-31.2, -26, 6.5, 12), 0, 12.1),
        # The roofs.
        part(box(-30.6, 18.8, -14.6, .8), 11.8, 14.2, 2.4, 'hipped'),
        part(box(-30.8, -18.6, -13, 11.6), 11.8, 14, 2.2, 'hipped'),
        part(box(7.9, 19, -13, 4.9), 11.8, 14, 2.2, 'hipped'),
        # The round dormer on the front slope.
        arched(-9.2, -7.4, -13.6, -10, 11.8, 13.6, .8),
        # The two entrances under their arched canopies.
        arched(-25.6, -20.4, -18.2, -14.9, 3.3, 5.1, 1.8),
        arched(12.6, 17.8, -18.2, -14.9, 3.3, 5.1, 1.8),
        # The low annex behind the north wing.
        part(box(8.2, 17.4, 5, 10.4), 0, 4.5, 1, 'pyramidal'),
    ]
    outline = s.ring([(-31, -14.9), (19.2, -14.9), (19.2, 5), (17.4, 5), (17.4, 10.4), (8.2, 10.4), (8.2, 5), (7.8, 5),
                      (7.8, .8), (-22, .8), (-22, 6.3), (-18.5, 6.3), (-18.5, 11.8), (-31, 11.8)])
    # The front: cornice, arched windows, the canopied door at the right.
    mark = ['###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
            '#......####',
            '#.#.#..#..#',
            '#.#.#..#..#',
            '########..#']
    return {'o': [outline], 'p': p, 'v': 50, 'g': mark}
